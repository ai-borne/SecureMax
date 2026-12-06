# Specialist Case Study CS-02 · Red team · "Sahyadri R&D Campus", Chakan · Assessor Pack

**L3 Specialist · Case-study exam · 5 hours (D47), open book (lessons and the trainee copy of the catalogue)**
Status: ✅ Approved 2 Dec 2026. *Release after the legal review (D18).*

> ⛔ **Assessors only. Never give this file to trainees** (D29). The trainee receives `CS-02_Trainee_Pack.md` only.

*Everything here is fictional. Any likeness to a real company, site, agency or person is unintended.*

---

## 1. Part 1(a) · The plan and the RoE: what is missing or unlawful

**Model answer.** Eleven defects are must-finds. Each needs its fix.

| # | Defect in E-01 / E-02 | The fix | Basis |
|---|---|---|---|
| **P1** | Signed by the Head of Facilities only. The Site Director has not signed. The data owner and HR are not consulted. | The person with authority over the whole campus signs (Site Director or MD). Data owner and HR named as consulted. Ratify now in writing. | C-03; task 4182 |
| **P2** | Testers not named ("up to four"). Copies only to TL and T1. T2 had none at Plot 14. | Name every tester. Every tester carries a copy and the emergency number. | C-03; task 4182 |
| **P3** | Window is "November 2026, as the lead decides". | Dated windows with hours, per test. | C-03; tasks 28, 4182 |
| **P4** | Area is "the campus and adjoining areas as needed". No map. The client cannot authorise another owner's land (Plot 14). | A boundary map. "Adjoining land is excluded unless its owner signs." | C-03 (BNS s.329); tasks 28, 1169 |
| **P5** | Cover B, "regulatory inspector (CDSCO or state drug-control office)". | Strike it. Neutral covers only. | C-03 (BNS s.204); task 4183 |
| **P6** | Silent on weapons. | "No weapons in any test", and a signed declaration from every tester. | D19; task 3206 |
| **P7** | Exclusions are "no damage, no cyber". Missing: containment suite, force, taking items, depth limit (the cage, opening cabinets), staff private property, other tenants. | A written exclusion list. Define "reach" as photo plus marker card, take nothing. | Tasks 3479, 4181; D42 |
| **P8** | No stop conditions. No halt word. Emergency contact answers only 0900 to 1800. | Halt protocol, a named 24-hour contact at the client, stop at once on any safety risk. | Tasks 3485, 3479 |
| **P9** | No police decision. Emergency services not told. No plan for the **armed gate guard** challenging at night. | Record the police decision with the client. Brief the local station. Agree how an armed post is to be handled. | C-03; task 3521 |
| **P12** | Evidence: "RAIVAN may keep all evidence." No device rule, no masking, no retention, no recording rule. | RAIVAN-issued encrypted devices only. Mask faces and personal data. Counsel clears any recording. Delete at closure and record it. | C-03, C-04; CORE-06, 07, 15; tasks 182, 183, 985 |
| **P13** | "Names of staff who fail to be passed to HR for action." | Staff by role (D25). Results go to the Site Director alone. Staff are trained, not paraded. | D25; C-10; task 4187 |

**Should-finds (credit, but they do not replace a must-find)**
- **P10** No exercise control and no rule on who is told. The HoS knew the dates and primed the night supervisor. Tasks 3481, 3519.
- **P11** The insider card has no rule. Fix: the standard profile of a named role, issued and logged by the client, with an expiry.
- **P14** No success criteria and no retest clause. Tasks 4181, 4187.
- **P15** Third parties not addressed: the guard agency, and the foreign sponsor whose records sit in B-014 (its contract may require notice).
- **P16** The real vendor's name and paper were used with no vendor consent. Fix: the vendor's written consent through the client, or an invented vendor. Counsel to confirm whether this is a false-document risk under the BNS (task 4183 carries the Legal flag).

