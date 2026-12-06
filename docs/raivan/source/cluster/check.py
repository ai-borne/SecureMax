import re
OUT = "g5_grd_pers_trn_output.md"
IN = "g5_grd_pers_trn_input.md"
out_lines = open(OUT, encoding="utf-8").read().split("\n")
inp = open(IN, encoding="utf-8").read().split("\n")

def norm(seg):
    return seg.replace("L", "").replace(" ", "")

# output: collect (manual, seg) per entry line
entries = []
for l in out_lines:
    if not l.startswith("- "):
        continue
    m = re.search(r"\[([^\[\]]*)\]( \(IT\))?\s*$", l)
    if not m:
        entries.append((None, set(), l, False)); continue
    toks = set()
    for t in m.group(1).split(";"):
        t = t.strip()
        mm = re.match(r"^(M\d\d)\s+(L.+)$", t)
        if mm:
            toks.add((mm.group(1), norm(mm.group(2))))
        else:
            print("UNPARSED TOKEN:", t, "|", l[:80])
    entries.append((None, toks, l, bool(m.group(2))))

allout = set()
for _, toks, _, _ in entries:
    allout |= toks

pat = re.compile(r"^- \[(M\d\d)( IT)?\] .* \((L[^()]*)\)")
missing = []
it_missing = []
n_task = 0
for n, l in enumerate(inp, start=1):
    m = pat.match(l)
    if not m:
        continue
    n_task += 1
    man, it, refs = m.groups()
    cur = man
    segs = []
    for part in refs.split(","):
        part = part.strip()
        mm = re.match(r"^(M\d\d)\s+(.*)$", part)
        if mm:
            cur = mm.group(1); part = mm.group(2)
        segs.append((cur, norm(part)))
    for s in segs:
        if s not in allout:
            missing.append((n, s))
    if it:
        ok = False
        for _, toks, line, isit in entries:
            if segs[0] in toks and isit:
                ok = True; break
        if not ok:
            it_missing.append(n)

print("input task lines:", n_task, "of file lines:", len(inp))
print("output entries:", len(entries))
print("missing segments:", missing[:50], len(missing))
print("IT flags missing:", it_missing)
