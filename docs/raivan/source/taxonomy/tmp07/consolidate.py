import re, collections
RAW = "/private/tmp/claude-501/-Users-sunil-Downloads-Security-Crawler/45f3e0c1-a0d8-4379-ba5c-76b27e19231f/scratchpad/taxonomy/07_raw.md"
OUT = "/private/tmp/claude-501/-Users-sunil-Downloads-Security-Crawler/45f3e0c1-a0d8-4379-ba5c-76b27e19231f/scratchpad/taxonomy/07_consolidated.md"
REMAP = {"ETHICS": "MGMT", "PHYS": "SITE", "TSCM": "INFO", "PROJ": "TECH"}
NAMES = [
 ("GOV", "Engagement scoping, authorisation, methodology, stakeholders, legal/regulatory & standards compliance"),
 ("RISK", "Threat, asset, vulnerability & risk assessment"),
 ("SITE", "Site, perimeter & environmental design"),
 ("BLDG", "Building & structural hardening"),
 ("ACC", "Access, visitor, key, credential, delivery & material control"),
 ("TECH", "Electronic security systems"),
 ("GRD", "Guard force / security officers"),
 ("PERS", "Personnel security & insider threat"),
 ("INFO", "Information asset protection, privacy, OPSEC, IT-physical, disposal, IP, TSCM"),
 ("EXEC", "Executive / principal protection, travel & meeting security"),
 ("CRIS", "Emergency response, crisis management, business continuity"),
 ("INV", "Investigations & due diligence"),
 ("TEST", "Testing & verification"),
 ("METR", "Metrics, findings reporting, cost-effectiveness/business case"),
 ("MGMT", "Security programme management, policy, ESRM governance, ethics, organisation"),
 ("TRN", "Security awareness & training"),
]
entry_re = re.compile(r"^- \[([A-Z]+)\] (.*)$")
groups = collections.OrderedDict((c, collections.OrderedDict()) for c, _ in NAMES)
raw_count = 0
unparsed = []
for line in open(RAW, encoding="utf-8"):
    line = line.rstrip("\n")
    m = entry_re.match(line)
    if not m:
        continue
    raw_count += 1
    code, body = m.group(1), m.group(2)
    code = REMAP.get(code, code)
    body = re.split(r" -- | -> ", body)[0].strip()
    refm = re.search(r"\s*\(((?:L\d+[^()]*))\)\s*$", body)
    if not refm:
        unparsed.append(line); continue
    refs = refm.group(1)
    text = body[:refm.start()].strip()
    key = re.sub(r"[^a-z0-9 ]", "", text.lower()).strip()
    if code not in groups:
        unparsed.append(line); continue
    g = groups[code]
    if key in g:
        g[key]["refs"].extend([r.strip() for r in refs.split(",")])
    else:
        g[key] = {"text": text, "refs": [r.strip() for r in refs.split(",")]}
total = 0
out = ["# Coverage: 07 PoA Security Management (Raivan Global PSAM)", "",
       "Source: /Users/sunil/Downloads/Security Crawler/cpp-pdfs/07 PoA Security Management.md (3,480 lines, fully read L1-L3480).", ""]
for code, name in NAMES:
    g = groups[code]
    out.append(f"## {code} — {name}")
    for key, v in g.items():
        seen = []
        for r in v["refs"]:
            if r not in seen: seen.append(r)
        total += 1
        out.append(f"- {v['text']} ({', '.join(seen)})")
    out.append("")
open(OUT, "w", encoding="utf-8").write("\n".join(out) + "\n")
print("RAW entries parsed:", raw_count)
print("CONSOLIDATED entries:", total)
print("Unparsed:", len(unparsed))
for u in unparsed: print("  ", u)
for code, _ in NAMES: print(code, len(groups[code]))