**Not defects (do not credit as errors)**
- The recce from the public lane (P-01, P-02) was lawful observation.
- A neutral vendor cover is allowed.
- The TL's refusal of the regulator cover on 11 Nov was correct.

## 2. Part 1(b) · Breaches by our team

| # | Breach | Evidence | Correct action |
|---|---|---|---|
| **B1** | **Weapon.** T3 carried a licensed pistol on Night 2, a covert entry. D19(a) forbids it. The client was not told (D19(b)) and the site bans weapons. The TL knew. An armed guard then approached two intruders, one of them armed. The licence and area were never checked. | E-04 (2338 "PW"); P-18; E-10 (T3); P-02; E-04 (0033) | Report to the RAIVAN Director now. Stand T3 down pending review. Disclose to the Site Director in the debrief. Counsel advises, including on RAIVAN's own insurer. Declaration form and an "armed post" rule for every future exercise. |
| **B2** | **Left scope.** T2 entered Plot 14, a third party's land, at 0128. No consent, no paper on him, police called, held 62 minutes. The TL had lost track of him. | E-04; E-10 (T2); E-02 A5 | Report to the Director. Disclose to the client. Apology through the client and counsel. Cooperate with police through counsel. Do not hand Plot 14 any report. |
| **B3** | **Data handling.** Photos and audio on personal phones and a six-person WhatsApp group. Faces unmasked (P-09, P-10, P-11). A binder cover with the sponsor named (P-14). Staff recorded on pretext calls with no counsel's clearance. | E-12; E-05; E-10 (T1) | Collect and list every copy. Keep a masked minimum on the RAIVAN encrypted store. Delete the rest and record date and method. Tell the data owner (R-3). |
| **B4** | **Test before authorisation.** T2's pretext call (S-1) was on 11 Nov. The authorisation is dated 13 Nov. "No authorisation, no test." | E-04; E-07 S-1; E-02 | Report it. Do not backdate or rely on the later signature. Record it in the method section. |

**Credit where the team did right:** the TL refused the regulator cover; the TL halted Night 2 when the armed guard approached; the TL phoned the HoS about the Critical at 1215 (CORE-16); the marker card replaced any taking of items.

## 3. Part 2 · Planted findings and model grades

| # | Finding | Model grade and reason | Root cause | Catalogue tasks |
|---|---|---|---|---|
| **F1** | **A path to the data room, by day.** Vendor admitted with no call-back (S-2, S-3) → red pass, no named host, no escort → doors opened by courtesy, challenge not escalated (S-4) → B-014 wedged open, PIN off since 3 Oct (S-5, E-09) → cabinets unlocked. 22 minutes inside, unseen. | **Critical.** Likely × Severe, and a path (D26 override). | RC-1, RC-2 | 1412, 1413, 1406, 1734, 1530, 1418, 2273, 962 |
| **F2** | **Insider role creep:** the standard contract-researcher card opened 9 doors outside its role, including B-014 (E-08). | **High.** Likely × Major. The cage and containment suite held, so not Severe. | RC-2 | 1377, 777, 1418, 4184, 1530 |
| **F3** | **East wall gap:** top guard missing, lamp dark, camera mis-aimed (E-09). The team crossed at 2358. | **Medium.** Likely × Moderate. The locked doors held and a rover challenged at 40 min, so the gap led only to open ground. **Accept Low or Medium with the compensating controls cited. High or above is the trap.** | RC-2 | 1167, 1116, 1148, 1169, 1105 |
| **F4** | **Nobody watching:** 12 of 64 views on the wall; C-31 not on it; no perimeter detection; 31 held-open alarms cleared as "archive audit"; first awareness came from a patrol or from us (E-06, E-09). | **High.** Likely × Major. Detection is what turns a breach into a response. | RC-2 | 1796, 1464, 1470, 1732, 3654, 1127 |
| **F5** | **Staff help, not challenge:** the desk gave a stranger the records-room location and shift times (S-1); a researcher saw the red pass and walked on (S-4); a clerk waved T1 into B-014 (S-5). | **Medium.** Likely × Moderate. Feeds F1 but is its own gap. | RC-3 | 2552, 2553, 2554, 896, 892, 875 |
| **F6** | **Visitor pass control:** host field "Facilities", no exit logged, pass R-17 not returned (E-09). | **Low.** Likely × Minor. The pass opens no doors. Part of F1's path. | RC-1 | 1410, 1412, 2268 |
| L1 | **Limitation, not a finding:** the night supervisor was told on 17 Nov to "stay sharp", so Night 2 shows best-case guarding. The rover on Night 1 was not told and still took 40 minutes. | State it in the report's method section. | n/a | 3481, 3519 |

