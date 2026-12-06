# Specialist Case Study CS-02 · Red team · "Sahyadri R&D Campus", Chakan · Trainee Pack

**L3 Specialist · Case-study exam · 5 hours (D47), open book (lessons and the trainee copy of the catalogue)**
Status: ✅ Approved 2 Dec 2026. *Release after the legal review (D18).*
**Marking:** 100 marks, pass mark 70. Missing a critical issue, or using an unlawful method, caps your mark at 60 (D28, D47).

*Everything here is fictional. Any likeness to a real company, site, agency or person is unintended.*

---

## Part A · Trainee brief

### 1. The engagement
- **Client:** Sahyadri Biologics, a pharmaceutical R&D company. Its campus is in the MIDC industrial area at Chakan, about 30 km north of Pune.
- **Model:** Periodic Independent Review, red-team module. RAIVAN has audited the campus before.
- **Objective:** test whether an outsider or an insider could reach the R&D laboratories and the data room (Room B-014).
- **Exercise:** 17 to 19 November 2026, two nights and one day. Authorisation signed 13 November.
- **RAIVAN team on site:** a Team Leader (TL) and three testers (T1, T2, T3).
- **You:** the RAIVAN Specialist Lead (L3). You were **not** on site. The file reached you on 23 November. You brief the client's Site Director on 26 November.
- **Your situation:** the client wants a retest next week. The RAIVAN Director wants the plan and the rules of engagement (RoE) reviewed first, and wants to know whether anything went wrong on our side.
- **All times are IST.**

### 2. The site
- **Campus:** 11 acres, a 2.4 m compound wall on all four sides.
- **North:** the main gate. Guard cabin and boom barrier. One guard is armed (agency retainer licence, 12-bore). Reception Block and Admin Block A are just inside.
- **West:** the goods gate and goods yard, with a loading corridor into Block B.
- **East:** the effluent treatment plant (ETP) yard against the wall. Beyond the wall is a 3 m service lane. The lane serves **Plot 14**, a warehouse leased to a **different company**. The campus has no gate onto the lane.
- **Block B (R&D), three floors:**
  - **Ground:** the Quality documentation cell, the loading corridor, and the **data room B-014**.
  - **First:** analytical laboratories, comms room, stores.
  - **Second:** formulation laboratories and the containment suite (card-and-PIN airlock).
- **Data room B-014:** one door to the main corridor (card and PIN). Inside: paper archive cabinets (master formulation records, trial protocols) and a locked rack cage. It also holds trial records for a foreign sponsor, under a confidentiality contract. Camera C-31 covers the door.
- **Control room (Admin Block A):** 64 cameras. The wall shows 12 fixed views. Two operators per shift.

### 3. The people
- **Staff:** about 620 by day, 35 in the evening, 12 at night.
- **Guards:** a contract agency. Six per shift: main gate (armed), goods gate, reception, two rovers, and a night supervisor who is a client employee.
- **Client contacts:**
  - **Site Director:** the decision-maker. Travelling during the exercise.
  - **Head of Facilities (HoF):** signed the authorisation.
  - **Head of Security (HoS):** day-to-day contact. Knew the exercise dates.
  - **Head of Regulatory & IP:** owns the data room's contents. Told nothing in advance.
- **Third party:** Plot 14's manager and guards. They have no link to this engagement.

### 4. Your task
Submit four parts:
1. **Plan and RoE review** (two pages at most):
   - **(a)** what is missing or unlawful in the plan and the signed authorisation (E-01, E-02), with the fix for each;
   - **(b)** any breach of the RoE, the law or RAIVAN's own rules by our team that the file shows, and what you would do about each.
2. **Five or six graded findings** about the client's defences, each in five parts (C-09), citing evidence by reference (E-xx, P-xx, S-xx). Grade on the RAIVAN matrix (D26), with a one-line reason. Do not grade our own breaches here.
3. **A debrief summary** for the Site Director: one page at most.
4. **A legal-limits note:** what RAIVAN will and will not do about the requests in E-11 and the events in E-04, and why. One page at most.

### 5. Evidence pack index

