import re
OUT = "g5_grd_pers_trn_output.md"
IN = "g5_grd_pers_trn_input.md"
lines = open(OUT, encoding="utf-8").read().split("\n")

def find(sub):
    hits = [i for i, l in enumerate(lines) if sub in l]
    assert len(hits) == 1, (sub, len(hits))
    return hits[0]

def remove(sub):
    del lines[find(sub)]

def replace(sub, new):
    lines[find(sub)] = new

def insert_after(sub, new):
    lines.insert(find(sub) + 1, new)

def insert_before(sub, new):
    lines.insert(find(sub), new)

# --- GRD fixes
replace("[M06 L315-L321; M06 L321; M06 L1500]",
        "- Verify officers observe, document and photograph suspicious behaviour and pre-attack indicators and hostile surveillance per policy [M06 L315-L321; M06 L321; M06 L1500-L1502]")
insert_after("Use contractor academies and guest-lecture networks",
    "- Deliver officer training by lecture, distance learning, job aids and OJT, using cost-saving options [M07 L2861-L2866]")
insert_after("Verify officers are tasked to detect subtle concerning behaviour",
    "- Train officers to take authoritative charge in initial emergency response [M06 L1450]")
insert_after("Coordinate officers with process, technology and law-enforcement liaison",
    "- Train specialised security personnel in complex tactical incidents such as active assailants [M03 L942]")
insert_after("Instruct officers on de-escalation, low-profile defensive posture",
    "- Maintain canine explosives detection teams with rest and handler training [M01 L2879]")

# --- PERS fix: reasonable accommodation item (input line 329) was missing
insert_after("Verify the drug-free workplace programme goals",
    "- Verify reasonable accommodation obligations before acting on substance-abuse cases in applicable jurisdictions [M04 L918]")

# --- TRN fixes
for sub in [
    "Sponsor a security programme that adapts content",
    "Train employees on EAP and confidential help-seeking channels",
    "Train staff on the investigative and training-programme standards",
    "Use training as an internal education hub",
    "Assess employee security behaviour rather than training completion",
    "Deliver employee-awareness and public-agency-linked",
    "Train staff on personalised policy and procedure scenarios about misconduct",
]:
    remove(sub)
replace("Deliver periodic employee communications using anonymised case histories",
        "- Deliver periodic employee communications using anonymised case histories of caught violators [M07 L817]")
replace("Train staff in workplace-based compliance",
        "- Deliver personalised policy and procedure training using scenario questions on misconduct [M04 L1266-L1273]")
replace("Deliver tiered WVPI training",
        "- Deliver tiered WVPI training: general employees, managers and supervisors, specialised TMT training [M06 L4169-L4172]")

open(OUT, "w", encoding="utf-8").write("\n".join(lines))
print("fixed", len(lines))
