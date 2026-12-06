"""Check every (manual, line) ref in a cluster input survives in its output."""
import re
import sys
from pathlib import Path

inp, out = Path(sys.argv[1]), Path(sys.argv[2])


def in_refs(text):
    pairs = set()
    for line in text.splitlines():
        m = re.match(r"^- \[M(\d\d)", line)
        if m:
            for n in re.findall(r"L(\d+)", line):
                pairs.add((m.group(1), int(n)))
    return pairs


def out_refs(text):
    pairs = set()
    for seg in re.findall(r"M(\d\d)\s*([^\];M]*)", text):
        man, rest = seg
        for a, b in re.findall(r"L?(\d+)(?:\s*[-–]\s*L?(\d+))?", rest):
            a = int(a)
            b = int(b) if b else a
            if 0 < b - a < 400:
                pairs.update((man, n) for n in range(a, b + 1))
            pairs.add((man, a))
    return pairs


i, o = in_refs(inp.read_text()), out_refs(out.read_text())
missing = sorted(i - o)
entries = sum(1 for l in out.read_text().splitlines() if l.startswith("- "))
print(f"input refs={len(i)} missing_in_output={len(missing)} output_bullets={entries}")
print("sample missing:", missing[:15])
