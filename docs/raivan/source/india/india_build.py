"""Apply India adaptation to the catalogue; rebuild xlsx, tree JSON, tasks map and flowchart page."""
import csv
import json
import sys
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook, load_workbook
from openpyxl.styles import Alignment, Font, PatternFill

S = Path(sys.argv[1])
sys.path.insert(0, str(S / "india"))
sys.path.insert(0, str(S))
from core_method import CORE  # noqa: E402
from case_studies import CASES  # noqa: E402
from question_bank import Q  # noqa: E402
from exam_papers import build_papers, review_md, sheet_rows  # noqa: E402
from catalogue_update import DUPLICATE, MOVE2, NEW  # noqa: E402
from india_overrides import ADD, IT_TAG, LEGAL, MOVE, O, RAIVAN_ADD, REMOVE, SUB_RENAME  # noqa: E402

NAMES = {"GOV": "Engagement, legal & compliance", "RISK": "Threat & risk assessment",
         "SITE": "Site, perimeter & environmental design", "BLDG": "Building & structural hardening",
         "ACC": "Access, visitor, key & material control", "TECH": "Electronic security systems",
         "GRD": "Guard force", "PERS": "Personnel security & insider threat",
         "INFO": "Information protection & OPSEC", "EXEC": "Executive / principal protection",
         "CRIS": "Emergency, crisis & continuity", "INV": "Investigations & due diligence",
         "TEST": "Testing & verification", "METR": "Metrics, reporting & corrective action",
         "MGMT": "Security programme management", "TRN": "Awareness & training"}
TIER = {"GOV": "1 Assess", "RISK": "1 Assess", "PERS": "2 Anticipate", "INFO": "2 Anticipate", "EXEC": "2 Anticipate",
        "SITE": "3 Plan", "BLDG": "3 Plan", "ACC": "3 Plan", "TECH": "3 Plan", "CRIS": "4 Prepare",
        "GRD": "5 Train", "TRN": "5 Train", "TEST": "6 Assure", "INV": "6 Assure", "METR": "6 Assure", "MGMT": "6 Assure"}
ORDER = list(NAMES)
# Shown to trainees: a check to make on each job, not a review the course is waiting for. base_catalogue.xlsx has the old label.
LEGAL_FLAG, OLD_LEGAL_FLAG = "Legal: check before acting", "India legal review"

old = load_workbook(S / "india" / "base_catalogue.xlsx", read_only=True)
base = [r for r in old["Catalogue"].iter_rows(min_row=2, values_only=True)]
dropped = [r for r in old["Dropped"].iter_rows(min_row=2, values_only=True)]
assert len(base) == 4151, len(base)
labels = {}
for f in (S / "short").glob("s*_output.txt"):
    for line in f.read_text().splitlines():
        if "|" in line:
            i, t = line.split("|", 1)
            labels[int(i)] = t.strip().rstrip(".")

base_subs = {(r[2], SUB_RENAME.get((r[2], r[4]), r[4])) for r in base} | set(MOVE.values())
rows, removed = [], []
for r in base:
    i, tier, code, cat, sub, task, refs, it, flags = r[:9]
    sub = SUB_RENAME.get((code, sub), sub)
    code, sub = MOVE2.get(i) or MOVE.get(i, (code, sub))
    if i in REMOVE:
        removed.append([i, code, sub, task, refs, REMOVE[i]])
        continue
    note = ""
    label = labels[i]
    if i in O:
        task, label, note = O[i]
    fl = [LEGAL_FLAG if f == OLD_LEGAL_FLAG else f for f in (flags or "").split("; ") if f and not f.startswith("US law")]
    if i in IT_TAG:
        it = "IT/cyber" if IT_TAG[i] else ""
    if i in LEGAL and LEGAL_FLAG not in fl:
        fl.append(LEGAL_FLAG)
    rows.append({"id": i, "code": code, "sub": sub, "task": task, "label": label, "source": refs,
                 "india": note, "it": it or "", "flags": "; ".join(fl),
                 "tag": "Legal" if LEGAL_FLAG in fl else ""})
nid = max(r[0] for r in base)
for code, sub, task, label, basis in ADD:
    nid += 1
    rows.append({"id": nid, "code": code, "sub": sub, "task": task, "label": label, "source": f"India requirement: {basis}",
                 "india": "India addition", "it": "", "flags": "", "tag": "IN"})

