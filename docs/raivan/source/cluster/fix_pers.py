import sys
path = sys.argv[1]
lines = open(path, encoding="utf-8").read().split("\n")

def remove(sub):
    global lines
    hits = [i for i, l in enumerate(lines) if sub in l]
    assert len(hits) == 1, (sub, len(hits))
    del lines[hits[0]]

def replace(sub, new):
    hits = [i for i, l in enumerate(lines) if sub in l]
    assert len(hits) == 1, (sub, len(hits))
    lines[hits[0]] = new

def insert_after(sub, new):
    hits = [i for i, l in enumerate(lines) if sub in l]
    assert len(hits) == 1, (sub, len(hits))
    lines.insert(hits[0] + 1, new)

remove("Verify pre-employment vetting ... (see sub 2)")
remove("Require screening to be consistent and documented")
remove("confirm all data are collected under written consent")
replace("Verify the applicant's personal data and the subject's application match", "- Confirm applicant's background, education, experience and skills so hiring decisions rest on facts [M04 L1901]")
insert_after("Conduct screening before a position is offered", "- Document screening as due diligence to support legal defence [M04 L1900]")
replace("Verify employment dates, education and credentials, and investigate claimed", "- Investigate and verify claimed credentials for misrepresentation at all levels, including C-suite [M04 L1862]")
remove("Verify the threat management team uses outside forensic experts")
remove("Verify the workplace violence policy is reviewed in cooperation")
remove("Verify supervisor-level WVPI reporting")
remove("Verify the TMT is supported by 24/7 intake")
remove("Verify the company's policy on employees who report protective orders")
remove("Verify a process exists to identify employees with a history of violence")
remove("Verify severe discipline passes no hidden threat")
remove("Verify stabilising measures are followed by a documented long-term plan")
remove("Apply red-flag cluster monitoring")
remove("Assess workplace violence peripheral issues")
remove("Maintain a threat or WPV intake and tiered response")
remove("Run a threat management team to identify, evaluate and manage early violence indicators")
replace("[M06 L3286; M06 L3566-L3572; M07 L3039]", "- Operate an anonymous, zero-retaliation hotline with resolved-complaint metrics, compliant with local privacy law [M06 L3286; M06 L3566-L3572]")
remove("Continue to act within the policy on mandated testing outcomes")
remove("Verify the company applies the progressive discipline matrix")
remove("Use mandated, equitable enforcement of policies for supervisory-level actions")
remove("Verify the company enforces zero tolerance for serious misconduct consistently")
remove("Verify an executive-signed WVPI policy specifies prohibited behaviours")
remove("Verify the employee's access is deactivated before termination meetings")
replace("[M06 L3346-L3347; M07 L2976-L2979]", "- Track absenteeism, workers' compensation and health-claim patterns linked to substance abuse [M06 L3346-L3347]")
open(path, "w", encoding="utf-8").write("\n".join(lines))
print("ok", len(lines))
