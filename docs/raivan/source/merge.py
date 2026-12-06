"""Merge 7 reader outputs into one master table (CSV), recovering raw entries dropped in consolidation."""
import csv
import re
import sys
from pathlib import Path

T = Path(sys.argv[1])
CODES = "GOV RISK SITE BLDG ACC TECH GRD PERS INFO EXEC CRIS INV TEST METR MGMT TRN".split()
REMAP = {"ETHICS": "MGMT", "PHYS": "SITE", "TSCM": "INFO", "PROJ": "TECH", "SYS": "TECH",
         "INTEL": "RISK", "CONTRACT": "GRD"}
REF = re.compile(r"L(\d+)")
IT_WORDS = re.compile(r"\b(network|encrypt|firewall|password|wireless|wlan|wpa|software|server|malware|cyber|"
                      r"e-?mail|cloud|patch|antivirus|vpn|byod|laptop|usb|login|authentication|intrusion prevention|"
                      r"siem|endpoint|phishing|web ?site|database|backup tapes?|it department|logical access)\b", re.I)
WPV = re.compile(r"workplace violence|domestic violence|active (assailant|shooter)|hostile (employee|termination)", re.I)


def norm_code(c):
    c = c.strip().upper()
    c = REMAP.get(c, c)
    return c if c in CODES else None


def parse_consolidated(p):
    rows, code = [], None
    for line in p.read_text().splitlines():
        m = re.match(r"^##\s+([A-Z]+)\b", line)
        if m:
            code = norm_code(m.group(1)) or code
            continue
        if line.startswith("- "):
            text = line[2:].strip()
            m2 = re.match(r"\[([A-Za-z: ]+)\]\s*(.*)", text)  # tolerate inline tags
            c = code
            if m2:
                c = norm_code(m2.group(1).replace("NEW:", "")) or code
                text = m2.group(2)
            if c and REF.search(text):
                rows.append((c, text))
    return rows


def parse_raw(p):
    rows = []
    for line in p.read_text().splitlines():
        m = re.match(r"^- \[([A-Za-z: ]+)\]\s*(.*)", line)
        if m and REF.search(m.group(2)):
            c = norm_code(m.group(1).replace("NEW:", ""))
            if c:
                rows.append((c, m.group(2).strip()))
    return rows


def refs(text):
    return {int(x) for x in REF.findall(text)}


DROP = {("01", "Verify executive protection needs for senior officers and building owners")}
out, report = [], []
for i in ["01", "02", "03", "04", "05", "06", "07"]:
    cons = parse_consolidated(T / f"{i}_consolidated.md")
    raw = parse_raw(T / f"{i}_raw.md")
    covered = set().union(*(refs(t) for _, t in cons)) if cons else set()
    recovered = [(c, t) for c, t in raw if not (refs(t) & covered)]
    rows = cons + recovered
    kept = 0
    for c, t in rows:
        if any(i == d[0] and t.startswith(d[1]) for d in DROP):
            continue
        if i == "03" and c == "CRIS" and WPV.search(t):
            c = "PERS"
        it = "IT" if IT_WORDS.search(t) else ""
        out.append({"code": c, "task": t, "manual": i, "it_side": it, "source": "raw-recovered" if (c, t) in recovered else "consolidated"})
        kept += 1
    report.append(f"{i}: consolidated={len(cons)} raw={len(raw)} recovered_from_raw={len(recovered)} total={kept}")

with open(T / "master.csv", "w", newline="") as f:
    w = csv.DictWriter(f, fieldnames=["code", "task", "manual", "it_side", "source"])
    w.writeheader()
    w.writerows(sorted(out, key=lambda r: (CODES.index(r["code"]), r["manual"])))
print("\n".join(report))
print("TOTAL", len(out))
from collections import Counter
cc = Counter(r["code"] for r in out)
print(" ".join(f"{c}={cc[c]}" for c in CODES))
print("IT-side flagged:", sum(1 for r in out if r["it_side"]))