for code, sub, task, label, legal in RAIVAN_ADD:
    nid += 1
    rows.append({"id": nid, "code": code, "sub": sub, "task": task, "label": label,
                 "source": "RAIVAN addition: red-team practice", "india": "", "it": "",
                 "flags": LEGAL_FLAG if legal else "", "tag": "Legal" if legal else ""})

for code, sub, task, label, legal, cyber in NEW:
    nid += 1
    rows.append({"id": nid, "code": code, "sub": sub, "task": task, "label": label,
                 "source": "RAIVAN addition: lesson review", "india": "", "it": "IT/cyber" if cyber else "",
                 "flags": LEGAL_FLAG if legal else "", "tag": "Legal" if legal else ""})

by_id = {r["id"]: r for r in rows}
assert set(MOVE2) | set(DUPLICATE) | set(DUPLICATE.values()) <= set(by_id)
for i, kept in DUPLICATE.items():
    dropped.append(["Duplicate", f'{i} ({by_id[i]["code"]}): {by_id[i]["task"]}. Same check as {kept} ({by_id[kept]["code"]}), which stays'])
rows = [r for r in rows if r["id"] not in DUPLICATE]

known = {(r["code"], r["sub"]) for r in rows if r["india"] != "India addition"}
bad = [(c, s) for c, s, *_ in ADD if (c, s) not in known] + [(c, s) for c, s, *_ in RAIVAN_ADD if (c, s) not in known] + [
    (c, s) for c, s in [n[:2] for n in NEW] + list(MOVE2.values()) if (c, s) not in base_subs]
assert not bad, f"unknown sub-categories for additions: {bad}"
for r in rows:
    assert 2 <= len(r["label"].split()) <= 6, (r["id"], r["label"])

rows.sort(key=lambda r: (TIER[r["code"]], ORDER.index(r["code"]), r["sub"].startswith("Cross"), r["sub"], r["id"]))

# ---- xlsx
wb = Workbook()
hf, fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="0E1A2E")


def sheet(ws, headers, data, widths):
    ws.append(headers)
    for c in ws[1]:
        c.font, c.fill = hf, fill
    for d in data:
        ws.append(list(d))
    for k, w in enumerate(widths):
        ws.column_dimensions[chr(65 + k)].width = w
    for row in ws.iter_rows(min_row=2):
        for c in row:
            c.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


# Curriculum columns (D32, D36): one CSV per approved category lesson in source/columns/.
COLS = {}
for f in sorted((S / "columns").glob("*.csv")):
    with open(f, newline="") as fh:
        for c in csv.DictReader(fh):
            COLS[int(c["task_id"])] = [c["level"], c["task_type"], c["lesson_id"], c["quiz_weight"]]
bad = [r["id"] for r in rows if COLS.get(r["id"], [None] * 3)[2] != r["code"]]
assert not bad and len(COLS) == len(rows), f"columns/*.csv out of step with the catalogue: {bad[:10]}"
sheet(wb.active, ["#", "RAIVAN stage", "Code", "Category", "Sub-category", "Task", "Short label", "Source (manual + line)",
                  "India adaptation", "IT/cyber", "Flags", "Level", "Task type", "Lesson ID", "Quiz weight"],
      [[r["id"], TIER[r["code"]], r["code"], NAMES[r["code"]], r["sub"], r["task"], r["label"], r["source"], r["india"],
        r["it"], r["flags"], *COLS.get(r["id"], ["", "", "", ""])] for r in rows],
      [6, 12, 7, 24, 28, 64, 30, 26, 30, 9, 18, 7, 9, 9, 10])
wb.active.title = "Catalogue"
cnt = Counter((TIER[r["code"]], r["code"], r["sub"]) for r in rows)
sheet(wb.create_sheet("Summary"), ["RAIVAN stage", "Code", "Category", "Sub-category", "Tasks"],
      [[t, c, NAMES[c], s, n] for (t, c, s), n in sorted(cnt.items(), key=lambda x: (x[0][0], ORDER.index(x[0][1]), x[0][2]))],
      [12, 7, 34, 44, 8])
sheet(wb.create_sheet("Core method"), ["CORE ID", "Task", "Lesson", "Level", "Related catalogue tasks", "Source"],
      [[*c, "RAIVAN addition: audit method"] for c in CORE], [10, 90, 8, 7, 22, 30])
