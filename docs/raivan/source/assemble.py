"""Assemble 8 cluster outputs into the final RAIVAN audit-task catalogue (xlsx + summary)."""
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

from openpyxl import Workbook
from openpyxl.styles import Alignment, Font, PatternFill

C, OUT = Path(sys.argv[1]), Path(sys.argv[2])
NAMES = {
    "GOV": "Engagement, legal & compliance", "RISK": "Threat & risk assessment",
    "SITE": "Site, perimeter & environmental design", "BLDG": "Building & structural hardening",
    "ACC": "Access, visitor, key & material control", "TECH": "Electronic security systems",
    "GRD": "Guard force", "PERS": "Personnel security & insider threat",
    "INFO": "Information protection & OPSEC", "EXEC": "Executive / principal protection",
    "CRIS": "Emergency, crisis & continuity", "INV": "Investigations & due diligence",
    "TEST": "Testing & verification", "METR": "Metrics, reporting & corrective action",
    "MGMT": "Security programme management", "TRN": "Awareness & training",
}
TIER = {"GOV": "1 Assess", "RISK": "1 Assess", "PERS": "2 Anticipate", "INFO": "2 Anticipate",
        "EXEC": "2 Anticipate", "SITE": "3 Plan", "BLDG": "3 Plan", "ACC": "3 Plan", "TECH": "3 Plan",
        "CRIS": "4 Prepare", "GRD": "5 Train", "TRN": "5 Train", "TEST": "6 Assure", "INV": "6 Assure",
        "METR": "6 Assure", "MGMT": "6 Assure"}
ORDER = list(NAMES)
US = re.compile(r"\b(federal|state law|OSHA|FTC|HIPAA|HITECH|SOX|Sarbanes|ADA\b|EEOC|FCRA|NLRA|FBI|U\.S\.|"
                r"marijuana|Title VII|GLBA|FERPA|Clery|FEMA|NIMS|ICS-?\d|Miranda|Weingarten|EPPA|"
                r"UL \d|NFPA|ANSI|ASTM|ASHRAE|IESNA|GSA|DoD|PCI)\b")
INDIA_LEGAL = re.compile(r"polygraph|lie detect|covert(ly)? record|wiretap|intercept|pretext", re.I)
CONFLICT = re.compile(r"escort visitors|escort(ing)? visitors", re.I)

rows, dropped = [], []
for f in sorted(C.glob("g*_output.md")):
    code = sub = None
    mode = "normal"
    for line in f.read_text().splitlines():
        m = re.match(r"^#\s+([A-Z]{3,4})\b", line)
        if m and m.group(1) in NAMES:
            code, mode = m.group(1), "normal"
            continue
        m = re.match(r"^##\s+(.*)", line)
        if m:
            h = m.group(1)
            mm = re.search(r"MISFILED \(belongs to ([A-Z]{3,4})\)", h)
            if mm:
                mode, sub, code_target = "misfiled", "Cross-filed from other categories", mm.group(1)
            elif h.startswith("DROPPED"):
                mode = "dropped"
            elif h.startswith("NOTES"):
                mode = "notes"
            else:
                mode, sub = "normal", re.sub(r"\s*\(\d+ (tasks|entries)?\)?\s*$", "", h).strip()
            continue
        if not line.startswith("- ") or mode == "notes":
            continue
        text = line[2:].strip()
        if mode == "dropped":
            if "none" not in text.lower()[:12]:
                dropped.append((f.stem.split("_")[0], text))
            continue
        c = code_target if mode == "misfiled" else code
        if c not in NAMES:
            continue
        it = "(IT)" in text or bool(re.search(r"\[M\d\d IT\]", text))
        refs = "; ".join(re.findall(r"\[([^\]]*M\d\d[^\]]*)\]", text)) or "; ".join(re.findall(r"\(([^)]*L\d+[^)]*)\)", text))
        task = re.sub(r"\s*\[[^\]]*\]", "", text)
        task = re.sub(r"\s*\((IT|listed under [A-Z]+)\)", "", task)
        task = re.sub(r"\s*\(L\d[^)]*\)\s*$", "", task).strip(" .")
        if not refs:
            mm = re.findall(r"M\d\d", text)
            refs = " ".join(mm)
        flags = []
        if US.search(text):
            flags.append("US law/standard - map to Indian equivalent")
        if INDIA_LEGAL.search(text):
            flags.append("India legal review")
        if CONFLICT.search(text):
            flags.append("SOURCE CONFLICT (M06 L261 vs M01 L3705)")
        rows.append({"tier": TIER[c], "code": c, "category": NAMES[c], "sub": sub or "General", "task": task,
                     "refs": refs, "it": "IT/cyber" if it else "", "flags": "; ".join(flags)})

