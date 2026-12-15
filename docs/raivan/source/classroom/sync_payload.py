"""Build the payload that brings the live trainee Sheet and lesson Docs up to date, in place (links must survive).

    python sync_payload.py <old docs/raivan folder>     # needs openpyxl

The old folder is the version now live (e.g. from `git archive <commit> docs/raivan`). Writes classroom/sync/Payload.gs
(generated, not committed). Paste it with SyncUpdate.gs into the "RAIVAN classroom builder" project; see SyncUpdate.gs.
"""
import difflib
import hashlib
import json
import re
import sys
from pathlib import Path

from openpyxl import load_workbook

from build import CUR, MODULES, OUT, trainee_text
from md_docx import INLINE

OLD = Path(sys.argv[1]).resolve()
XLSX = "catalogue/RAIVAN_Audit_Task_Catalogue_Trainee.xlsx"


def digest(x):
    return hashlib.sha256(json.dumps(x, ensure_ascii=False, separators=(",", ":")).encode()).hexdigest()


def visible(text):
    """Text as the Doc shows it, and the bold ranges [start, end] inside it."""
    out, bold, pos = "", [], 0
    for m in INLINE.finditer(text):
        out += text[pos:m.start()]
        start = len(out)
        out += visible(m[1] or m[2])[0] if m[3] is None else m[3]
        if m[1] is not None:
            bold.append([start, len(out) - 1])
        elif m[2] is not None:
            bold += [[start + a, start + b] for a, b in visible(m[2])[1]]
        pos = m.end()
    return out + text[pos:], bold


def blocks(md):
    """The Doc as a list of blocks: {"p": text, "b": bold ranges or None for headings} or {"t": rows}."""
    out, rows = [], []
    for line in md.split("\n") + [""]:
        if line.lstrip().startswith("|"):
            cells = [visible(c.strip().replace("\\|", "|"))[0].strip()
                     for c in re.split(r"(?<!\\)\|", line.strip()[1:].removesuffix("|"))]
            if not all(re.fullmatch(r":?-+:?", c) for c in cells):
                rows.append(cells)
            continue
        if rows:
            out.append({"t": rows})
            rows = []
        s = line.strip()
        if not s or s in ("---", "***"):
            continue
        head = re.match(r"#{1,4} (.*)", s)
        s = head[1] if head else re.sub(r"^([-*] |>[> ]*)", "", s)
        text, bold = visible(s)
        out.append({"p": text.strip(), "b": None if head else bold})
    return out


def sig(bs):
    return [digest(b.get("t", b.get("p")))[:10] for b in bs]


def doc_ops(a, b):
    ops = []
    for tag, i1, i2, j1, j2 in difflib.SequenceMatcher(None, sig(a), sig(b), autojunk=False).get_opcodes():
        if tag == "equal":
            continue
        assert tag in ("replace", "insert") and j2 - j1 >= i2 - i1, (tag, a[i1:i2], b[j1:j2])
        # changed blocks pair up by kind from the end; extra ones are inserted paragraphs
        extra = (j2 - j1) - (i2 - i1)
        new = b[j1:j2]
        if extra and i2 > i1:
            best = max(range(len(new)), key=lambda k: -difflib.SequenceMatcher(None, a[i1].get("p", ""), new[k].get("p", "")).ratio())
            new = [new.pop(best)] + new
        for k in range(i2 - i1):
            src = new[extra + k] if extra else new[k]
            assert ("t" in src) == ("t" in a[i1 + k]), (a[i1 + k], src)
            ops.append({"at": i1 + k, **src})
        for k in range(extra):
            assert "p" in new[k]
            ops.append({"before": i2 - (1 if i2 > i1 else 0), **new[k]})
    return ops


def docs():
    out = []
    for module, pattern in MODULES.items():
        for f in sorted(CUR.glob(pattern)):
            a = blocks(trainee_text((OLD / "curriculum" / f.relative_to(CUR)).read_text()))
            b = blocks(trainee_text(f.read_text()))
            if sig(a) != sig(b):
                out.append({"module": module, "name": f.stem.replace("_", " "), "old": sig(a), "new": sig(b), "ops": doc_ops(a, b)})
    return out


def sheet_rows(root, name):
    ws = load_workbook(root / XLSX, read_only=True)[name]
    return [["" if c is None else str(c) for c in r] for r in ws.iter_rows(values_only=True)]


def sheet():
    tabs = {}
    for name in ("Catalogue", "Summary", "Core method", "India changes", "Removed - not for India", "Dropped"):
        a, b = sheet_rows(OLD, name), sheet_rows(OUT.parent, name)
        have = {r[0]: r for r in a}
        keyed = name in ("Catalogue", "India changes")
        order = []
        for r in b[1:]:
            i = int(r[0]) if keyed else None
            if keyed and order and order[-1][1] == i - 1:
                order[-1][1] = i
            elif keyed:
                order.append([i, i])
        tabs[name] = {"old": digest(a), "new": digest(b), "cols": len(b[0]), "order": order if keyed else None,
                      "rows": [] if a == b else [r for r in b[1:] if not keyed or have.get(r[0]) != r]}
    return tabs


if __name__ == "__main__":
    data, tabs = docs(), sheet()
    dest = OUT / "sync" / "Payload.gs"
    dest.parent.mkdir(parents=True, exist_ok=True)
    dump = lambda x: json.dumps(x, ensure_ascii=False, separators=(",", ":"))  # noqa: E731
    dest.write_text(f"// Generated by source/classroom/sync_payload.py.\nconst SYNC_DOCS = {dump(data)};\nconst SYNC_TABS = {dump(tabs)};\n")
    for d in data:
        print(d["name"], "ops", len(d["ops"]), "inserts", sum("before" in o for o in d["ops"]))
    print({k: (len(v["rows"]), v["old"] == v["new"]) for k, v in tabs.items()}, dest.stat().st_size, "bytes")
