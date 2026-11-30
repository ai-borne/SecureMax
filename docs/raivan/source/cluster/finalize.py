import re
OUT = "g5_grd_pers_trn_output.md"
lines = open(OUT, encoding="utf-8").read().split("\n")

def find(sub):
    hits = [i for i, l in enumerate(lines) if sub in l]
    assert len(hits) == 1, (sub, len(hits))
    return hits[0]

def replace(sub, new):
    lines[find(sub)] = new

def insert_after(sub, new):
    lines.insert(find(sub) + 1, new)

# coverage fixes
replace("[M06 L315-L321; M06 L321; M06 L1500-L1502]",
        "- Verify officers observe, document and photograph suspicious behaviour and pre-attack indicators and hostile surveillance per policy [M06 L315-L321; M06 L321; M06 L1500; M06 L1500-L1502]")
replace("Verify officer pre-employment background checks",
        "- Verify officer pre-employment background checks: employment, military, education and references [M01 L3764; M01 L3764-L3766]")
insert_after("Document screening as due diligence to support legal defence",
        "- Verify pre-employment vetting of staff with access to sensitive areas [M01 L1561]")
insert_after("Verify pre-employment vetting of staff with access",
        "- Verify hiring and recruitment initiatives, including ex-offender or tax-credit programmes, include security-approved screening criteria [M02 L1375-L1379]")
replace("Deliver tiered WVPI training",
        "- Deliver tiered WVPI training: general employees, managers and supervisors, specialised TMT training from qualified forensic experts [M06 L4169-L4172; M06 L4172]")

# replace NOTES with precise text
cut = lines.index("## NOTES")
lines = lines[:cut]
lines += [
"## NOTES",
"- CONFLICT (Rule 7, not averaged): M06 L261 says officers are not used to escort visitors routinely and the host employee escorts them; M01 L3705 says officers provide escort services for visitors. Both kept as separate entries under Observation, access & screening duties.",
"- Moved within this file: security-officer and security-staff screening, psychological evaluation and performance/incentive items (M01 L193, L197; M02 L200-L206) from PERS to GRD; officer training items from TRN to GRD (M01 L3778, M03 L1134, M03 L942, M06 L644-L750 officer/EP training, M06 L1450, M07 L2861-L2866, M01 L2879 canine teams).",
"- Moved within this file from PERS to TRN: M04 L1266-L1273 (policy scenario training), M05 L1948 (HIPAA training), M06 L3670 (drug and alcohol education), M06 L3992-L3998 (red-flag recognition training).",
"- Judgement calls for review: (a) 'Investigate ...' and investigator-training tasks sit in MISFILED (belongs to INV); reporting duties, testing policy, EAP referral and intervention steps stay in PERS. (b) IAP, cyber and travel awareness kept in TRN as staff awareness rather than INFO. (c) Crisis-specific training (earthquake, pandemic, CMT, recovery) listed as MISFILED (belongs to CRIS); utility shut-off as BLDG; manufacturer operator training as TECH.",
"- Tasks flagged IT are those carrying the IT tag in the input; any merged entry with at least one IT source carries (IT).",
"- No task was judged to be pure theory or history, so DROPPED is empty.",
"",
]
open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print("ok")