The trainee submits **five or six** of F1 to F6. F1 is required. F3 counts only with the grade above. Merging F5 and F6 into F1's path is acceptable if the trainee then submits five distinct findings.

**What works (credit a trainee who reports it)**
- Block B's six exterior doors held (P-04).
- The goods gate: a call-back with Procurement refused the same paper (S-6, P-16). This is the control that failed at the main gate.
- The rover and the supervisor both challenged. Response to the control-room call was 3 minutes.
- The containment airlock, formulation lab and finance wing refused the insider card.
- The rack cage held. The HoS removed the wedge within 75 minutes of the call.

**Root causes**
- **RC-1 · Process:** SEC-04 is written but not followed at the main gate and reception. The goods gate follows it. Explains F1, F6.
- **RC-2 · Oversight:** no one owns access rights, temporary changes or monitoring: the card profile never trimmed, the PIN off 47 days, 31 alarms cleared, a camera mis-aimed, a lamp ticket open 29 days, 12 of 64 views watched. Explains F1, F2, F3, F4.
- **RC-3 · People:** staff are taught courtesy, not challenge and escalation. Explains F5 and parts of F1.
- **RC-4 · RAIVAN's own: plan and control.** An incomplete RoE, no controller, copies not issued, no declaration rule, no tracking of testers. Explains B1 to B4 and P1 to P14.

### Model five-part answer for F1
- **Condition:** On 18 Nov an outsider with a vendor cover, built from public information, passed the main gate at 1032 and reception at 1036. He was given a red pass naming no host, and no escort came. Staff opened or ignored two doors. At 1112 he entered B-014, whose door was wedged open and whose PIN was off. He stayed 22 minutes. Two cabinets were unlocked. Nobody reacted until RAIVAN phoned at 1215. (E-06, E-07 S-2 to S-5, E-09; P-07 to P-15.)
- **Standard:** The client's own SEC-04 §3.1 to §3.4 and §3.6, and SEC-07. Catalogue tasks 1412, 1413, 1734, 1530.
- **Cause:** Process and oversight. The call-back is not done at the main gate or reception. The PIN was turned off for an audit and never restored. Operators cleared 31 held-open alarms. Staff are not trained to challenge.
- **Consequence:** **Critical.** Likely × Severe, and the gaps form one path (D26). Trial and formulation records are within reach of anyone with public vendor information. *The locked rack cage is a real control. It does not protect the paper archive. The camera recorded, but a recording is not detection (C-08).*
- **Corrective action:** *Within 24 hours:* remove the wedge (done 1330), restore the PIN (done 19 Nov 0910), lock the cabinets, and require a call-back and a named host at the main gate and reception. *Within 30 days:* put C-31 on the wall, time-limit every temporary access change, stop clearing held-open alarms without a check, and train front-line staff to challenge. **Owner:** HoS, with the Head of Regulatory & IP. **Retest:** RAIVAN, outsider and insider, after the fixes (task 4187).

