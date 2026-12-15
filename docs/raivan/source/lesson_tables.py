"""Refresh the task tables and counts in the 16 category lessons from the catalogue xlsx.

    python lesson_tables.py            # needs openpyxl; run after india_build.py and copying the xlsx to catalogue/

Rewrites only generated parts: the 5.x headings and tables, the section 2 overview, the "Full list" line and the
flag counts. Teaching text is never touched. Key tasks are the rows with Quiz weight "Core" (D31).
"""
import re
from collections import defaultdict
from pathlib import Path

from openpyxl import load_workbook

ROOT = Path(__file__).resolve().parents[1]


def catalogue():
    ws = load_workbook(ROOT / "catalogue/RAIVAN_Audit_Task_Catalogue.xlsx", read_only=True)["Catalogue"]
    subs = defaultdict(list)
    for r in ws.iter_rows(min_row=2, values_only=True):
        subs[r[2], r[4]].append({"id": r[0], "task": r[5], "it": bool(r[9]), "level": r[11], "core": r[14] == "Core",
                                 "legal": "Legal: check before acting" in (r[10] or "")})
    return subs


def refresh(md, code, subs):
    mine = {s: sorted(v, key=lambda r: r["id"]) for (c, s), v in subs.items() if c == code}
    rows = [r for v in mine.values() for r in v]
    seen = set()

    def section(m):
        num, name = m[1], m[2]
        v = mine[name]
        seen.add(name)
        core = [r for r in v if r["core"]]
        table = "\n".join(f'| {r["id"]} | {r["task"]} | {r["level"]} | {"Legal" if r["legal"] else ""} |' for r in core)
        return (f"### {num} {name} ({len(core)} of {len(v)})\n\n| # | Task | Level | Flag |\n|---|---|---|---|\n"
                + table + "\n")

    md = re.sub(r"^### (5\.\d+) (.+?) \(\d+ of \d+\)\n\n\| # \| Task .*\n\|[-|]+\n(?:\|.*\n)+", section, md, flags=re.M)
    assert seen == set(mine), (code, seen ^ set(mine))
    n_core = sum(r["core"] for r in rows)

    def overview(m):
        v = mine[m[2]]
        return f'| {m[1]} | {m[2]} | {len(v)} | {sum(r["core"] for r in v)} |'

    md = re.sub(r"^\| (5\.\d+) \| (.+?) \| \d+ \| \d+ \|$", overview, md, flags=re.M)
    md = re.sub(r"^\| \| \*\*Total\*\* \|.*$", f"| | **Total** | **{len(rows)}** | **{n_core}** |", md, flags=re.M)
    rest = len(rows) - n_core
    tail = (f'the {rest} not shown above {"is" if rest == 1 else "are"} Quiz weight "Supporting")' if rest
            else 'all shown above and all Quiz weight "Core")')
    md = re.sub(rf"(Lesson ID = {code}\*\*) \(.*?\)\.", rf"\1 ({len(rows)} tasks{';' if rest else ','} {tail}.", md)
    legal, it = sum(r["legal"] for r in rows), sum(r["it"] for r in rows)
    md = re.sub(r"(Legal content: stage legal review \(D18\))\. .*\*$",
                rf"\1, cleared 6 Dec 2026. Legal flag: {legal}. IT/cyber tag: {it} (D40).*", md, count=1, flags=re.M)
    return md


if __name__ == "__main__":
    subs = catalogue()
    for f in sorted((ROOT / "curriculum").glob("stage-*/*.md")):
        old = f.read_text()
        new = refresh(old, f.name.split("_")[0], subs)
        if new != old:
            f.write_text(new)
            print("updated", f.name)
