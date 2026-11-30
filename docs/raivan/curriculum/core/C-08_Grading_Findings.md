# C-08 · Grading Findings

**Core Module · L2, L3 · 75 min**
Status: ✅ Approved 30 Nov 2026. *The case facts go through the fact-check pass (D22) before release.*

---

## 1. Why it matters

**The Bandra residence attack, January 2025.**
- At night, an intruder got into a Bandra high-rise, reached a film actor's flat and stabbed him several times.
- Reports said the building guards were asleep. The intruder came up the stairs and in through a duct and bathroom-window route that nobody watched.

**The lesson.** No single gap there looked serious. A sleeping guard, an unwatched staircase and an unsecured window are each "Medium" on a checklist. Together they made an open path to the principal.

**For the auditor.** A wrong grade does as much damage as a missed finding. Grade too low, and the client fixes nothing. Grade everything Critical, and the client stops believing you.

## 2. Key concepts

### Grade the risk, not the gap
- **The same gap can earn different grades.** A dead CCTV camera on a godown wall is Low. The same camera over the children's room window is High.
- **Grade it for this client, this site, this threat** (C-02, C-05).

### Severity = Likelihood × Impact (D26)

**Likelihood.** How easily could this be exploited, on the evidence?

| Level | Meaning |
|---|---|
| Almost certain | Already happening, or anyone can use it now |
| Likely | An easy gap that a motivated person would find |
| Possible | Needs skill, inside knowledge or the right timing |
| Rare | Needs several failures at once, or specialist capability |

**Impact.** What happens to the client if it is exploited?

| Level | Meaning |
|---|---|
| Severe | Death or serious injury, kidnap, major loss, criminal or regulatory exposure |
| Major | Injury, significant theft or data loss, public embarrassment |
| Moderate | Limited loss that is contained |
| Minor | Inconvenience or administrative cost |

**The RAIVAN matrix**

| | Minor | Moderate | Major | Severe |
|---|---|---|---|---|
| **Almost certain** | Medium | High | Critical | Critical |
| **Likely** | Low | Medium | High | Critical |
| **Possible** | Low | Medium | High | High |
| **Rare** | Low | Low | Medium | High |

### Two override rules
- **An immediate threat to life is Critical,** whatever the matrix says. Report it at once (CORE-16).
- **Gaps that form a path are graded as one.** If three findings together let an intruder reach the principal, the path gets its own grade, and that grade sits above the grades of its parts.

### What each grade means for the client

| Grade | Action |
|---|---|
| **Critical** | Reported on the spot. Interim fix within 24 hours. |
| **High** | Fixed within 30 days |
| **Medium** | Fixed within 90 days |
| **Low** | Fixed at the next review, or the risk is accepted in writing |

### Count the controls that work
- **Compensating controls lower likelihood.** If there's no CCTV on the back wall but there is a dog and a verified hourly patrol, the gap is real but less likely to be used.
- **Count only controls you have evidence for** (C-06). A patrol that exists only in the register does not count.

### Every grade has a written reason
- One line: **"Likely × Severe = Critical, because the rear staircase is unlit, unlocked and unwatched, and it leads to the family floor."**
- No reason means no grade. The Lead Auditor sends it back.

### Calibrate as a team
- **Two auditors grade a sample of findings separately.** The Lead Auditor settles any difference with evidence, not with rank.
- **Software tools are an aid only.** The auditor owns the grade.

### Root cause: the symptom is not the cause

| Symptom (what you saw) | Root cause (why it happens) |
|---|---|
| A guard asleep at 0300 | 12-hour night shifts, 7 days a week, no relief, no supervisor checks |
| Leavers' access cards still active | No link between HR exit and the access-control admin |
| Visitor register written up afterwards | No one ever checks the register against the CCTV |

**Ask "why?" until you reach something management controls.** That's usually three to five whys.

**Four cause families:**
- **People:** training, fatigue, wages, morale.
- **Process:** no SOP, a wrong SOP, or an SOP nobody follows.
- **Technology:** missing, broken, or wrongly set up.
- **Oversight:** nobody checks, nobody owns it, no budget.

**Group the findings by cause.** One root cause often explains five findings. Fix the cause once, and all five close.

