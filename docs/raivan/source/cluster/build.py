import re
OUT = "g5_grd_pers_trn_output.md"
IN = "g5_grd_pers_trn_input.md"
out = open(OUT, encoding="utf-8").read().split("\n")
inp = open(IN, encoding="utf-8").read().split("\n")

# 1. move "authoritative charge" line from Observation section into Response section
idx = [i for i, l in enumerate(out) if "take authoritative charge" in l]
assert len(idx) == 1
line = out.pop(idx[0])
idx = [i for i, l in enumerate(out) if "Coordinate officers with process" in l]
assert len(idx) == 1
out.insert(idx[0] + 1, line)

# 2. parse input task lines
pat = re.compile(r"^- \[(M\d\d)( IT)?\] (.*) \((L[^()]*)\)(.*)$")
def parse(n):
    l = inp[n - 1]
    m = pat.match(l)
    assert m, (n, l)
    man, it, text, refs, tail = m.groups()
    segs = []
    cur = man
    for part in refs.split(","):
        part = part.strip()
        mm = re.match(r"^M(\d\d)\s+(L.*)$", part)
        if mm:
            cur = "M" + mm.group(1); part = mm.group(2)
        segs.append(f"{cur} {part.replace('L', 'L', 1)}")
    # normalise: keep as "M01 L123-L125" style
    tag = "; ".join(segs)
    return text.strip(), f"[{tag}]" + (" (IT)" if it else "")

def entry(n):
    t, r = parse(n)
    return f"- {t} {r}"

groups = [
    ("INV", list(range(269, 274)) + list(range(303, 329)) + [330, 331, 332, 334, 338, 339, 340, 347, 348, 353, 354, 355, 356, 357, 358, 359, 360, 428]),
    ("INV", list(range(593, 603)) + [609] + list(range(611, 620))),
    ("CRIS", [571, 576, 577, 581, 582, 770]),
    ("TECH", [558, 559]),
    ("BLDG", [575]),
]
sections = {}
for code, nums in groups:
    sections.setdefault(code, []).extend(nums)

# Verify every misfiled number is a task line in the expected CODE block
for code, nums in sections.items():
    for n in nums:
        assert pat.match(inp[n - 1]), n

tail = []
for code in ["INV", "CRIS", "TECH", "BLDG"]:
    tail.append(f"\n## MISFILED (belongs to {code})")
    for n in sections[code]:
        tail.append(entry(n))

tail.append("\n## DROPPED")
tail.append("- None. No task was judged to be pure theory or history; ambiguous items were kept.")

tail.append("\n## NOTES")
tail.append("- CONFLICT (Rule 7, not averaged): M06 L261 says officers are not used to escort visitors routinely and the host employee escorts them; M01 L3705 says officers provide escort services for visitors. Both kept as separate entries under Observation, access & screening duties.")
tail.append("- Moved within file: M01 L3764-L3766 and M07 L2683-L2685 style officer screening, and M02 L200-L206 security-staff performance and incentive items, were placed under GRD; M06 L1400-level and other officer training items under TRN were placed under GRD Training; M03 L942, M01 L2879, M07 L2861-L2866 and M06 L1450 were placed under GRD; M04 L1266-L1273 and M06 L3670 education items under TRN.")
tail.append("- Items sitting under PERS in the input but judged to be training were moved to TRN: M04 L1266-L1273, M05 L1948, M06 L3670, M06 L3992-L3998.")
tail.append("- Not all 'Investigate ...' tasks were moved: where an item is about the insider-threat or policy side (for example reporting duties, substance policy, or EAP referral) it stays in PERS. Judgement call, flagged for review.")
tail.append("- IT flag: applied where any merged source carried the IT tag.")
tail.append("- Merging was limited to identical checks within one sub-category; where two manuals phrase the same check differently, refs from both are listed on one entry.")

# 3. Fill counts for sub-category headings
text = "\n".join(out + tail)
lines2 = text.split("\n")
res = []
head_idx = None
counts = []
for i, l in enumerate(lines2):
    if l.startswith("## ") and "(N tasks)" in l:
        head_idx = len(res)
        res.append(l)
        counts.append(0)
        continue
    if l.startswith("- ") and head_idx is not None:
        counts[-1] += 1
    if l.startswith("## ") and "(N tasks)" not in l:
        head_idx = None
    res.append(l)
# rewrite headings
k = 0
final = []
for l in res:
    if l.startswith("## ") and "(N tasks)" in l:
        final.append(l.replace("(N tasks)", f"({counts[k]} tasks)")); k += 1
    else:
        final.append(l)
open(OUT, "w", encoding="utf-8").write("\n".join(final))
print("headings filled:", k, "counts:", counts)
