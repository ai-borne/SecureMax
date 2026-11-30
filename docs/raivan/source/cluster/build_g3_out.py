import re, sys, collections
sys.path.insert(0, "/private/tmp/claude-501/-Users-sunil-Downloads-Security-Crawler/45f3e0c1-a0d8-4379-ba5c-76b27e19231f/scratchpad/cluster")
import build_g3_map as M
IN = "/private/tmp/claude-501/-Users-sunil-Downloads-Security-Crawler/45f3e0c1-a0d8-4379-ba5c-76b27e19231f/scratchpad/cluster/g3_risk_test_site_bldg_input.md"
OUT = "/private/tmp/claude-501/-Users-sunil-Downloads-Security-Crawler/45f3e0c1-a0d8-4379-ba5c-76b27e19231f/scratchpad/cluster/g3_risk_test_site_bldg_output.md"
raw = open(IN).read().split("\n")
if raw and raw[-1] == "": raw = raw[:-1]
task = {}
for i, l in enumerate(raw, 1):
    if l.startswith("- "):
        m = re.match(r"^- \[(M\d\d)( IT)?\] (.*) \((L[^()]*)\)$", l)
        assert m, f"unparsed line {i}: {l}"
        task[i] = dict(man=m.group(1), it=bool(m.group(2)), text=m.group(3), ref=m.group(4))
heads = {i: l for i, l in enumerate(raw, 1) if l.startswith("## ")}
# coverage
used = collections.Counter()
def walk(groups):
    for _, gl in groups:
        for g in gl:
            for n in g: used[n] += 1
def walk_d(d):
    for _, gl in d.items():
        for g in gl:
            for n in g: used[n] += 1
walk(M.RISK); walk(M.TEST); walk(M.SITE); walk(M.BLDG)
walk_d(M.RISK_MISFILE); walk_d(M.TEST_MISFILE); walk_d(M.SITE_MISFILE); walk_d(M.BLDG_MISFILE)
# RISK tasks: which head section do lines belong to? derive by heading position
def section(i):
    cur = None
    for h in sorted(heads):
        if h <= i: cur = heads[h]
    return cur
missing = [i for i in task if used[i] == 0]
dups = [i for i in task if used[i] > 1]
print("task lines:", len(task), "heads:", heads)
print("missing:", missing)
print("duplicates:", dups)

def entry(g):
    canon = task[g[0]]
    refs = "; ".join(f"{task[n]['man']} {task[n]['ref']}" for n in g)
    it = any(task[n]['it'] for n in g)
    return f"- {canon['text']} [{refs}]" + (" (IT)" if it else "")

names = {"RISK": "Threat, asset, vulnerability & risk assessment", "TEST": "Testing & verification",
         "SITE": "Site, perimeter & environmental design", "BLDG": "Building & structural hardening"}
maps = {"RISK": M.RISK, "TEST": M.TEST, "SITE": M.SITE, "BLDG": M.BLDG}
misf = {"RISK": M.RISK_MISFILE, "TEST": M.TEST_MISFILE, "SITE": M.SITE_MISFILE, "BLDG": M.BLDG_MISFILE}
out = []
stats = {}
for code in ["RISK", "TEST", "SITE", "BLDG"]:
    out.append(f"# {code} — {names[code]}")
    stats[code] = []
    for sub, groups in maps[code]:
        ents = [entry(g) for g in groups]
        out.append(f"## {sub} ({len(ents)} tasks)")
        out += ents
        stats[code].append((sub, len(ents)))
# MISFILED
mis_by_target = collections.OrderedDict()
mis_count = 0
for code in ["RISK", "TEST", "SITE", "BLDG"]:
    for tgt, groups in misf[code].items():
        for g in groups:
            mis_by_target.setdefault(tgt, []).append((code, entry(g)))
            mis_count += len(g)
for tgt, items in mis_by_target.items():
    out.append(f"## MISFILED (belongs to {tgt})")
    for src, e in items:
        out.append(e + f" [from {src}]" if False else e)
out.append("## DROPPED")
out.append("None (0 entries dropped; no task was judged to be pure theory or history).")
open(OUT, "w").write("\n".join(out) + "\n")
for code in stats:
    print(code, "entries:", sum(n for _, n in stats[code]), [(s, n) for s, n in stats[code]])
print("misfiled lines:", mis_count, {k: len(v) for k, v in mis_by_target.items()})