**Never stop at a person.** "The guard failed" is not a root cause. Changing the guard changes nothing (D25: attribute by role).

## 3. SF bridge

| You know | At RAIVAN |
|---|---|
| CARVER target analysis | The same thinking from the defender's side: what's critical, accessible and vulnerable |
| Casualty triage (P1 to P4) | Critical to Low: treat by urgency, not by how loud it is |
| Threat assessment and enemy courses of action | Likelihood, grounded in verified threats |
| The after-action review | Root cause: why it happened, not who failed |

**What to unlearn: "plan for the worst case."** On operations, the most dangerous enemy course of action drives the plan. In an audit, if you grade every gap at its worst case, everything is Critical and nothing gets fixed. Grade the likely case on the evidence.

**Also unlearn: "find the man responsible."** Look for the system that let him fail.

## 4. What good looks like, and common failures

| Good | Failure |
|---|---|
| "Likely × Severe = Critical, because…" | "Critical" with no reason |
| The same gap graded differently at two sites | One fixed grade per checklist item |
| Three linked gaps graded as one path | Three Mediums, and the path missed |
| Root cause: shift pattern and no supervision | Root cause: "the guard was careless" |
| Five findings grouped under one cause | Five separate fixes for one problem |
| Grades calibrated by the Lead Auditor | Each auditor grading on instinct |
| Two Criticals in a report of 40 findings | Thirty Criticals: crying wolf |

## 5. Audit checklist

**Tasks from the xlsx**

| # | Task |
|---|---|
| 391 | Determine evaluation levels for threat, vulnerability and impact by a multidisciplinary committee and document justification |
| 392 | Calculate risk (threat x vulnerability x impact, or V x T x AV) and rank risks in priority order |
| 393 | Rank risks by consequence to enterprise mission and objectives |
| 418 | Use software risk tools only as an aid; do not rely on them alone for intangible or character-of-risk factors |
| 458 | Assess vulnerabilities by observability and exploitability; for natural threats, assess early-warning capability |
| 459 | Identify and assess single points of failure and lack of redundancy across the site |
| 461 | Analyse investigation findings to identify the condition, weakness or opportunity that allowed the incident |
| 469 | Identify gaps between security needs and reality: management, technology and cultural gaps |
| 470 | Assess vulnerabilities from the adversary's perspective using verified threats |
| 2946 | Use root cause analysis to determine exactly why or how something occurred in exploratory inquiries |
| 3693 | Assess security survey results with multidisciplinary subject-matter experts to justify ratings |
| 3694 | Present risk results in priority order to guide decisions |

**New CORE rows** (approved; held on the xlsx "Core method" sheet)

| # | Task |
|---|---|
| CORE-22 | Grade every Non-compliant and Partly compliant task Critical, High, Medium or Low on the RAIVAN likelihood × impact matrix, with a one-line written reason |
| CORE-23 | Map findings that combine into a path to the principal or a critical asset, and grade the path as one finding |
| CORE-24 | Record the root cause (people, process, technology or oversight) of every High and Critical finding, and group findings that share a cause |
| CORE-25 | Have the Lead Auditor review and calibrate every grade before the report is written |

## 6. Quiz questions

1. **No CCTV covers the rear gate. A dog and a verified hourly patrol cover it instead. What does that change?**
   - a) Nothing. The gap is the gap
   - b) Likelihood drops, so the grade may drop ✅
   - c) Impact drops
2. **A fire exit on the family floor is chained shut. What grade, and when do you report it?** Answer: Critical (life safety), at once, to the client contact.
3. **You find an unlit service staircase, a guard asleep and an unlocked utility-duct door on the family floor. How do you grade them?** Answer: as one path to the principal, graded Critical, with the three gaps listed inside it.
4. **"Root cause: the night guard was negligent." What's wrong with this?** Answer: it names a person, not a cause. Ask why. Is it the shift length, the supervision, the training?
5. **Grade it: a Likely event with a Major impact.** Answer: High.
6. **Why not grade every gap Critical "to be safe"?** Answer: the client can't fix everything at once and stops trusting the grades. It also looks like fear-selling (C-11).
