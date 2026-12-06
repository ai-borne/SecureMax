"""Validate short labels from all slices and build tasks.json + the flowchart page."""
import json
import sys
from collections import defaultdict
from pathlib import Path

S = Path(sys.argv[1])
D = S / "short"
src, labels, problems = {}, {}, []
for f in sorted(D.glob("s*_input.txt")):
    for line in f.read_text().splitlines():
        if line.strip():
            i, code, sub, task = line.split("|", 3)
            src[int(i)] = (code, sub, task)
for f in sorted(D.glob("s*_output.txt")):
    for line in f.read_text().splitlines():
        if "|" not in line:
            continue
        i, lab = line.split("|", 1)
        try:
            labels[int(i.strip())] = lab.strip().rstrip(".")
        except ValueError:
            problems.append(f"bad line in {f.name}: {line[:80]}")

missing = sorted(set(src) - set(labels))
extra = sorted(set(labels) - set(src))
long_ = {i: l for i, l in labels.items() if i in src and not (2 <= len(l.split()) <= 5)}
print(f"source={len(src)} labelled={len(labels)} missing={len(missing)} extra={len(extra)} off-length={len(long_)}")
if missing:
    print("missing ids (first 30):", missing[:30])
for i, l in list(long_.items())[:15]:
    print(f"  off-length {i}: {l}")
for p in problems[:10]:
    print(" ", p)

tasks = defaultdict(list)
for i in sorted(src):
    code, sub, task = src[i]
    lab = labels.get(i) or " ".join(task.split()[:5])  # fallback only for missing ids, reported above
    if lab not in tasks[f"{code}||{sub}"]:
        tasks[f"{code}||{sub}"].append(lab)
(S / "tasks.json").write_text(json.dumps(tasks, ensure_ascii=False, separators=(",", ":")))
page = (S / "flowchart_template.html").read_text().replace("__DATA__", (S / "RAIVAN_Audit_Task_Catalogue.json").read_text())
page = page.replace("__TASKS__", (S / "tasks.json").read_text().replace("</", "<\\/"))
(S / "raivan-framework.html").write_text(page)
print("tasks.json bytes:", (S / "tasks.json").stat().st_size, "keys:", len(tasks))