rows.sort(key=lambda r: (r["tier"], ORDER.index(r["code"]), r["sub"] == "Cross-filed from other categories", r["sub"]))
wb = Workbook()
hdr_font, fill = Font(bold=True, color="FFFFFF"), PatternFill("solid", fgColor="0E1A2E")


def sheet(ws, headers, data, widths):
    ws.append(headers)
    for cell in ws[1]:
        cell.font, cell.fill = hdr_font, fill
    for d in data:
        ws.append(d)
    for i, w in enumerate(widths):
        ws.column_dimensions[chr(65 + i)].width = w
    for r in ws.iter_rows(min_row=2):
        for cell in r:
            cell.alignment = Alignment(wrap_text=True, vertical="top")
    ws.freeze_panes = "A2"
    ws.auto_filter.ref = ws.dimensions


ws = wb.active
ws.title = "Catalogue"
sheet(ws, ["#", "RAIVAN stage", "Code", "Category", "Sub-category", "Task", "Source (manual + line)", "IT/cyber", "Flags"],
      [[i + 1, r["tier"], r["code"], r["category"], r["sub"], r["task"], r["refs"], r["it"], r["flags"]] for i, r in enumerate(rows)],
      [6, 12, 7, 26, 30, 70, 28, 9, 30])
cnt = Counter((r["tier"], r["code"], r["sub"]) for r in rows)
sheet(wb.create_sheet("Summary"), ["RAIVAN stage", "Code", "Category", "Sub-category", "Tasks"],
      [[t, c, NAMES[c], s, n] for (t, c, s), n in sorted(cnt.items(), key=lambda x: (x[0][0], ORDER.index(x[0][1]), x[0][2]))],
      [12, 7, 34, 44, 8])
sheet(wb.create_sheet("Dropped"), ["Slice", "Dropped item and reason"], dropped, [10, 120])
wb.save(OUT)
import json
tree = defaultdict(lambda: defaultdict(Counter))
for r in rows:
    tree[r["tier"]][r["code"]][r["sub"]] += 1
json.dump([{"stage": t, "cats": [{"code": c, "name": NAMES[c], "subs": sorted(tree[t][c].items(), key=lambda x: (x[0].startswith("Cross"), -x[1]))}
            for c in sorted(tree[t], key=ORDER.index)]} for t in sorted(tree)], open(OUT.with_suffix(".json"), "w"))

# console summary
by_code = defaultdict(Counter)
for r in rows:
    by_code[r["code"]][r["sub"]] += 1
print("TOTAL", len(rows), "DROPPED", len(dropped), "IT", sum(1 for r in rows if r["it"]),
      "US-flag", sum("US law" in r["flags"] for r in rows), "India-legal", sum("India legal" in r["flags"] for r in rows),
      "conflict", sum("CONFLICT" in r["flags"] for r in rows))
for c in sorted(by_code, key=lambda c: (TIER[c], ORDER.index(c))):
    subs = by_code[c]
    print(f"\n{TIER[c]} | {c} {NAMES[c]} = {sum(subs.values())}")
    print("   " + " | ".join(f"{s} {n}" for s, n in sorted(subs.items(), key=lambda x: (x[0].startswith('Cross'), -x[1]))))
