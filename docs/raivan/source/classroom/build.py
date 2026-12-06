"""Build the Google Classroom upload pack into docs/raivan/classroom/ (generated, not committed).

    python build.py            # standard library only

trainee/   safe to share with trainees: lessons, trainee catalogue, Trainee Packs.
assessor/  NEVER share: Data.gs (exam answer keys) and Code.gs for Apps Script (D29).
Only the files listed here are ever copied into trainee/ (an allow-list, never a glob of everything).
"""
import json
import re
import shutil
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]            # docs/raivan
CUR, SRC, OUT = ROOT / "curriculum", ROOT / "source", ROOT / "classroom"
sys.path[:0] = [str(SRC), str(Path(__file__).parent)]
from exam_papers import build_papers  # noqa: E402
from md_docx import write_docx  # noqa: E402
from question_bank import Q  # noqa: E402

MODULES = {"00 Core Module": "core/C-*.md"} | {
    f"0{n} Stage {n} {name}": f"stage-{n}/*.md"
    for n, name in enumerate(["Assess", "Anticipate", "Plan", "Prepare", "Train", "Assure"], 1)}


CODE = re.compile(r"\bD\d{1,2}\b")
# Sentences where the decision code carries the grammar, so dropping it is not enough.
REWORD = {"Grade by D26.": "Grade by the RAIVAN matrix.",
          "Use the D26 fix times": "Use the RAIVAN fix times",
          "This is the D21 rule": "This is the rule",
          "your own reports included: D27 follow-up": "your own reports included, at the follow-up",
          "(D25: attribute by role)": "(attribute by role)",
          "(D36: Teach)": "(Teach)",
          "D26 override": "override rule",
          "D19 for RAIVAN's own staff": "D19"}


def strip_codes(md):
    """Remove internal decision codes (D1, D2, ...) from text a trainee will read."""
    for old, new in REWORD.items():
        md = md.replace(old, new)

    def tidy(m):
        parts = re.split(r"([,;] )", m[2])               # keep the separators
        kept = [(sep, part) for sep, part in zip([""] + parts[1::2], parts[::2]) if not CODE.fullmatch(part)]
        if not kept:
            return ""
        return m[1] + "(" + kept[0][1] + "".join(sep + part for sep, part in kept[1:]) + ")"

    return re.sub(r"( ?)\(([^()\n]*\bD\d{1,2}\b[^()\n]*)\)", tidy, md)


def trainee_text(md):
    """Drop internal material: the status line and the trailing reviewer notes."""
    md = re.sub(r"^Status: .*\n", "", md, flags=re.M)
    note = re.search(r"^\*Notes? for the (legal )?reviews?\b", md, flags=re.M)
    if note:
        md = md[: note.start()]
    md = md.rstrip()
    while md.endswith("---"):
        md = md[:-3].rstrip()
    return strip_codes(md + "\n")


def check(md, name):
    for bad in ("Status:", "legal review (D18):", "Assessor Pack", "Assessors only", "Model grade"):
        assert bad not in md, f"{name}: internal text '{bad}' would reach trainees"
    assert not CODE.search(md), f"{name}: decision code {CODE.search(md)[0]} would reach trainees"


def build_trainee():
    n = 0
    for module, pattern in MODULES.items():
        for f in sorted(CUR.glob(pattern)):
            md = trainee_text(f.read_text())
            check(md, f.name)
            write_docx(md, OUT / "trainee" / module / f"{f.stem.replace('_', ' ')}.docx")
            n += 1
    assert n == 27, f"expected 27 lessons, built {n}"
    packs = [CUR / "core/case-study/CS-01_Trainee_Pack.md", *sorted((CUR / "case-study").glob("CS-0*_Trainee_Pack.md"))]
    for f in packs:
        md = strip_codes(re.sub(r"^Status: .*\n", "", f.read_text(), flags=re.M))
        assert not CODE.search(md), f"{f.name}: decision code {CODE.search(md)[0]}"
        for bad in ("Assessors only", "Model grade"):
            assert bad not in md, f"{f.name}: {bad}"
        write_docx(md, OUT / "trainee" / "Case studies (HOLD until legal review)" / f"{f.stem.replace('_', ' ')}.docx")
    shutil.copy(ROOT / "catalogue/RAIVAN_Audit_Task_Catalogue_Trainee.xlsx", OUT / "trainee")
    return n, len(packs)


def exam_title(pid, form):
    level = "L1" if pid.endswith("-L1") else "L2 and L3"
    what = "Core exam" if pid.startswith("CORE") else f"Stage {pid[5]} exam"
    return f"RAIVAN · {what} ({level}) · Form {form}"


def exam_intro(pid, minutes):
    """Instructions shown on the form and on the Classroom assignment (D49: closed book)."""
    if pid.startswith("CORE"):
        study = f"Study lessons C-01 to {'C-07' if pid.endswith('-L1') else 'C-11'} first."
    else:
        names = [f.stem.replace("_", " ") for f in sorted((CUR / f"stage-{pid[5]}").glob("*.md"))]
        assert names, pid
        study = f"Study these Stage {pid[5]} lessons first: {'; '.join(names)}."
    return (f"Closed book. {study}\n"
            f"Time allowed: {minutes} minutes. Pass mark: 80%. One answer per question. Do not share these questions.\n"
            "After you press Submit on the form, open the assignment in Classroom and press Mark as done.")


def build_assessor():
    forms = []
    for pid, _level, n, _pool, a, b in build_papers(Q, SRC):
        for form, qs in (("A", a), ("B", b)):
            forms.append({"title": exam_title(pid, form), "minutes": int(n * 1.5), "passMark": 80, "intro": exam_intro(pid, int(n * 1.5)),
                          "items": [{"q": q[4], "options": list(q[5:9]), "answer": "abcd".index(q[9])} for q in qs]})
    dest = OUT / "assessor"
    dest.mkdir(parents=True, exist_ok=True)
    (dest / "Data.gs").write_text("// ASSESSORS ONLY: contains answer keys. Generated by source/classroom/build.py.\n"
                                  "const FORMS = " + json.dumps(forms, ensure_ascii=False, indent=1) + ";\n")
    shutil.copy(SRC / "classroom/Code.gs", dest)
    return len(forms), sum(len(f["items"]) for f in forms)


if __name__ == "__main__":
    shutil.rmtree(OUT, ignore_errors=True)
    lessons, packs = build_trainee()
    forms, items = build_assessor()
    print(f"lessons={lessons} trainee_packs={packs} forms={forms} items={items} -> {OUT}")