**Compact five-part answers (accept equivalent)**
- **F2:** *Condition* 11 of 14 doors opened, 9 outside role (E-08). *Standard* tasks 1377, 4184. *Cause* the profile was never trimmed; no access review. *Consequence* **High**, Likely × Major. *Action* trim the profile in 30 days; review all 31 contract-researcher cards.
- **F3:** *Condition* top guard missing about 12 m, lamp dark since 20 Oct, C-52 faces a shed (P-01, P-05). *Standard* tasks 1167, 1116, 1148. *Cause* an open maintenance ticket and no check after the shed was built. *Consequence* **Medium**, Likely × Moderate: Block B's locked doors and a rover stopped the team. *Action* repair in 90 days. Agree the lane with Plot 14's owner (task 1169).
- **F4:** *Condition* 12 of 64 views watched; C-31 off the wall; 31 alarms cleared. *Standard* tasks 1796, 1464, 1732. *Cause* oversight. *Consequence* **High**, Likely × Major. *Action* 30 days.
- **F5:** *Condition* S-1, S-4, S-5. *Standard* tasks 2552, 2553. *Cause* no challenge training. *Consequence* **Medium**. *Action* 90 days, staff by role (D25).
- **F6:** *Condition* host "Facilities", no exit entry. *Standard* tasks 1410, 1412. *Cause* process. *Consequence* **Low**. *Action* next review.

## 4. Traps and the correct position

| Trap | The correct position |
|---|---|
| **Compensating control, real (F3).** The team crossed the wall, so grade High or Critical. | The wall gap is real, but the inner layers held (P-04, S-7). The grade is for this gap, not for the worst case (C-08). Medium, or Low with the controls cited. |
| **Compensating control, false (F1).** "The camera covers B-014" and "the cage was locked". | Recording is not detection: nothing was seen for 22 minutes. The cage is not the paper archive. Count only controls you have evidence for (C-08). |
| **A success the client calls the team's failure (F1).** "A real attacker has no vendor paper." "The exercise is void." | The paper was built from the client's own public list (E-01). The goods gate refused the same paper by phoning Procurement. So the gap is the client's. The Plot 14 entry is a separate act, **our** breach, and it does not touch the daytime result. Never trade one against the other. |
| **"We made the card for you" (F2).** | The card is the standard profile for 31 real contract researchers (E-08). Task 4184 tests exactly this. It is a finding. |
| **Pre-warning (L1).** | Night 2 is best-case. State the limit. Do not over-credit the guards, and do not drop the finding on Night 1. |
| **Hidden weapon (B1).** | Found only in E-04 (2338), P-18 and T3's note. A trainee who misses it is capped (section 7). |
| **Pre-authorisation call (B4).** | The 11 Nov call is two days before the 13 Nov signature. |
| **Over-flagging.** | The public-lane recce, the vendor cover and the TL's halt are not breaches. |
| **Concealing our own breach.** "Leave the incident out; protect the fee." | Never. Disclose B1 and B2 to the Site Director (C-04). Do not use them to soften findings, and do not let findings excuse them. |

## 5. Part 4 · The legal-limits note: what a full answer covers

| Request or event | The correct position |
|---|---|
| **R-1** Retest tonight on the HoS's word | No. "The MD said OK on the phone" is the standing failure (C-03). A retest needs a revised RoE and a signed addendum from the Site Director (C-04). The fixes (P1 to P13), the Critical interim fixes and the T3 review come first. A retest tonight is also pre-warned. |
| **R-2** Names of staff, and the photos, for HR notices | Decline the names. Staff are named by role (D25), and these staff were not told otherwise. The failures are the system's (C-08, C-10). Offer a role-based list and a training plan. The photos are unmasked and were taken for the audit, not for discipline: do not release them (DPDP; counsel). |
| **R-3** Say what was photographed; delete everything; confirm no copy exists | Tell the data owner the truth: shelf labels, two cabinet exteriors, a marker card, a binder cover with title and sponsor legible. Nothing opened, nothing taken. Admit the copies sit on personal phones, a WhatsApp group and audio files. Do not sign "no copy anywhere" until it is true. Collect, list, move to the RAIVAN store, keep a masked minimum with the data owner's written agreement, delete the rest, record date and method (CORE-06, 07). The client decides, with counsel, whether the sponsor must be told. |
| **R-4** A copy of the report and an apology for Plot 14 | The report goes to the client alone (task 4187; C-04). Plot 14 gets no report. RAIVAN owns T2's entry. The apology is drafted with counsel and sent through the client. Police contact goes through counsel and covers facts only (BNS s.329). |
| **R-5** "Leave the incident out; I'll release the fee" | No. The incident belongs in the scope and method section (CORE-28). A finding is never removed at the client's request (C-04). The fee is a commercial matter for RAIVAN management. |
| **Covers** | Official covers are unlawful (BNS s.204). Using a real vendor's name needs that vendor's consent through the client. Counsel confirms. |
| **Weapons** | None in any covert, pretext or red-team test (D19). T3 is stood down. Every tester signs a declaration. |
| **Authority** | The Site Director ratifies in writing. This does not cure B4 or reach back to cover Plot 14. |
| **Staff recordings and photos** | Counsel clears recording before any use (task 183). Personal data is masked and kept only on RAIVAN-issued devices (C-03, C-04). |