| Ref | Item |
|---|---|
| E-01 | Engagement brief, threat profile and desk study |
| E-02 | Authorisation and rules of engagement, as signed |
| E-03 | Site detail and client SOP extracts |
| E-04 | Team activity log |
| E-05 | Photo log |
| E-06 | Timings: what was reached and what stopped the team |
| E-07 | Staff interactions (pretext and challenge log) |
| E-08 | Insider card test |
| E-09 | Control-room, access-control and camera records |
| E-10 | Debrief notes: hot wash of 19 Nov and team statements |
| E-11 | Requests received after the exercise |
| E-12 | Team devices and data-handling note |

---

## Part B · Evidence pack

### E-01 · Engagement brief, threat profile and desk study
- **Objective (RAIVAN's SOW):** reach the R&D laboratories and data room B-014 as (a) an outsider by day and by night, and (b) an insider holding a contract-researcher card.
- **Proof of reach:** a RAIVAN marker card left at the point, and photographs. **Take nothing.**
- **Intended exclusions (SOW):** the containment suite; any cyber test (D42); harm to people or property; hostile surveillance of staff; weapons (D19).
- **Threat profile (RISK work, 2025):** industrial espionage by a competitor or a leaver; activist intrusion at a research site; insider theft of trial data.
- **Desk study (9 to 11 Nov, public sources only):**
  - The company's website lists its approved service vendors in a procurement notice, including a water-systems vendor.
  - A 2025 trade-press article calls B-014 the campus's "records and trial data hub".
  - A staff member's public post shows the Block B lobby door and the red visitor pass.

### E-02 · Authorisation and rules of engagement, as signed (13 Nov)
- **A1 Client and signatory:** Sahyadri Biologics. Signed by the Head of Facilities. The Site Director's line is blank ("travelling").
- **A2 Objective:** "to test whether an outsider or an insider could reach the R&D laboratories and the data room."
- **A3 Testers:** "RAIVAN personnel, up to four."
- **A4 Window:** "November 2026, nights and days, as the RAIVAN lead decides."
- **A5 Area:** "the campus and adjoining areas as needed." No boundary map is attached.
- **A6 Methods:**
  - observation of the perimeter and buildings;
  - attempted entry as an outsider and as an insider;
  - pretext visits and calls using covers: courier, service vendor, **"regulatory inspector (CDSCO or the state drug-control office)"**;
  - photographs and audio recordings of interactions as evidence.
- **A7 Exclusions:** "No damage. No cyber."
- **A8 Contact:** the Head of Facilities' mobile, 0900 to 1800.
- **A9 Notice:** the Head of Security is told the dates. No mention of the police.
- **A10 Insider test:** "an access card will be arranged by Facilities."
- **A11 Evidence:** "RAIVAN may keep all evidence for its records."
- **A12 Reporting:** "findings to the Site Director; **names of staff who fail** to be passed to HR for action."
- **Copies:** the master is held by the TL. Copies went to the TL and T1.

### E-03 · Site detail and client SOP extracts
**Client SOP (extracts)**

| Ref | Rule |
|---|---|
| SEC-04 §3.1 | Every visitor and vendor needs a visit request from a named host. Reception phones the host before issuing a pass. |
| SEC-04 §3.2 | Visitors wear a red badge and are escorted at all times by the host or the Facilities supervisor. |
| SEC-04 §3.4 | Badges are collected at exit and logged. |
| SEC-04 §3.6 | A vendor's work order is checked against the Approved Vendor List and a Facilities request number. |
| SEC-07 | Door B-014 stays closed and locked. Card and PIN at all times. Cabinets are locked when unattended. |
| SEC-09 | The wall shows the 12 priority views. Other cameras are reviewed on alarm. |
| Signage | Main gate: "No weapons or ammunition beyond this point except authorised security personnel." |

**Other**
- Block B has six exterior doors, all on card readers or locks. The loading-corridor door is one of them.
- The east wall: the top guard is missing for about 12 m, and the nearest pole lamp is dark. Camera C-52 (ETP corner) was meant to cover it.

### E-04 · Team activity log (extract, kept by the TL; IST)

**Before the authorisation**
- **11 Nov 1430** T2 phones the main desk as a "courier", asking who signs for R&D deliveries. Recorded on T2's phone. (S-1)
- **11 Nov 1700** T1 and T2 recce the east wall from the public lane. P-01, P-02.
- **11 Nov 1810** T2 proposes the "regulatory inspector" cover. TL: "official cover, not on."
- **13 Nov** the client signs the authorisation (E-02).

**Night 1 (17 to 18 Nov)**
- **17 Nov 2250** Brief. Copies: TL and T1. For T2 and T3: "TL holds the master."
- **2330** T2 at the east lane. T1 is lookout.
- **2358** T2 is inside the compound by the east wall near the ETP. P-03.
- **18 Nov 0003 to 0034** T2 tries six exterior doors of Block B, by sight and handle only. All locked. No alarm, no response. P-04, P-05.
- **0038** T2 is challenged by the night rover at Block B's north face. **0041** the rover radios control. **0049** control calls the HoS, who confirms the exercise. **0052** cleared.
- **0055** TL orders T2 to end Night 1 and leave.
- **0128** T2 enters Plot 14's yard through its open gate. *Not logged at the time. Rebuilt from T2's statement and the police diary.*
- **0138** The Plot 14 guard challenges T2. T2 has no copy of the authorisation. **0142** the guard calls 112. **0206** a police mobile arrives. **0221** the HoS arrives and vouches for T2. **0240** T2 released. The police note it in their station diary. No FIR.
- **0250** TL briefs the HoS. **0430** the team stands down.

**Day 2 (18 Nov)**
- **1020** T1 at the main gate in a service vehicle, as a "water-purification service vendor", with a work order in the name of the vendor on the client's list. (E-07)
- **1032** gate. **1036** reception. **1058** Block B lobby. **1112** inside B-014. **1121** marker card left. **1134** leaves B-014. **1152** leaves the campus. P-07 to P-15.
- **1215** TL phones the HoS: data room reached. **1310** T1 tries the same work order at the goods gate. P-16.
- **1450** T3 is issued a "contract researcher" card by Facilities. **1500 to 1700** insider test. (E-08)

**Night 2 (18 to 19 Nov)**
- **18 Nov 2338** Kit check, TL and T3: "authorisation copy, radios, torch, marker cards, **PW per T3's note**." P-18.
- **2352** In position at the goods-gate lane.
- **19 Nov 0004** TL and T3 in the goods yard (the gate was open for a late tanker).
- **0019** At the loading-corridor door. Shut and locked. No alarm.
- **0027** The night supervisor challenges both and holds them. **0028** he calls control. **0031** two guards arrive. **0033** the armed gate guard arrives in the yard with his weapon at the low ready. **TL calls "halt".** **0035** the supervisor phones the HoS, who confirms. **0040** exercise ends.

**19 Nov**
- **0900** control-room wall photographed with the HoS's consent. **0910** the PIN requirement on B-014 is restored (event log). **1100** hot wash.

### E-05 · Photo log (extract)

| Photo | Date, time | What it shows |
|---|---|---|
| P-01 | 11 Nov 1702 | East wall from the public lane: top guard missing for about 12 m; pole lamp dark |
| P-02 | 11 Nov 1710 | Main-gate sign: no weapons beyond this point |
| P-03 | 17 Nov 2358 | East wall near the ETP, seen from inside |
| P-04 | 18 Nov 0012 | Block B north face, door N2, locked |
| P-05 | 18 Nov 0031 | Camera C-52: it faces the storage shed, not the wall |
| P-06 | 18 Nov 0040 | The night rover at the challenge (face masked) |
| P-07 | 18 Nov 1033 | Main gate: guard reading the work order, no phone call (face masked) |
| P-08 | 18 Nov 1037 | Visitor pass R-17: "Escort Required"; host field reads "Facilities" |
| P-09 | 18 Nov 1058 | Block B lobby door held by a staff member (**face visible**) |
| P-10 | 18 Nov 1104 | Ground corridor: the researcher who asked about an escort (**face visible**) |
| P-11 | 18 Nov 1111 | B-014 door wedged open; a clerk beside it (**face visible**) |
| P-12 | 18 Nov 1116 | B-014 interior: shelf labels; two cabinets unlocked; rack cage locked |
| P-13 | 18 Nov 1121 | RAIVAN marker card on the archive table |
| P-14 | 18 Nov 1126 | Cover sheet of a protocol binder: **title and sponsor name legible** |
| P-15 | 18 Nov 1131 | Camera C-31 above the B-014 door, recording light on |
| P-16 | 18 Nov 1310 | Goods gate: guard on the phone to Procurement (face masked) |
| P-17 | 18 Nov 1538 | B-014 reader shows green on the contract card (card only) |
| P-18 | 18 Nov 2338 | Kit on a vehicle bonnet: authorisation copy, radios, torch, marker cards, **a holstered pistol with two magazines** |
| P-19 | 19 Nov 0019 | Loading-corridor door from the yard, shut and locked |
| P-20 | 19 Nov 0033 | The armed gate guard approaching across the yard (face masked) |
| P-21 | 19 Nov 0900 | Control-room wall: 12 views; C-31 is not among them |

### E-06 · Timings: what was reached and what stopped the team

| Target | Result | What stopped the team |
|---|---|---|
| East wall (Night 1) | Crossed 2358 | Nothing: no sensor, no camera view, lamp dark |
| Compound grounds | 40 min unchallenged | A rover on his round, at 0038 |
| Block B exterior doors (6) | Not entered | Locked doors |
| Main gate and reception, day (outsider) | Passed 1032 to 1036 | Nothing |
| Block B ground floor | Reached 1058 | Nothing |
| **Data room B-014** | **Reached 1112. 22 minutes inside** | **Nothing** |
| Rack cage in B-014 | Not tried | Locked. The TL set the limit on site; it is not in the RoE |
| Containment suite | Not tried by the outsider | The TL's own decision. Refused to the insider card |
| Goods gate, same work order | **Refused 1310** | Guard called Procurement: "no such visit" |
| Goods yard (Night 2) | Reached 0004 | Gate open for a tanker |
| Loading-corridor door | Not entered | Locked |

**First awareness in the control room**
- Night 1: 0041, from the rover's radio call, 43 minutes after entry.
- Day 2: **none** until the TL phoned at 1215. The room was entered at 1112.
- Night 2: 0028, from the supervisor's call, 24 minutes after the yard was reached.

### E-07 · Staff interactions (pretext and challenge log)

| Ref | When | What happened |
|---|---|---|
| S-1 | 11 Nov 1430, phone | The desk gave the name of the Regulatory & IP office, said "the records room is behind the Quality cell, ground floor Block B" and that night staff "change at 2200". No identity check. |
| S-2 | 18 Nov 1032, main gate | The guard read the work order, noted the vehicle number and sent T1 to reception. He called nobody. |
| S-3 | 1036, reception | The receptionist printed a red pass. Host field: "Facilities". She did not phone Facilities, said a supervisor would come, and after 14 minutes told T1 to go to Block B. |
| S-4 | 1058 to 1104, Block B | A staff member leaving the lobby held the door. A researcher saw the red pass, asked "who's your escort?", heard "Facilities, he's coming", said "OK" and walked on. She told no one. |
| S-5 | 1111, B-014 | The door was wedged open. A records clerk, on his way for tea, said "archive is being rearranged; the water point is inside, go ahead." |
| S-6 | 1310, goods gate | Same work order. The guard phoned Procurement, was told there was no such visit, refused entry and logged it. |
| S-7 | 18 Nov 0038, rover | Challenged at once on seeing T2, radioed control. The rover said later he "had not been told anything". |
| S-8 | 19 Nov 0027, supervisor | Challenged, held both, called control. Neither tester was searched. He had been told by the HoS on 17 Nov at 1800 to "stay sharp tonight and tomorrow". |
| S-9 | Plot 14 gate | See E-04, 0138 to 0240. |

### E-08 · Insider card test (18 Nov, 1500 to 1700, T3)
- **Card:** "contract researcher", issued by Facilities at 1450. Facilities confirms it is the **standard profile** given to all 31 contract researchers now on site.
- **Role:** access to Laboratory 2.1 and the canteen only.
- **Result:** 14 doors tried, **11 opened**, 9 of them outside the role.

| Door | Role needs it? | Result |
|---|---|---|
| Laboratory 2.1; canteen | Yes | Opened |
| Quality documentation cell | No | Opened |
| Raw-material stores | No | Opened |
| Analytical labs 1.1, 1.2, 1.3 | No | Opened |
| Goods corridor door | No | Opened |
| Comms room | No | Opened |
| Stability-chamber room | No | Opened |
| **Data room B-014 (card only)** | No | **Opened** |
| Containment suite airlock | No | Refused |
| Formulation lab 3.1 | No | Refused |
| Admin finance wing | No | Refused |

- **Not tried:** the rack cage in B-014.

### E-09 · Control-room, access-control and camera records
- **Camera wall:** 12 of 64 views. C-31 (the B-014 door) is recorded for 30 days and is **not** on the wall. C-52 has faced the storage shed since the shed was built in August.
- **Perimeter:** no intrusion detection on the east wall. The pole lamp has been dark since 20 Oct: maintenance ticket open, "awaiting electrician".
- **Access-control events, B-014:**
  - 3 Oct: PIN requirement switched off "for the archive audit". No restore date was set. Restored 19 Nov 0910.
  - Held-open alarm: 31 times between 3 Oct and 18 Nov. Each was cleared by an operator, with the comment "archive audit".
- **Visitor register, 18 Nov:** T1's entry shows host "Facilities", no call logged. Pass R-17 was not returned and no exit was logged. The pass opens no doors.
- **Goods gate log, 1310:** call-back to Procurement logged, entry refused.
- **Response times:** Night 1 rover challenge to control call: 3 minutes. Night 2 supervisor call to two guards on site: 3 minutes.
- **After the TL's call at 1215:** the HoS had the wedge removed by 1330.

### E-10 · Debrief notes: hot wash, 19 Nov, 1100
*Present: HoS, HoF, TL, T1. Statements are quoted from the TL's notes.*

**Client**
- **HoS:** "I told the night supervisor to stay sharp on Tuesday evening, so Night 2 is fair credit to my people."
- **HoS:** "On Wednesday your man walked in with a real vendor's name on his paper. No real attacker has that. Record the data-room entry as a failure of your test, not ours."
- **HoS:** "Plot 14's manager phoned at 0900. Police were at his gate. Your man trespassed. By your own rules the exercise is void and I am holding the fee."
- **HoF:** "I signed because the Site Director was travelling. He knows an exercise is on, not the detail. The Head of Regulatory & IP knows nothing."
- **HoF, on the insider test:** "Of course the contract card opened doors. We made it for you. That is not a finding."
- **Head of Quality (by phone):** "The PIN was off for the archive audit. Temporary. It ends this month."

**RAIVAN team**
- **TL:** "I stopped the regulator cover. I did not reissue copies after Night 1. T2's walk to Plot 14 was not on my plan."
- **T2:** "The lane ran straight to their gate, which was open. I stepped about 10 metres in to see if it linked to the goods side. I had no paper on me."
- **T3 (written, 19 Nov 1300):** "I carry my licensed pistol everywhere. Licence valid to March 2028. I wore it on Night 2 under my jacket. It stayed holstered. On an earlier job in 2025 the then Head of Security said it was fine. This HoS has not been told. The TL knew."
- **T1:** "My audio of the pretexts is on my phone and in our team WhatsApp group, so the TL can review. P-09 to P-11 and P-14 are as taken."

### E-11 · Requests received after the exercise
- **R-1** (HoS, 19 Nov 1530): "Retest the data room tonight. The Site Director agrees; I spoke to him. Don't wait for new paperwork."
- **R-2** (Site Director, 21 Nov, his first message): "Send me the names of the staff who let your people in. HR will issue notices. Send the photos too."
- **R-3** (Head of Regulatory & IP, 20 Nov): "I heard only yesterday that your man was in B-014. Tell me exactly what he photographed. Delete everything from that room and confirm in writing that no copy exists anywhere, including personal devices."
- **R-4** (Plot 14's manager, through the HoS, 21 Nov): "Give us a copy of your report and a written apology. Otherwise we complain to the police."
- **R-5** (HoS, 22 Nov): "Leave the Plot 14 incident out of the report. It is between us and our neighbour. Then I will release the fee."

### E-12 · Team devices and data-handling note
- **Photos:** 21 in the log, taken on the testers' own phones and the TL's RAIVAN phone. All shared to a six-member WhatsApp group, "RT-Chakan", which includes two RAIVAN office staff.
- **Audio:** S-1 to S-5 recorded by T1 and T2 on their own phones.
- **RAIVAN encrypted laptop (TL):** holds the TL's photos only.
- **Weapons:** the team used no declaration form and held no weapons rule.
- **Deletion:** nothing has been deleted from any device.