sheet(wb.create_sheet("India changes"), ["#", "Code", "Change", "Task now reads"],
      [[r["id"], r["code"], r["india"], r["task"]] for r in rows if r["india"]], [6, 7, 40, 90])
sheet(wb.create_sheet("Removed - not for India"), ["#", "Code", "Sub-category", "Original task", "Source", "Why removed"],
      removed, [6, 7, 28, 60, 22, 50])
sheet(wb.create_sheet("Dropped"), ["Slice", "Dropped item and reason"], dropped, [10, 120])
sheet(wb.create_sheet("Case studies"), ["Case", "Section", "Ref", "Item", "Model grade", "Root cause", "Catalogue tasks"],
      CASES, [8, 16, 7, 90, 30, 10, 24])
sheet(wb.create_sheet("Question bank"), ["ID", "Lesson", "Level", "Type", "Question", "a", "b", "c", "d", "Answer",
                                         "Explanation", "Links"], Q, [10, 7, 6, 9, 60, 30, 30, 30, 30, 7, 40, 18])
PAPERS = build_papers(Q, S)
sheet(wb.create_sheet("Exam papers"), ["Paper", "Form", "Level", "Questions", "Pool", "Minutes", "Pass mark", "Item",
                                       "Question ID", "Lesson", "Answer"], sheet_rows(PAPERS),
      [14, 6, 8, 10, 7, 8, 9, 6, 12, 8, 7])
wb.save(S / "RAIVAN_Audit_Task_Catalogue.xlsx")
# Trainee copy (D29): the same workbook without the assessor-only sheets.
for name in ["Case studies", "Question bank", "Exam papers"]:
    del wb[name]
wb.save(S / "RAIVAN_Audit_Task_Catalogue_Trainee.xlsx")

# ---- question bank review file (assessors only, D29)
md = ["# RAIVAN Question Bank (assessors only)", "",
      "> ⛔ Never give this file to trainees (D29). Generated by the build from `source/question_bank.py`; edit there.", ""]
for lesson in sorted({q[1] for q in Q}):
    md += [f"## {lesson}", ""]
    for qid, _, lvl, typ, text, *opts, ans, expl, links in [q for q in Q if q[1] == lesson]:
        md += [f"**{qid}** · {typ} · {lvl} · {links}  ", f"{text}  ",
               " · ".join(f"{k}) {o}" for k, o in zip("abcd", opts)) + "  ", f"✅ **{ans}**. {expl}", ""]
(S / "Question_Bank.md").write_text("\n".join(md))

# ---- exam paper review files (assessors only, D29, D48)
(S / "exams").mkdir(exist_ok=True)
for paper in PAPERS:
    (S / "exams" / f"{paper[0]}.md").write_text(review_md(paper))

# ---- tree + tasks map + page
tree = defaultdict(lambda: defaultdict(Counter))
tasks = defaultdict(list)
for r in rows:
    tree[TIER[r["code"]]][r["code"]][r["sub"]] += 1
    tasks[f'{r["code"]}||{r["sub"]}'].append([r["label"], r["tag"]] if r["tag"] else r["label"])
data = [{"stage": t, "cats": [{"code": c, "name": NAMES[c], "subs": sorted(tree[t][c].items(),
         key=lambda x: (x[0].startswith("Cross"), -x[1]))} for c in sorted(tree[t], key=ORDER.index)]} for t in sorted(tree)]
(S / "RAIVAN_Audit_Task_Catalogue.json").write_text(json.dumps(data))
(S / "tasks.json").write_text(json.dumps(tasks, ensure_ascii=False, separators=(",", ":")))
page = (S / "flowchart_template.html").read_text().replace("__DATA__", json.dumps(data))
page = page.replace("__TASKS__", json.dumps(tasks, ensure_ascii=False, separators=(",", ":")).replace("</", "<\\/"))
(S / "raivan-framework.html").write_text(page)

print(f"tasks={len(rows)} adapted={len(O)} legal={sum(r['tag']=='Legal' for r in rows)} added={len(ADD)} new={len(NEW)} moved={len(MOVE2)} duplicates={len(DUPLICATE)} removed={len(removed)} core={len(CORE)}")