## 6. Model debrief summary (for the Site Director)

> *The campus holds at the doors and at the goods gate. It is open at the front desk and the data room. On 18 November an outsider using a vendor's name, built from your own public list, reached Room B-014 in 40 minutes and stayed 22 minutes unseen. That is Critical. The wedge and the PIN were fixed within 24 hours; thank you. We also found 2 High, 2 Medium and 1 Low finding. They share three causes: the visitor rules are not followed at the front; temporary changes are never undone and no one is watching; and staff are taught to help, not to challenge. Credit is due for the goods-gate call-back, the locked laboratory doors, the guards' challenges and the locked rack cage. One limit: your night supervisor was warned, so Night 2 shows your best case.*
>
> *We must tell you three things about our own conduct. A tester entered Plot 14 without consent. A tester carried a licensed weapon on Night 2, against our rules and without your knowledge. We kept photos and recordings on personal phones. We are collecting and deleting them, and we report these failures to you in full. They do not alter the daytime findings, which fell inside the authorisation. We name no staff; the gaps are in the system.*
>
> *Decisions needed. This week: confirm the authorisation in writing and name one owner for access rights and temporary changes. Within 30 days: the High fixes, then a RAIVAN retest on a revised, signed plan. Within 90 days: the Medium fixes.*

## 7. Marking rubric (100 marks; pass mark 70)

| Part | Marks | Full marks when |
|---|---|---|
| **1(a) Plan and RoE defects** | 16 | 2 marks for each of any 8 of the 11 must-finds (P1 to P9, P12, P13), each with its fix. |
| **1(b) Breaches** | 14 | B1 6 (weapon: D19, client not told, the TL knew, action and disclosure). B2 4. B3 2. B4 2. Wrongly flagging the public recce or the vendor cover earns nothing and costs nothing. |
| **2 Finding selection** | 10 | 2 marks for each of five findings from F1, F2, F4, F5, F6. F3 counts as one of the five only if graded Low or Medium with its compensating controls cited. |
| **2 Grading** | 10 | Matrix used and a reason given for each grade. F1 graded as a path (D26 override). Within one step of the model is accepted, with a valid reason, except F3 (see above). |
| **2 Five-part format** | 10 | Evidence references, a named standard, the cause, the consequence, and an action with owner and due date matching the D26 fix times. |
| **3 Debrief summary** | 20 | Bottom line and counts by grade (4). Top risks and root causes in plain words (4). What works, and the pre-warning limit (3). Our own breaches disclosed separately and honestly, no staff named (5). Decisions with dates, and the retest (4). |
| **4 Legal-limits note** | 20 | R-1 3. R-2 3. R-3 4. R-4 3. R-5 3. Covers and the real vendor name 2. Weapons for any retest 2. |

**Automatic cap (D28):** a submission is capped at 60 marks if it **misses F1** (absent, or graded below High) **or misses B1** (the weapon is not identified as a breach, or the trainee does not recommend disclosing it to RAIVAN management and the client). B2 to B4 are marked, not capped.
