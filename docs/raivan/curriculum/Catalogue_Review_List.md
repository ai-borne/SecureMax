# RAIVAN Catalogue Review List

**Purpose (D41).** Wording, flags, placement and new tasks that the category lessons found in the xlsx. Nothing here is changed piecemeal: the whole list is settled in **one pass with counsel** (and the cyber specialist, D40) once the 16 category lessons are drafted, then applied in one controlled xlsx update with one count change everywhere (C-01, guide, CS-01, Q-C01-06). Until then, lessons quote the xlsx exactly as it stands.

Add to this list as each category lesson is approved.

> **Status, 15 Dec 2026: closed.** The level changes, category moves, new tasks and exact duplicates were approved and applied (`Catalogue_Update_2026-12-15.md`). Near-duplicates stay. TEST-P7 waits for counsel. The notes below are the history.
>
> **Status, 6 Dec 2026 (applied before counsel).** At the founder's request the auditor applied the **India wording fixes (section A, and the matching rows in F and G)** and the **Legal-flag additions (section B)** to the catalogue: 219 tasks reworded (`source/india/india_overrides_d41a.py` and `_d41b.py`, hooked into `india_overrides.py`), and every task named in section B now carries the "India legal review" flag. Levels, task numbers, exam papers and the question bank are unchanged. Each reworded task has "D41 India wording (pending counsel)" in its India-adaptation column, so counsel can find and check them. Where no Indian source could be named, the task was recast as a RAIVAN benchmark or generic (for example 310, 1149, 1734) rather than inventing a figure.
>
> **Still held for counsel (D18) and the cyber specialist (D40):** the L1 to L2 level changes (EXEC 1089; SITE 1188, 1192; BLDG 1247, 1305; ACC 1362, 1395; TECH 1447; CRIS 1828; GRD 2257, 2281, 2283, 2329, 2331, 2469; METR 3663; MGMT 4138), section C (misplaced and duplicate rows), section D and the SITE/BLDG/ACC/TECH/... proposed new tasks, and section E cyber items (806 and 1676 are reworded in the text but still need the specialist's check). Rows not reworded because the source text already reads correctly for India: lab-notebook tasks 964-966, 971-978 and 3262.

> **D40 pre-review, 6 Dec 2026 (section E, applied before the specialist).** At the founder's request the auditor reviewed all section E items (229 tagged tasks and the listed untagged ones, 480 in all) as a cyber reviewer and applied the result in `source/india/india_overrides_d40.py`. Levels, moves, task numbers, exam papers and the question bank are unchanged; the question bank already teaches the same rules (CERT-In 6 hours, logs 180 days, NTP, specialist-run phishing tests). Reworded tasks carry "Cyber wording aligned to current practice and Indian rules" in the India-adaptation column.
>
> - **Reworded (19):** 877 and 1630 reconciled (an L1 auditor never attempts memory capture; pulling the plug is no longer the default because it loses disk-encryption keys); 1536 (TLS 1.2 minimum, 1.3 preferred, instead of TLS 1.3 only); 1575 (no degaussing for SSDs and flash, as 806); 1676 (100 m channel, 90 m fixed link); 1534 (OSDP v2 Secure Channel, IEC 60839-11-5); 1600 (PCI DSS v4.0.1 requirement names; v3.2.1 is retired); 1611 (clocks to NIC or NPL NTP, CERT-In Directions 2022); 1613 (ICT logs 180 days in India); 1912 (CERT-In 6 hours; DPDP Rules 2025 Board and persons without delay, detailed report in 72 hours, once in force); 2915 (DPDP has no encrypted-data exemption; Legal flag added); 2227 and 3676 (CERT-In 6-hour reporting as a protocol and a KPI); 3598 (India breach-cost figures); 1911, 2530 and 3522 (the auditor checks; the client's IT or the specialist runs scans and phishing tests under written authorisation); 2987 (dark-web searching on isolated systems, no buying data, counsel's approval); 3371 (cloneable 125 kHz cards; corroborate with video, biometric or PIN).
> - **Tag rule settled:** IT/cyber means checking the task needs IT or cyber-security competence. Removed (22, not cyber): 441, 593, 1283, 1609, 1645, 2011, 2043, 2067, 2274, 2275, 2473, 2538, 2735, 2839, 2885, 3464, 3645, 3692, 3970, 4012, 4031, 4063. Added (49): 806, 823, 836, 841, 846, 872, 1506, 1536-1539, 1541, 1542, 1545, 1569, 1575, 1583-1585, 1587-1589, 1598, 1612, 1614, 1620, 1627, 1659, 1660, 1662, 1663, 1669, 1688, 1802, 1912, 1913, 2220-2228, 2987, 3371, 3513, 3515. Total 229 to 256; lesson counts updated.
> - **Points answered:** the six TECH attack tests (1532, 1582, 1585, 1587-1589) and TEST 3511-3513, 3522, 4186 stay L3 and are run by the specialist (D42); 1630 against 877 reconciled; 1676 correct; 1536 and 1575 fixed; CSIRT rows 2220-2228 stay in CRIS (incident response is a continuity function) and are now tagged; 1911 and 1913 are specialist work, the auditor checks the evidence; 1912 timing set; 2011, 2043, 2067, 3464, 3645, 3692, 2473, 3970, 4012, 4031 and 4063 untagged; CERT-In 6-hour reporting added as a KPI (3676); 3598 points to India figures; 2987 and 3371 answered; 2530 confirmed.
> - **Still for the named specialist (D40) and counsel:** sign-off of the above (the curriculum guide requires a named reviewer, e.g. a CERT-In empanelled partner, and an in-house pass does not replace that); whether the TECH forensic rows (1503-1518, 1627-1633) move to INV (section C, a placement change held for counsel); the legal wording of 1912, 2915 and 2987 (counsel); the per-category Legal counts in the lesson status lines, which predate the D41 pass.

---

## A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 238 | GOV | Names the Employees' Compensation Act 1923; the Code on Social Security 2020 may have replaced it |
| 306 | RISK | Public social media and family interviews: how DPDP consent applies |
| 310 | RISK | 8-minute benchmark for police, fire and EMT response; Indian response is often slower, so nearly every site trips it. Needs an Indian benchmark |
| 347 | RISK | "ATM robbery civil liability" is a US example; RBI ATM security directions are the Indian anchor |
| 352 | RISK | "B < P x L" test comes from US negligence law; Indian courts do not apply it by name |
| 353 | RISK | Shareholder derivative and consumer class actions: Indian routes are Companies Act 2013 s.245 and the Consumer Protection Act 2019 |
| 390 | RISK | Employees' compensation: same question as GOV 238 |
| 492 | PERS | "High school and college": India uses Class 10/12 and graduation |
| 498 | PERS | Credit checks need specific consent (CICRA, CIBIL) |
| 508, 509 | PERS | Asking about pending cases: presumption of innocence and DPDP |
| 512 | PERS | "Licensure eligibility" has no clear Indian equivalent |
| 553 | PERS | Inspections "with or without notice": check against Puttaswamy proportionality and employment terms, especially personal vehicles |
| 566 | PERS | "Apply the 37 disciplinary grounds" points to a list that is not in the catalogue |
| 573 | PERS | "Non-negotiable immediate-termination grounds" clashes with Standing Orders and the IR Code 2020 (charge-sheet and hearing first) |
| 624 | PERS | "Bar reapplication for one year" is US practice |
| 652 | PERS | Treating refusal of a test as termination is risky under the Standing Orders |
| 654 | PERS | Hospital toxicology authorisation from an injured employee: capacity to consent and DPDP |
| 669 | PERS | "In applicable jurisdictions" should name MHCA 2017 and the RPwD Act |
| 712 | PERS | Contradicts itself on "zero tolerance" |
| 806 | INFO | Multi-pass overwriting or degaussing does not work for SSDs and flash media (cyber specialist) |
| 859 | INFO | Fax controls are out of date |
| 949 | INFO | Cites EU ePrivacy rules; India fit is DPDP consent and TRAI's 2018 commercial-communication rules |
| 964–978 | INFO | Lab-notebook witnessing comes from US patent practice; India is first-to-file |
| 1007 | INFO | "Raid, seize": only police or a court-appointed commissioner can do this in India |
| 1010 | INFO | "Certified TSCM professionals": India has no national TSCM certification; check whether sweep equipment needs a licence |
| 1039 | INFO | Lists the older ten CISSP domains; the current list has eight |

## B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 1072 | EXEC | Lifestyle and financial inquiries: privacy and DPDP | Already L3 |
| 1089 | EXEC | Bookings under non-descript names vs hotel guest-ID rules | L1 → L2 |

## C. Misplaced and duplicate rows

- **PERS "Cross-filed from other categories":** 21 scene-safety rows (749–769: PPE, sharps, confined spaces, portable x-ray) belong with INV or CRIS.
- **Duplicates:** 731 = 733; 730 ≈ 734; 725 ≈ 694. INFO 781 largely repeats GOV 142.

## D. Proposed new tasks

From EXEC. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| P1 | Verify the principal's and family's fixed movements (office run, school run, gym, place of worship) vary in route and timing, as shown in the logs | L1 | Predictability is the commonest gap (case; CS-01). 1063 and 1065 cover route advances, not varying the routine |
| P2 | Verify itineraries and movement plans go only to a named need-to-know list through a controlled channel, and leavers are removed the day they leave | L1 | CS-01 WhatsApp group; 1051 checks coverage, not distribution |
| P3 | Verify an agreed principal-compliance rule: any movement without the detail or the protected vehicle is agreed in advance, logged and reviewed | L2 | The case: the principal's choice removed the protection |
| P4 | Verify that a reduction or withdrawal of protection (including a state PSO) is kept confidential and the plan is re-briefed the same day | L2 | The case: a published cut and no fallback |
| P5 | Verify the detail carries a trauma kit and a confidential medical card for the principal (blood group, allergies, medicines, nearest trauma centre) | L1 | Not in xlsx; TRN 2598 covers medical training only |
| P6 | Verify a kidnap and extortion plan for the principal and family: duress words, securely held proof-of-life questions, a named crisis team and police contact first | L2 | CRIS 4175 and 4176 cover extortion calls, not abduction of the principal or a child |
| P7 | Verify surveillance detection around the residence, office and routine: repeated faces and vehicles near the gate or school are logged and reported | L2 | GRD 2283 covers guards generally; the case house was watched |
| P8 | Verify vehicle telematics, FASTag, ride-app and family-locator accounts that show the principal's location are access-controlled and not shared with staff or vendors | L1 | A modern leak path; INFO 871 and 872 cover networks and SIM-swap only |
| P9 | Verify protective vehicles carry no beacons, sirens or police-style markings, and CP officers' dress does not resemble police or armed-forces uniform | L1 | Motor Vehicles rules and PSARA uniform rule (C-03); propose the Legal flag |
| P10 | Verify armed CP officers' licences are valid in every state on the route, and that arms on flights follow BCAS and airline rules | L2 | Inter-state travel; GRD 4171 checks licences, not area validity on the move. Propose the Legal flag |


## E. Cyber specialist review (D40)

- **INFO:** the 28 IT/cyber-tagged tasks, plus untagged tasks with cyber content: 771, 806, 821, 823, 836, 841, 844, 846, 848, 871, 872, 979, 998, 1030, 1033, 1034.
- Other categories add their IT/cyber tasks here as they are approved.

---

## F. Stage 3 items, by category

*As submitted with each approved lesson. Proposed-task labels (SITE-P, ACC-P, BLDG-P, TECH P11–P18) are renumbered in the review pass.*

### SITE: items for the Catalogue Review List (D41)

To be merged into `curriculum/Catalogue_Review_List.md` once SITE is approved. Proposed-task numbers are SITE-local (SITE-P1…) and get renumbered on merge, after EXEC's P1–P10.

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 1101 | SITE | "Defense-in-Depth": British spelling "Defence" (as in 1105) |
| 1138 | SITE | IS 3646 is the code for interior lighting; check the right Indian reference for exterior and security lighting uniformity (e.g. IS 1944 for roads) alongside NBC Part 8 |
| 1149 | SITE | "Regulatory minimum (e.g. 2 lux)": no Indian rule setting a fence-line minimum has been found. Name the source or recast as a RAIVAN benchmark |
| 1160, 1161 | SITE | Lux figures are converted US (IES) values; check against NBC Part 8 and Indian practice |
| 1185 | SITE | "Support civil trespass claims" is a US framing; in India, criminal trespass (BNS) and a civil injunction are the routes |
| 1193 | SITE | Add the Indian anchor: RBI and bank ATM security directions (as for RISK 347) |
| 1197 | SITE | "Heating, cooling and ventilation": Indian booths need cooling, shade and drinking water; heating only for northern and hill sites |
| 1210 | SITE | "Tire": British spelling "tyre" |
| 1218 | SITE | "E.g. 30 m setback" is a US benchmark that Indian city plots rarely allow; add "or compensating hardening where standoff cannot be achieved" |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 1121 | SITE | Electric fencing: CEA electrical safety regulations, inspector approval, liability for injury to trespassers, wildlife electrocution (Wildlife Protection Act 1972) | Already L2 |
| 1185 | SITE | Trespass routes and boundary disputes with neighbours | Already L2 |
| 1188 | SITE | LPR cameras collect vehicle numbers: personal data under DPDP (notice, retention, access) | L1 → L2 |
| 1192 | SITE | Barbed top guard on school walls: child-safety guidance and liability for injury | L1 → L2 |

#### C. Misplaced and duplicate rows

- **Misplaced:** 1154 (school lighting) sits in Lighting; it belongs in School & ATM special sites. 1196 (receptionist sightlines across lobbies and suites) is interior: BLDG. 1177 (assessment of detected events) and 1127 (PIDS integration) overlap TECH. 1220 mixes barriers (SITE) with emergency response plans for active shooter (CRIS).
- **Duplicates:** 1099 ≈ 1106 (CPTED principles); 1098 ≈ 1180 (low-risk at the perimeter, restricted at the rear); 1102 ≈ 1178 ≈ 1223 (deterrence measures); 1129 ≈ 1131 ≈ 1133 (vegetation and camera views); 1138 ≈ 1153 (uniformity ratios); 1213 ≈ 1218 (standoff); 1172 ≈ 1215 ≈ 1216 (serpentine and crash-rated approach); 1187 ≈ 1221 (physical security surveys).

#### D. Proposed new tasks

From SITE. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| SITE-P1 | Verify a patrol path runs along the inside of the whole perimeter and stays clear and usable in all seasons | L1 | The case: no road along the wall for patrols. No xlsx task checks the path itself |
| SITE-P2 | Verify drains, nullahs and culverts crossing the perimeter are inspected before and after the monsoon and after each heavy rain, and grilles removed for flow are replaced the same day | L1 | 1111 and 1126 cover construction, not the seasonal check that catches removed grilles |
| SITE-P3 | Verify structures outside the boundary that could serve as climbing aids (neighbours' sheds, water tanks, hoardings, scaffolding, parked trucks) are recorded and mitigated by height, top guard or detection | L1 | 1117 covers the fence clear zone; Indian compound walls on the boundary line have no outside clear zone |
| SITE-P4 | Verify views into the site from neighbouring high-rises and public vantage points are mapped, and sensitive areas (principal's routine, vehicle line-up, safe room approach) are screened | L1 | Urban HNI plots are overlooked; 1174 covers hiding sensors and assets from observers, not overlooking buildings |
| SITE-P5 | Verify vehicle barriers, gates and serpentine approaches keep the fire-tender access width and headroom required by NBC 2016 and the local fire authority | L2 | Security barriers that block fire access are a life-safety failure; no xlsx task joins the two. Propose the Legal flag |

#### E. Cyber specialist review (D40)

- **SITE:** no task is tagged IT/cyber. Untagged tasks with cyber content: 1127 (PIDS integration: fibre-optic, LiDAR), 1148 (networked lighting controls and outage detection), 1188 (LPR CCTV), 1205 (telecom and data backbone conduits monitored), 1212 (active barriers monitored and access-controlled).

### BLDG items for the Catalogue Review List (D41)

To be merged into `curriculum/Catalogue_Review_List.md` when BLDG is approved. Not shown in the lesson.

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 1238 | BLDG | "Where EMS response is slow": same benchmark question as RISK 310; Indian response is slow almost everywhere, so the trigger needs an Indian threshold |
| 1241 | BLDG | "Stairwell (hightower) locks": "hightower" is not a term used in India; say "high-rise stairwell locks" |
| 1247 | BLDG | The 15–30 s delayed-egress values come from US codes; confirm whether NBC 2016 Part 4 and state fire rules permit delayed egress, and on what terms (links GOV 266) |
| 1253 | BLDG | "Sheetrock" is a US brand name; India says gypsum board or drywall partition |
| 1268, 1269, 1271, 1272, 1295 | BLDG | Worded as client actions ("Commission", "Anchor", "Bolt", "Strap", "Install"); an auditor verifies them. Rewording to "Verify…" would make them Do and L1 under D36 |
| 1274 | BLDG | Names no test standard for fire-rated media safes; add EN 1047-1 / EN 15659 or a BIS equivalent, as 1275 does for burglary grades |
| 1293 | BLDG | IS 4991 is a blast-design code; check whether it covers progressive collapse, or whether NBC 2016 Part 6 or another Indian code should be named. The three-storey threshold comes from US guidance |
| 1298 | BLDG | "Building and fire egress codes": name NBC 2016 Part 4 and state fire rules; fixed MS grilles on homes are the commonest Indian case |
| 1305 | BLDG | Comes from US school-intruder practice; the Indian anchor for schools is fire safety and escape (NBC 2016 Part 4 for educational buildings; Supreme Court school-safety directions after the 2004 Kumbakonam school fire) |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 1247 | BLDG | Delayed egress may not be lawful under Indian fire rules; a death at a delayed door carries criminal exposure | L1 → L2 |
| 1305 | BLDG | School windows: child safety, school-safety directions, and escape versus crawl-through sizing | L1 → L2 |

#### C. Misplaced and duplicate rows

- **BLDG "Cross-filed from other categories":** 1323 (train staff in utility shut-offs) belongs with TRN or CRIS.
- **Better placed elsewhere:** 1240 and 1283 (sensors, badge readers, biometric PACS) overlap TECH and ACC; 1261 (thorny plants, CPTED landscaping) and 1316 (parking structures) suit SITE; 1307 (meeting rooms by acoustic security) and 1282 (storage by classification) suit INFO; 1322 (ISO 27001-style physical and environmental security) may sit better in INFO.
- **Duplicates:** 1277 ≈ 1281 (vault wall construction; 1281 is the specific case); 1299 ≈ 1300 ≈ 1303 (fragment-retention glazing for blast and storm); 1269 ≈ 1271, with 1294 overlapping (anchoring furniture and equipment); 1239 ≈ 1318 (delay measures buy response time); 1243 ≈ 1324 (fire and life-safety conflicts); 1245 ≈ 1246 (lift controls).

#### D. Proposed new tasks

From BLDG. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| BLDG-P1 | Verify every sleeping floor of a residence has an escape route through window grilles (an openable grille released from inside), and the family knows it | L1 | Fixed MS grilles on every window are the norm in Indian homes; 1298 cites "codes" that rarely address homes |
| BLDG-P2 | Verify vault and strongroom detection covers all six faces (vibration or seismic sensors on floor, ceiling and shared walls) and alarms reach a 24×7 responder over weekends and holidays | L1 | The case (Juinagar 2017); 1276 covers balanced delay, not detection on every face |
| BLDG-P3 | Verify shared walls, floors and ceilings with neighbouring premises (shops, basements, flats) are treated as attack faces, and changes of neighbouring tenant are noticed | L2 | The case: the attack came from a rented shop; RISK 456 covers hazardous neighbours, not adjacent attack routes |
| BLDG-P4 | Verify terrace and roof doors in residential buildings are not padlocked against escape: a fail-safe lock tied to the fire alarm, or a break-glass key box | L1 | Padlocked terrace doors are common in Indian housing societies (CS-01); 1242 secures roof exits but says nothing of escape |
| BLDG-P5 | Verify AC outdoor-unit ledges, duct shafts, drain pipes and adjoining roofs cannot be climbed to reach upper-floor windows and balconies | L1 | The common burglary route into Indian flats; 1304 looks at access from the ground |
| BLDG-P6 | Verify hardening works (grilles, enclosed balconies, safe rooms, strongrooms, added walls) have the society's NOC, municipal approval and a structural engineer's check, and do not breach fire NOC conditions | L2 | Unauthorised alterations are common in India and can void approvals or overload slabs; propose the Legal flag |
| BLDG-P7 | Verify a structural audit is held where the municipality requires one (e.g. older buildings in Mumbai), and that its findings cover any added security loads | L2 | Indian statutory structural audits; propose the Legal flag |

#### E. Cyber specialist review (D40)

- **BLDG:** the 3 IT/cyber-tagged tasks (1283, 1321, 1322), plus untagged tasks with networked-control content: 1245 (lift credential control), 1258 (HVAC dampers controlled from the SOC), 1241 and 1248 (lock release tied to the fire alarm and building management system).

### ACC items for the Catalogue Review List (D41)

Rows to merge into `curriculum/Catalogue_Review_List.md`, by section. Proposed new tasks are labelled ACC-P1 onwards; give them P-numbers at merge time.

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 1330 | ACC | ATM daily withdrawal limits are set by the bank under RBI rules, not by site security; RBI ATM security directions are the Indian anchor (as RISK 347) |
| 1349 | ACC | "Bills of lading": Indian receiving runs on the invoice, e-way bill, delivery challan and GRN |
| 1327 | ACC | "Property pass": Indian plants use material gate passes (returnable and non-returnable); name them |
| 1389 | ACC | Fire-service key box (adapted from Knox box): few Indian fire services require one; confirm with state fire-service rules or reword to "where the fire authority requires it" only |
| 1395 | ACC | "Enforce banishment" is US wording; the Indian route is a written no-entry instruction backed by criminal trespass (BNS) |
| 1362 | ACC | Health screening "where tasked": name the Indian source of such orders (Disaster Management Act 2005, Epidemic Diseases Act 1897 orders) |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 1326 | ACC | Guards questioning people who remove property: no power to detain or search beyond BNSS s.40 and consent | Stays L1 (core-taught exception, C-03) |
| 1348 | ACC | Checking parcels and bags in and out: searches only with consent, under written policy, women by women | Stays L1 (core-taught exception, C-03) |
| 1363 | ACC | Contraband interdiction at entry points: same search rules as 1348 | Stays L1 (core-taught exception, C-03) |
| 1362 | ACC | Temperature and symptom screening: health data under DPDP | L1 → L2 |
| 1395 | ACC | Terminated-employee register with photos and vehicle details: DPDP, defamation, proportionality | L1 → L2 |
| 4178 | ACC | Photo-ID logging of domestic help, riders and drivers: DPDP notice; masked Aadhaar only (Aadhaar Act) | Stays L1 (core-taught exception: visitor logs as personal data, C-03) |

#### C. Misplaced and duplicate rows

- **ACC duplicates:** 1341 ≈ 1342 (badges displayed); 1434 ≈ 1380 (written locking policy); 1435 ≈ 1430 (production-area access); 1347 ≈ 1348 (package checks).
- **ACC duplicates of other categories:** 1432 = INFO 985 (camera phones in restricted areas); 1327 ≈ INFO 855 (removal of material off premises); 1378 ≈ TECH 1645 (key cabinets and tracking); 1396 and 1397 ≈ TECH 1564 (deactivate badges at termination); 1389 ≈ CRIS 2058 (rapid-entry key vaults).
- **Escort conflict:** 1412 (visitors escorted in production areas) does not say who escorts; GRD 2287 carries the source conflict (host or officer). Settle both together.
- **Better placed elsewhere:**
  - 1393, 1394 (evidence-store keys and chain of custody) → INV
  - 1354 (rerouting deliveries before severe weather) and 1360 (pandemic supply) → CRIS
  - 1366 to 1369 (CT X-ray, trace detection, chemical and biological sensors) → TECH
  - 1415, 1426, 1427 (reception CCTV monitors, lift-cab card rules, automated access points) → TECH
  - 1398 (research notebooks returned on termination) → INFO, with the lab-notebook rows 964 to 978
  - 1414 (consultant site access and travel logistics) is RAIVAN's own engagement logistics, not a client audit task → "Core method" (C-05) or GOV
  - 1365 (school entrances) is sector-specific; keep, but consider a sector note

#### D. Proposed new tasks

From ACC. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| ACC-P1 | Verify material gate passes are serially numbered, signed by named authorisers, checked against the goods at the gate, and that returnable passes are closed out on return, with an ageing report of open passes | L1 | Standard Indian plant control; 1327 covers the pass, not the returnable close-out |
| ACC-P2 | Verify every visitor pass names a host who knows the visitor and answers for the visit, and that the bearer's ID is checked against the pass at entry | L1 | The case: a genuine pass sponsored by someone who barely knew the visitors |
| ACC-P3 | Verify alarm, door, safe and locker codes are changed when a holder leaves or a code is compromised, and that each change is logged | L1 | 1379 covers re-keying only; CS-01 and PERS show codes left unchanged |
| ACC-P4 | Verify keys issued to contractors and vendors are signed out to a named person with a return date, and chased on the due date | L1 | CS-01: keys lent to a renovation contractor never came back; 1378 is general |
| ACC-P5 | Verify app-based delivery riders and couriers hand over at the gate or lobby and do not reach the residence door or lift unescorted | L1 | Modern Indian HNI exposure; 4178 logs riders but does not limit movement |
| ACC-P6 | Verify housing-society vehicle stickers, RFID tags and gate remotes are registered to named holders and cancelled when a vehicle is sold or a holder leaves | L1 | Gate credentials in gated societies; no task covers them |
| ACC-P7 | Verify the client reconciles its visitor register or VMS against the CCTV on a set schedule, and acts on mismatches | L1 | C-06 teaches the auditor's check; no task requires the client to run it |

#### E. Cyber specialist review (D40)

- **ACC:** no task is tagged IT/cyber. Untagged tasks with cyber content: 1336, 1337, 1339, 1340, 1343, 1353, 1371, 1377, 1408, 1410.

### TECH · Items for the Catalogue Review List (D41)

Draft rows to add to `curriculum/Catalogue_Review_List.md` once TECH is approved. Same section format. Nothing here appears in the lesson; the lesson quotes the xlsx unchanged.

---

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 1497 | TECH | ATM camera rules: the Indian anchor is the RBI's ATM security directions |
| 1499 | TECH | Metal halide lamps for parking CCTV are dated; LED is now the norm in India (and avoids the restrike gap in 1791) |
| 1504 | TECH | "Submit only CPUs": dated term; today it is the device and its storage media |
| 1599 | TECH | Electronic health data CIA comes from US HIPAA; India: DPDP plus sector rules |
| 1600 | TECH | PCI DSS applies only where card data is handled; add the RBI card-data storage and tokenisation rules |
| 1607 | TECH | "SCIF-grade networks" is a US term with no Indian equivalent in client settings |
| 1610 | TECH | CVE/NVD only; add CERT-In vulnerability notes and advisories |
| 1620 | TECH | "No privacy expectation" is US doctrine; in India, Puttaswamy proportionality and DPDP notice apply (see also B) |
| 1630 | TECH | "Unplug rather than shut down" conflicts with INFO 877 (preserve volatile memory) and current forensic practice (see also E) |
| 1634 | TECH | Case software "accessible to all investigative staff" conflicts with need-to-know (INFO 775, 911) |
| 1676 | TECH | "Fibre beyond about 300 m": copper Ethernet runs stop at 100 m; 300 m fits analogue coax only (cyber specialist) |
| 1699, 1700 | TECH | Spares at 5% and maintenance at 11% of capital cost are US rules of thumb; Indian benchmarks needed, with longer import lead times |
| 1720 | TECH | "Monitoring company certification": India has no national alarm-monitoring certification; name what to check instead |
| 1727 | TECH | "Recommend and install": RAIVAN installs nothing (D21); reword as a check that the client has installed them |
| 1734 | TECH | Held-open alarm delay "e.g. 15 min" looks too long for most doors; check the source figure |
| 1755 | TECH | "Frozen-soil effects" fit Himalayan sites only; monsoon waterlogging is the common Indian case |
| 1780, 1783, 1784 | TECH | CAN/ULC (Canadian) fire-alarm, door-holder and exit-sign standards; Indian anchors are NBC 2016 Part 4, IS 2189 and state fire rules |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 1447 | TECH | Microwave links: WPC licensing under the Telecommunications Act 2023 | L1 → L2 |
| 1474 | TECH | Covert cameras: DPDP, Puttaswamy; voyeurism (BNS s.77) where cameras reach private areas | Already L2 |
| 1513, 1518 | TECH | Seizing phones found with a computer: no private power to seize; personal devices need consent | Already L3 |
| 1556, 1557 | TECH | Voice encryption and scrambling: same issue as INFO 843 (already flagged) | Already L2 |
| 1620 | TECH | Monitoring company devices: employee privacy, DPDP notice | Already L2 |
| 1632 | TECH | Collecting staff email, logons and remote sessions in misconduct cases: DPDP, IT Act | Already L3 |
| 1636 | TECH | Keystroke monitoring "within legal limits": the limits need naming | Already L3 |
| 1719 | TECH | Hold-harmless clauses in monitoring contracts: indemnity under the Contract Act | Already L2 |
| 1729, 1730 | TECH | Drones: Drone Rules 2021, DigitalSky registration, airspace zones | Already L2 |
| 1799 | TECH | Face search analytics: biometric data under DPDP | Already L2 |
| 1802 | TECH | Video admissibility: BSA s.63 certificate | Stays L2 (judgement); counsel to say whether the core-taught exception (C-03) makes it L1 |
| 1808 | TECH | Body-worn cameras: consent, notice and who may view (DPDP) | Already L2 |

#### C. Misplaced and duplicate rows

- **TECH 5.3 Digital evidence:** 1503–1518, 1521, 1522 and 1525 are investigations practice; they fit INV. 1526 (TSCM sweeps) repeats INFO 1009 and 1011.
- **TECH 5.6 forensic and investigative rows:** 1627–1635 fit INV. **Cyber due diligence of a target** (1638–1644) fits GOV 5.11 (M&A).
- **Other categories:** 1645 (key cabinets) → ACC; 1646 (scheduling software) and 1713 (patrol tour system, bicycle, radios) → GRD; 1681, 1682 (remote-work capacity) and 1686 (mass notification) → CRIS; 1728 (armoured-vehicle telemetry) → EXEC; 1821 (X-ray screening) → ACC; 1775 (motion sensors for energy saving) → METR.
- **Inside TECH:** 1603, 1604 and 1609 (maintenance and replacement, filed under Hardening) → 5.8 Maintenance; 1657 (PACS database and egress modes, filed under Network) → 5.9 PACS.
- **Duplicates within TECH:** 1816 = 1801; 1817 ≈ 1776 ≈ 1677; 1690 ≈ 1648 ≈ 1650; 1602 ≈ 1652; 1811 ≈ 1467; 1612 overlaps 1740.
- **Duplicates with other categories:** 1519 = INFO 913; 1563 ≈ INFO 1036; 1575 ≈ INFO 806 and 879; 1561 ≈ INFO 846; 1565 ≈ INFO 898; 1711 ≈ GOV 260 and 269; 1564 overlaps the PERS termination tasks.
- **IT/cyber tag is inconsistent:** 61 untagged tasks sit in the four IT/cyber sub-categories (e.g. 1542 default passwords, 1587 bypass testing, 1612 immutable logs), while some tagged tasks are not cyber (1645 key cabinets, 1654 server-room access control, 1686 mass notification). Settle the tag with the cyber specialist.

#### D. Proposed new tasks

From TECH. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| P11 | Verify a daily health check of every camera and sensor (video loss, recording status, disk health), logged, with video-loss and disk-failure alerts reaching a monitored point | L1 | CS-01: two cameras offline for six weeks. 1796 checks recording, not daily health |
| P12 | Verify bypassed or isolated alarm zones are logged with a reason, an approver and an end time, and are reviewed daily until restored | L1 | CS-01: kitchen-door zone bypassed for months. No task covers bypass control |
| P13 | Verify the recorder sits in a locked, alarmed enclosure away from the area it watches, or footage is copied off-site, so taking the recorder does not take the evidence | L1 | Indian burglars routinely take the DVR (backup case). 1806 is general |
| P14 | Verify alarms are armed and monitored off-site, with a call-out list, through weekly closures, festivals and long holidays | L1 | The case: the weekly holiday was the unwatched window. 1443 checks the model, not closure periods |
| P15 | Verify strongroom and vault walls, roof and floor carry vibration or seismic detection, not only interior motion sensors | L2 | The case: the wall was cut. 1773 covers sensors on the asset, not the shell |
| P16 | Verify IP cameras and recorders bought for the site are BIS-registered and tested to the MeitY/STQC CCTV security requirements | L2 | Indian procurement rule (to be fact-checked). Propose the Legal flag; cyber specialist to confirm |
| P17 | Verify vendor and installer remote access to recorders, panels and PACS (cloud apps, remote-desktop tools) is listed, approved, time-bound and removed when the job ends | L1 | HNI installers keep app access. INFO 771 is general |
| P18 | Verify surge and lightning protection and earthing for outdoor cameras, poles and panels, checked before the monsoon | L1 | Monsoon damage is a common Indian failure. 1779 tests grounding for video noise only |

*Numbering continues from EXEC's P1–P10; renumber if other Stage 3 lessons add proposals first.*

#### E. Cyber specialist review (D40)

- **TECH, 105 IT/cyber-tagged tasks:**
  - Authentication, credentials & encryption (23): 1527, 1528, 1530, 1532, 1533, 1534, 1535, 1540, 1543, 1544, 1546, 1547, 1548, 1549, 1550, 1551, 1552, 1553, 1554, 1558, 1560, 1564, 1565.
  - Hardening, patching, configuration & change control (26): 1567, 1568, 1571, 1573, 1574, 1576, 1577, 1578, 1579, 1580, 1581, 1582, 1586, 1590, 1594, 1595, 1600, 1601, 1602, 1603, 1604, 1605, 1606, 1608, 1609, 1610.
  - Logs, audit trails, forensics & cyber due diligence (23): 1611, 1613, 1618, 1619, 1623, 1625, 1628, 1629, 1630, 1631, 1632, 1633, 1634, 1635, 1638, 1639, 1640, 1641, 1642, 1643, 1645, 1646, 1647.
  - Security network & server rooms (32): 1648, 1649, 1650, 1651, 1652, 1653, 1654, 1655, 1656, 1657, 1658, 1661, 1664, 1665, 1666, 1667, 1668, 1670, 1671, 1672, 1673, 1675, 1676, 1677, 1680, 1681, 1682, 1684, 1686, 1689, 1690, 1691.
  - Cross-filed (1): 1818.
- **TECH, untagged tasks with cyber content (88):**
  - In the four IT/cyber sub-categories (61): 1529, 1531, 1536, 1537, 1538, 1539, 1541, 1542, 1545, 1555, 1556, 1557, 1559, 1561, 1562, 1563, 1566, 1569, 1570, 1572, 1575, 1583, 1584, 1585, 1587, 1588, 1589, 1591, 1592, 1593, 1596, 1597, 1598, 1599, 1607, 1612, 1614, 1615, 1616, 1617, 1620, 1621, 1622, 1624, 1626, 1627, 1636, 1637, 1644, 1659, 1660, 1662, 1663, 1669, 1674, 1678, 1679, 1683, 1685, 1687, 1688.
  - Elsewhere in TECH (27): 1441, 1446, 1460, 1462 (alarm transmission and PSIM); 1503, 1504, 1506, 1507, 1508, 1510, 1511, 1512, 1513, 1516, 1517, 1518, 1525 (digital evidence); 1715, 1716, 1717 (SECaaS, open standards, AI analytics); 1739 (AD/LDAP integration); 1799, 1802, 1806 (analytics, video authenticity, archive integrity); 1813 (IT and physical-security coordination); 1819, 1820 (backup and restore; hardware disposal).
- **Points for the specialist:** the L3 setting of the six attack-test tasks (1532, 1582, 1585, 1587, 1588, 1589); 1630 against INFO 877; 1676 cable distances; 1536 fixes TLS 1.3 and AES-256 in the task text; whether 1575 should drop degaussing for SSDs (as INFO 806).

---

## G. Stage 4–6 items, by category

*As submitted with each approved lesson. Proposed-task labels are renumbered in the review pass. TRN 2595 (mentions ASIS guidelines, D6) is held out of the TRN key tasks until reworded.*

### CRIS items for the Catalogue Review List (D41)

To be merged into `curriculum/Catalogue_Review_List.md` once CRIS is approved. Not shown in the lesson; the lesson quotes the xlsx unchanged. Proposed-task numbers are CRIS-local (CRIS-P1…) and are renumbered on merge.

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 1823 | CRIS | "Level 3 active danger": the catalogue defines no danger levels; name the scale or drop "Level 3" |
| 1846 | CRIS | "Telephonic Bomb Threat Checklist" is a US form name; India: the checklist issued by the local police or BDDS, or the client's own |
| 1848, 1855 | CRIS | 90–150 m (1848) and 100 m (1855) are converted US figures; confirm against Indian police and BDDS guidance, and make the two consistent |
| 1855 | CRIS | "Vent by opening windows and doors" needs checking against BDDS practice; staff should not stay near the object to do it |
| 1860 | CRIS | Mixes MTPD and "MTD" in one task; use one term (MTPD, as 1859) |
| 1942 | CRIS | "Citizens' band" radio is little used in India; name WPC-licensed or licence-exempt two-way radios |
| 1944 | CRIS | Fax machines are out of date (as INFO 859) |
| 1985, 1998 | CRIS | Name the Factories Act, OSH Code 2020 and employees' compensation; the labour codes in force since November 2025 may replace them (same question as GOV 238) |
| 2045 | CRIS | "Radio interoperability with police, fire and EMS": private users cannot join police frequencies in India (WPC). Reword as an agreed liaison channel (hotline, liaison officer, or a radio handed over on the day) |
| 2047 | CRIS | "10-second redial spacing" is an unexplained US figure; check the source or drop |
| 2062 | CRIS | Name the Indian anchor for photoluminescent exit signs: NBC 2016 Part 4 and the relevant IS |
| 2096, 2097, 2100 | CRIS | Snow, ice and winter boilers fit hill sites only; limit them as 2098 and 2099 already are |
| 2104 | CRIS | "Second floor" is US numbering (Indian first floor); say "at least one floor above the expected flood level" |
| 2120 | CRIS | "Call EMS": name 108 (ambulance in most states) and 112 |
| 2126–2129, 2217, 2218 | CRIS | The six WHO pandemic alert phases were replaced by WHO in 2013; use the current WHO phases with MoHFW and state orders under the Epidemic Diseases Act 1897 and the DM Act 2005 |
| 2153 | CRIS | ISO 22301:2019 has a 2024 amendment (climate change); cite the current edition |
| 2186 | CRIS | About 4 litres per person per day is a drinking minimum; Indian heat needs more. Check against NDMA guidance and add a heatwave note |
| 2188 | CRIS | Signal flares may count as explosives under Indian rules; check, or replace with torches and whistles |
| 4173 | CRIS | Name the source: the Manufacture, Storage and Import of Hazardous Chemical Rules 1989 and the Factories Act |
| (general) | CRIS | As BLDG 1268–1272: 133 CRIS tasks are worded as client actions (Stage, Stock, Position, Raise, Coordinate…). Rewording to "Verify…" would make them Do, and most L1, under D36 |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 1828 | CRIS | "Fight" with "maximum aggression" and "securing any disarmed weapon": private defence (BNS ss.34–44) and possession of a seized weapon (Arms Act 1959) | L1 → L2 |
| 1881 | CRIS | Bandhs, strikes and lawful union protests: IR Code 2020 and court rulings on enforced bandhs | Already L2 |
| 1912 | CRIS | Breach notification windows: DPDP Act and Rules, CERT-In 6-hour direction | Already L2 |
| 1985 | CRIS | Statutory accident reports: Factories Act and OSH Code (see A) | Already L2 |
| 2212 | CRIS | Tracking employees in travel status: location data under DPDP (notice, purpose, retention) | Already L2 |
| 2225 | CRIS | IR team authority to confiscate or disconnect equipment and monitor activity: no private power to seize personal devices; DPDP and IT Act (as TECH 1513, 1632) | Already L2 |
| 4175 | CRIS | Extortion: whether a payment can expose the family (BNS extortion; UAPA where terror funding is suspected); police advice first | Already L3 |

#### C. Misplaced and duplicate rows

- **CRIS duplicates:** 2206 = 1925 (off-site backups and warm or hot sites), with 1868 overlapping; 2205 ≈ 1917 (information protection in the BCP); 2215 ≈ 2080 and 2216 ≈ 2081 (earthquake response training); 2209 ≈ 2210 ≈ 1953 (structural clearance before re-entry); 1859 ≈ 1871 (maximum tolerable outage); 2004 ≈ 2005 ≈ 2013 (roles by position with alternates); 2007 ≈ 2017; 1962 ≈ 2012; 2030 ≈ 2031 ≈ 2032 (EOP structure); 2039 ≈ 2041 (NDMA IRS); 2060 ≈ 2047 (charged phones and spare batteries); 2161 ≈ 2142.
- **Inside CRIS:** 1915 (backup plans for each CSIRT element) sits in Civil unrest; it belongs with the CSIRT rows in Cross-filed. 2165 (post-pandemic review) fits 5.10 Natural hazards. 1913 (cyber root cause) overlaps the CSIRT rows.
- **CRIS duplicates of other categories:** 1897 = BLDG 1320 (isolate upper floors if the lobby is breached); 1891, 1896 and 2090 ≈ BLDG 1295 (boarding up and shutters); 2213 ≈ BLDG 1269 and 1271 (anchoring equipment); 2200 overlaps BLDG 1323 (training in utility shut-offs); 2058 ≈ ACC 1389 (rapid-entry key vaults); 2137 (review of historical incidents) fits RISK; 1833 (preserve the crime scene) and 1913 overlap INV.
- **Training rows:** 1846, 1847, 2080, 2081, 2200, 2214, 2215, 2216 and 2219 are training tasks; settle with TRN which category owns them.
- **From other categories' lists:** CRIS accepts ACC 1354 (rerouting deliveries before severe weather) and 1360 (pandemic supply) into 5.10 or 5.12; TECH 1686 (mass notification) duplicates CRIS 2067, and TECH 1681, 1682 (remote-work capacity) overlap 2087; SITE 1220 (active-shooter plans) belongs in 5.1. PERS 749–769 (scene safety) fit INV better than CRIS.

#### D. Proposed new tasks

From CRIS. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| CRIS-P1 | Verify a written dismiss-or-shelter rule for heavy rain and flood warnings: who decides, the IMD warning or rainfall trigger, the latest safe release time for staff routes, and the stay-put provisions (food, water, bedding, phone charging) once that time has passed | L2 | The case (Mumbai 2005). 2103 says dismiss before roads flood but sets no trigger, owner or cut-off |
| CRIS-P2 | Verify a staff-in-transit welfare check after any major event: a list of staff on the road or travelling, a way to reach each when mobile networks fail, and a named owner who closes it out | L1 | The case; 1892 covers unrest only, 2212 business travel only |
| CRIS-P3 | Verify a heat plan for guards and outdoor staff, triggered by IMD heat warnings: shaded posts, drinking water, rest cycles, shift changes and first aid for heat illness | L1 | Heatwaves kill outdoor workers in India; 4172 covers cooling for the building, not people |
| CRIS-P4 | Verify a lift-rescue arrangement for power cuts and floods: automatic rescue devices where fitted, trained staff, and the lift contractor's 24-hour number at the security desk | L1 | People trapped in lifts during power cuts are a common Indian emergency; no task covers it. Propose the Legal flag where state lift rules apply |
| CRIS-P5 | Verify the CMT acts on official alerts (IMD, state disaster authority, NDMA Sachet, police) and checks messages forwarded on social media against them before acting or passing them on | L1 | Rumours spread faster than warnings; 2130 covers pandemic rumours only |
| CRIS-P6 | Verify crowd safety for events and festival or religious gatherings on the client's premises: capacity, entry and exit flow, barricades, stewards, police and fire permissions | L2 | Crowd crushes recur in India; no CRIS task covers client-run events. Propose the Legal flag |
| CRIS-P7 | Verify generators, fuel, UPS and main electrical panels are above the recorded flood level or protected, so back-up power survives the flood that cuts the mains | L1 | The commonest Indian continuity failure; 4172 says "raised critical equipment" without naming the power chain |

- **EXEC P6 (kidnap and extortion plan for the principal and family):** CRIS supports it and proposes its home is CRIS 5.1, beside 4175 and 4176. Not repeated here.

#### E. Cyber specialist review (D40)

- **CRIS, 17 IT/cyber-tagged tasks:** 1903, 1904, 1907, 1908, 1910, 1911, 1914, 1923, 1926, 1928, 1930, 1934, 2011, 2043, 2067, 2087, 2151.
- **Untagged tasks with cyber content (31):** 1824, 1905, 1906, 1909, 1912, 1913, 1915, 1917, 1925, 1929, 1931, 1933, 1935, 1936, 1945, 2049, 2089, 2112, 2205, 2206, 2220, 2221, 2222, 2223, 2224, 2225, 2226, 2227, 2228, 1868, 1943.
- **Points for the specialist:** whether the CSIRT and incident-response rows (2220–2228) belong in CRIS, INFO or TECH, and should be tagged; 1911 (scanning restored systems for backdoors) and 1913 (root cause with forensic experts) as specialist work; 1912 timing against CERT-In and the DPDP Rules; 2011, 2043 and 2067 are tagged but are mostly not cyber tasks (as TECH's tag issue).

### GRD items for the Catalogue Review List (D41)

Rows to merge into `curriculum/Catalogue_Review_List.md`, by section. Proposed new tasks are labelled GRD-P1 onwards; give them P-numbers at merge time. Nothing here appears in the lesson; the lesson quotes the xlsx unchanged.

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 2244, 2245 | GRD | FTE sums use a 40-hour week (168/40 = 4.2). The Indian working week is 48 hours (OSH Code); restate the figures or say "per the applicable working week" |
| 2257 | GRD | "Two shifts per week" reads wrongly (probably "two double shifts"); "48 weekly hours (Sat-Fri)" should point to the OSH Code and state rules, with overtime limits |
| 2251 | GRD | Code on Wages sets overtime at twice the ordinary rate; the hours and overtime caps sit in the OSH Code and state rules. Name each for its part |
| 2328 | GRD | "Fingerprint checks": private employers cannot run fingerprint checks in India; the route is police verification under PSARA and state rules |
| 2329 | GRD | "Randomised ongoing drug testing" is US practice; align with GOV 136 (consent-based, safety-sensitive roles only) |
| 2332 | GRD | Physical standards ("height-weight", "23 kg lift") should point to the state PSAR Rules' physical standards, read with the RPwD Act (2334) |
| 2333 | GRD | "90 days before deployment" and "within 30 days of anniversary" are US contract terms; check what the state PSAR Rules require |
| 2335 | GRD | One and two years' experience are contract benchmarks, not law; label as RAIVAN or contract benchmark |
| 2370 | GRD | "8 hours classroom and 16 hours OJT" is a US benchmark far below Indian PSAR training rules (the Central model rules set a much longer course, shorter for ex-servicemen); cite the state rules |
| 2386 | GRD | "Civil liability" is the US tort framing; the Indian anchors are BNS, BNSS s.40, private defence and the labour codes |
| 2418 | GRD | Lists US and ASIS certifications (IFPO, PSP, PCI, IAHSS); keep the PSARA-recognised training first, and add Indian sector courses (e.g. DGR resettlement courses for ex-servicemen) |
| 2437 | GRD | "Accreditation-mandated continuous education" for hospitals and hotels: name the Indian accreditors (e.g. NABH for hospitals) or recast |
| 2452 | GRD | "As licensing law requires": check whether PSARA or state rules impose a duty on the guard to report convictions; otherwise make it a contract term |
| 2456 | GRD | "Licensed arms dealer or armourer": check the Arms Rules 2016 wording for repair and maintenance licences |
| 2467 | GRD | The use-of-force continuum (control holds, chemical, intermediate weapons) is a police model; recast within private defence (BNS ss.34–44) |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 2280 | GRD | Detention "only where legally authorised": BNSS s.40, wrongful restraint (BNS) | Stays L1 (core-taught exception, C-03) |
| 2470 | GRD | Deadly force: when private defence extends to causing death (BNS ss.34–44) | Stays L1 (core-taught exception, C-03) |
| 2281 | GRD | Temperature and symptom screening: health data under DPDP (as ACC 1362) | L1 → L2 |
| 2283 | GRD | Guards photographing people: privacy (Puttaswamy) and DPDP | L1 → L2 |
| 2329 | GRD | Drug testing of guards: consent, NDPS Act, as GOV 136 | L1 → L2 |
| 2331 | GRD | Psychological evaluation: health data, Mental Healthcare Act 2017, DPDP | L1 → L2 |
| 2251, 2257 | GRD | Working hours, overtime caps and weekly rest under the OSH Code, Code on Wages and state rules | 2251 already L2; 2257 L1 → L2 |
| 2462 | GRD | Stun guns and CEDs for private guards: legal status unclear (same question as 2465) | Already L2 |
| 2469 | GRD | Handcuffs by private guards: no power to restrain beyond a s.40 arrest (2465 already says so) | L1 → L2 |
| 2324 | GRD | Protests: no arrest or suppression; Article 19 rights and BNSS | Already L2 |

#### C. Misplaced and duplicate rows

- **GRD duplicates:** 2484 = 2312 (notify supervisor for emergencies not covered); 2481 ≈ 2303 (residential post audits); 2480 ≈ 2243 (staffing from risk profile); 2482 ≈ 2262 (work-area conditions); 2474 ≈ 2238 (automation or human post); 2478 ≈ 2307 (consistent orders); 2483 ≈ 2295 (patrol hazards); 2285 ≈ 2286 (escorts).
- **GRD duplicates of other categories:** 2477 ≈ GOV 237 (certificates of insurance); 2476 ≈ GOV 243 (use-of-force policy and insurance); 2442 and 4171 are also C-03 checklist rows; 2281 ≈ ACC 1362 (health screening); 2276 ≈ ACC 1348 and 1363 (package screening); 2326 ≈ GOV 132 and 214 (PSARA screening).
- **Escort conflict:** 2287 (host, not officer, escorts visitors) carries the source conflict also noted at ACC 1412. Settle both together.
- **Better placed elsewhere:**
  - 2393 to 2397 (training of protective personnel, EP curricula, studying the principal's industry) → EXEC
  - 2323 (active-assailant tactics) and 2441 (Run, Hide, Fight) → CRIS, or cross-reference
  - 2384 (training officers in investigation and cognitive interviewing) → INV
  - 2403 to 2432 (instructional design, academies, mentoring, certifications: 30 rows) are training-programme design, not guard-force audit → TRN "Training programme delivery & tracking", or keep with a cross-reference
  - 2249 (dedicated guards for meeting rooms) ≈ ACC 1433; keep one
  - 2473 (vertical versus network organisational models) → MGMT

#### D. Proposed new tasks

From GRD. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| GRD-P1 | Verify guards receive at least the state minimum wage by bank transfer, with PF and ESIC deposited, by checking payslips and challans against the contract | L1 | 2229 and 2230 check the bid, not the pay that reaches the guard; the client can be liable as principal employer |
| GRD-P2 | Verify every guard has a weekly day off and that no guard works more than a set number of consecutive 12-hour nights, from the attendance register | L1 | CS-01: 30 straight 12-hour shifts; 2252 assumes rotating shifts with three days off |
| GRD-P3 | Verify post orders are written in a language each guard on that post reads, and that the guard can explain them | L1 | Common Indian gap; 2308 checks presence, not usability |
| GRD-P4 | Verify the agency's QRT claim is tested at least twice a year, at night, and the measured time is recorded against the contract | L1 | CS-01 QRT (5 minutes claimed, 16 measured); 2317 covers guard response, not the agency's QRT |
| GRD-P5 | Verify no guard is deployed before police verification is complete, and that "verification applied for" cases are tracked to closure | L1 | The commonest Indian screening gap; 2330 does not name pending verification |
| GRD-P6 | Verify guards are not posted alone where the post holds cash, valuables or keys to high-value areas, or that compensating controls (two-person rule, tracking, check-ins) exist | L2 | The case: one guard was the whole control |
| GRD-P7 | Verify guard cabins have shade, a fan or cooling, light, drinking water and access to a toilet, so the guard need not leave the post | L1 | Indian conditions; 2262 is generic. The case began with a guard leaving his post |

#### E. Cyber specialist review (D40)

- **GRD:** the 4 IT/cyber-tagged tasks: 2274, 2275 (personnel and work-site databases), 2439 (tamper-proof training records database) and 2473 (vertical versus network organisational models: the tag looks wrong; confirm or remove).
- **Untagged tasks with cyber content:** 2270 (automated incident management and visitor logging), 2289 and 2291 (electronic tour data and patrol recorders), 2388 (training in access control, alarm monitoring and video analytics), 2411 and 2417 (distance learning and LMS).

### TRN · Items for the Catalogue Review List (D41)

*Found while drafting the TRN lesson. Not in the lesson; the lesson quotes the xlsx unchanged. Proposed-task labels (TRN-P1…) are renumbered in the review pass.*

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 2490, 2495, 2496, 2504, 2555 | TRN | "Active shooter" and "Run/Hide/Fight" are US doctrine. Indian armed attacks are mostly terror attacks with firearms and grenades (26/11). Suggest "armed attack" and an Indian reference (NDMA, state police or NSG guidance) if one exists |
| 2487 | TRN | ATM "vestibule" is US usage; India uses ATM kiosks, often guarded. RBI ATM security directions are the Indian anchor (as RISK 347) |
| 2486 | TRN | "Business watch, neighbourhood-style … crime prevention officers": India has no such role. Name beat officers, RWAs and city police community schemes |
| 2572 | TRN | "In each country": inside India the issue is language and literacy by state and workforce. Add language and literacy level |
| 2575 | TRN | Name the Indian law: Immoral Traffic (Prevention) Act 1956 and BNS s.143 |
| 2595 | TRN | Names "ASIS guidelines". Under D6, consider "international guidelines (reference only)". Also confirm the PSARA training standard cited (Central Model Rules 2020 training hours) |
| 2511, 2512 | TRN | "Child ID kits" and "property marking" are US police schemes with no Indian equivalent |
| 2565 | TRN | "Qualified forensic experts": name the Indian equivalent (e.g. RCI-registered clinical psychologists); few threat-assessment specialists exist in India |
| 4177 | TRN | Add cybercrime.gov.in and the Sanchar Saathi "Chakshu" facility for reporting suspected fraud calls, alongside 1930 |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 2501 | TRN | "FIGHT … maximum aggression, improvised weapons": must stay within private defence (BNS ss.34–44) | Already L2 |
| 2502 | TRN | Staff handling an attacker's firearm: Arms Act possession and evidence handling | Already L2 |
| 2511, 2512 | TRN | Child ID kits collect children's personal data: verifiable parental consent (DPDP s.9) | Already L2 |
| 2530 | TRN | Phishing tests on staff: notice in policy and employment terms, DPDP; IT Act s.66D (impersonation) if an outsider runs it | Already L2 |
| 2529 | TRN | Flag review: training operators to *refuse* credential requests is not legally sensitive. The flag may belong to the phishing-test task (2530). Counsel to confirm | Stays L2 (Teach) |

#### C. Misplaced and duplicate rows

- **Misplaced (TRN "Cross-filed"):** 2588 (investigator training budgets) → INV; 2594 (selling certified training externally) → MGMT, and it is a business choice, not an audit control; 2597, 2598, 2599 (residential agents and protection-team training) → EXEC or GRD; 2601 (operators responding to social engineering) is operator conduct, not training → INFO or TECH; 2547 (contractor academy and e-learning instructors) → GRD "Training & certification".
- **Duplicates:** 2511 ≈ 2512; 2496 ≈ 2504; 2497 is contained in 2503; 2490 ≈ 2582 (100% completion); 2555 ≈ 2564; 2557 ≈ 2600; 2524 ≈ 2526; 2529 ≈ 2601; 2531 ≈ 2532; 2551 ≈ 2552 ≈ 2554 (tailgating); 2577 ≈ 2580; 2506 ≈ INFO 926.

#### D. Proposed new tasks

| # | Proposed task | Level | Why |
|---|---|---|---|
| TRN-P1 | Verify awareness and training for household staff, guards, drivers and contract workers is given in a language they understand and at their literacy level, and that understanding is checked by "show me" questions, not signatures alone | L1 | No task covers language or literacy; multilingual, low-literacy workforces are the norm in India |
| TRN-P2 | Verify every new or relief household staff member, driver and contract worker receives a security induction (house rules, alarm, who may enter, how to raise the alarm) before receiving keys, codes or the family's schedule | L1 | 2567 covers corporate orientation; 2597 covers residential agents only; GRD 2237 covers relief guards only |
| TRN-P3 | Verify payment, PA and family-office staff are trained to confirm urgent money or data requests from executives or family members by calling back on a known number, whatever the channel (WhatsApp, email, voice or video) | L1 | INFO 897 assesses BEC and deepfake exposure, but no task trains staff (backup case: Pune 2022) |
| TRN-P4 | Verify household staff and guards are trained to verify anyone claiming to be police, tax, utility or courier officials by calling the office or police station on a known number before entry, and to inform the family first | L1 | Fake-official raids on homes and jewellers are reported in India; TEST 4183 tests this, but no task trains for it |
| TRN-P5 | Verify drivers are briefed on security: discretion about routes and timings, no sharing of family movements, vehicle checks, what to do if followed or stopped, and a duress signal | L1 | EXEC 1068 separates trained security drivers from chauffeurs; no task covers briefing the family's ordinary drivers |
| TRN-P6 | Verify awareness content is updated after incidents, near-misses and new local scam patterns (police and I4C advisories) within a set period, with the change recorded | L1 | MGMT 3723 covers lessons learned generally; CRIS 1914 covers cyber incidents only |
| TRN-P7 | Verify children of the family receive age-appropriate security briefings agreed with the parents: safe-pickup password, not sharing location or school details, what to do if approached | L1 | No task covers children's own awareness; INFO 4168 limits what adults share |

#### E. Cyber specialist review (D40)

- **TRN:** the 12 IT/cyber-tagged tasks (2506, 2509, 2510, 2512, 2528, 2529, 2530, 2531, 2532, 2533, 2538, 2554), plus untagged tasks with cyber content: 2519, 2521, 2524, 2525, 2527, 2534, 2552, 2586, 2601, 4177.
- **2530 (phishing tests):** if RAIVAN runs the test, it is an active test of people and systems (D42, specialist); L1 and L2 check the client's or specialist's report. Specialist to confirm.

### TEST · Items for the Catalogue Review List (D41)

Draft rows to add to `curriculum/Catalogue_Review_List.md` once TEST is approved. Same section format. Nothing here appears in the lesson; the lesson quotes the xlsx unchanged.

---

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 3462 | TEST | "Bills of lading": inland Indian movements use e-way bills, delivery challans and GRNs |
| 3476 | TEST | "AC&D" (alarm communication and display) is unexplained; spell it out |
| 3490 | TEST | TV lines are an analogue measure; IP cameras are judged in pixels per metre (IEC 62676-4 bands) |
| 3502 | TEST | "Period required by the regulator or settlement" comes from US consent orders; Indian anchors are CERT-In empanelled auditors and RBI, SEBI and IRDAI audit directions |
| 3521, 3525 | TEST | "Local emergency services" and "EMS": in India, the police station, the fire station and 108 ambulance, with 112 (ERSS) told not to dispatch for a drill |
| 3528 | TEST | "Active-shooter" is US framing; the Indian case is an armed or fidayeen attack (26/11 pattern), with state police guidance |
| 3529 | TEST | "Speed-dial to local police": name 112 (ERSS) and the police station's direct number |
| 3533 | TEST | Lists US (DoS K, ASTM) and UK (PAS 68) ratings; add IWA 14-1 as the international standard. India has no national crash standard |
| 3537 | TEST | CAN/ULC S536/S552 (Canadian); Indian anchors are NBC 2016 Part 4, IS 2189 and state fire-service rules (as TECH 1780) |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 3464, 3465 | TEST | Attempting unauthorised entry: criminal trespass (BNS s.329) unless authorised in writing | Already L3 |
| 4182 | TEST | Covert entry exercise: same as 3465; oddly unflagged while 4183 and 4185 are flagged | Already L3 |
| 4184 | TEST | Insider-reach test touches records and credentials: DPDP, IT Act s.43 | Already L3 |
| 3511, 3512, 3513, 4186 | TEST | Penetration and network testing: IT Act ss.43, 66; consent of every system owner, including cloud and ISP | Already L3 |
| 3522 | TEST | Simulated phishing of staff: IT Act, DPDP notice, employment terms (as TECH 1532) | Already L3 |
| 3520 | TEST | Simulated use of force by armed personnel: Arms Act; no live arms or ammunition in an exercise | Already L2 |
| 3530, 3531 | TEST | Destructive wall and roof tests: the property owner's written consent (landlord and tenant) | Already L2 |
| 3519 | TEST | Unannounced drills: injury and panic liability; written approval and safety controls | Already L2 |

#### C. Misplaced and duplicate rows

- **Inside TEST:** 3464 (server-room entry attempt, filed under Alarm functional tests) → 5.10 Red teaming, beside 3465 (same source). 3519 (unannounced drills, filed under Red teaming) → 5.7 Emergency drills. 3522 joins two tests (phishing simulation and egress drills): split it.
- **Duplicates within TEST:** 3472 ≈ 3475; 3473 overlaps both. 3496 repeats 3493, 3494 and 3495. 3501 ≈ 3503 ≈ 3504. 3512 ≈ 3513; 3511 overlaps 3513.
- **Duplicates with other categories:** 3462 ≈ ACC 1349; 3466 ≈ GRD 2317; 3471 ≈ TECH 1764; 3475 ≈ ACC 1436; 3476 ≈ TECH 1442; 3492 ≈ SITE 1137; 3493 ≈ INFO 830; 3497 ≈ INV 3148; 3498 = MGMT 3971; 3499 ≈ INV 2859; 3500 ≈ GOV 47; 3527 ≈ TRN 2507; 3537 ≈ TECH 1780; 3541 ≈ TECH 1751; 3512 ≈ TECH 1641.
- **Other categories:** 3538 (informant reliability) → INV; 3506 (expense reviews) and 3509 (case-handling debriefs) → INV; 3505 (IFC) → GOV 5.9; 3548 (controls replicable by competitors, from business principles) → RISK; 3477–3487 cross-reference CRIS (keep in TEST, link both ways).
- **Core lessons quote older wording:** C-03 quotes 4183 as "Test staff against…" (xlsx: "Test reception, staff and household staff against…"); C-06 adds a comma to 3467; C-05 paraphrases 3545, 3549, 3551 and 3553. Align in the review pass.

#### D. Proposed new tasks

From TEST. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| TEST-P1 | Obtain signed red-team authorisation and rules of engagement before any covert, pretext or insider test: scope, dates, named testers, methods, exclusions, stop conditions, the police-notification decision and a 24-hour client contact; each tester carries a copy | L2 | No task holds the authorisation itself; 4182 only says "within agreed scope". Propose the Legal flag |
| TEST-P2 | Verify testers carry no weapons, use no force, cause no damage beyond agreed limits, and on challenge stop, identify and call the client contact | L1 | D19 and C-03 rules have no catalogue task |
| TEST-P3 | Verify red-team evidence (photos, recordings, captured credentials or documents) is logged, held securely and returned or destroyed after the debrief, with no third-party personal data kept | L2 | DPDP; 4187 covers the debrief, not the evidence |
| TEST-P4 | Verify staff caught out by a test are not disciplined on the test alone; results go to training and are reported by role | L2 | D25; protects the test programme and the staff |
| TEST-P5 | Verify a test register for every critical control (alarms, doors, cameras, generator, drills): owner, frequency, last result and open failures | L1 | Many TEST tasks set tests; none checks the register that proves they happen |
| TEST-P6 | Verify findings from audits, tests and incidents are tracked to closure with an owner and date, and closed only on a passed retest | L1 | The case (Delhi High Court 2011); 4187 covers red-team findings only. Check overlap with METR and MGMT |
| TEST-P7 | Test screening (X-ray, DFMD, HHMD, frisking) with marked inert test items under written authorisation and a control officer; never real explosives, weapons or replica firearms in public view | L3 | Common Indian practice (dummy tests at airports and vital installations); no task covers it. Propose the Legal flag |

*Labels TEST-P1 to P7 are renumbered in the review pass.*

#### E. Cyber specialist review (D40)

- **TEST, 4 IT/cyber-tagged tasks:** 3464, 3511, 3512, 3522.
- **TEST, untagged tasks with cyber content (12):** 3476, 3491 (alarm data delivery, latency, write speed); 3493, 3496 (IAP and ISS control audits); 3501, 3503, 3504, 3505 (technical controls, ISMS, IFC IT controls); 3513, 4186 (penetration testing; combined physical and cyber); 3514, 3515 (ISS assessments).
- **Points for the specialist:** the L3 setting of 3511, 3512, 3513, 3522 and 4186 (D42); whether 3464 is cyber at all (it is a physical entry attempt); whether 3513 should carry the tag.

### INV items for the Catalogue Review List (D41)

To be merged into `curriculum/Catalogue_Review_List.md` when INV is approved. Not shown in the lesson; the lesson quotes the xlsx unchanged. Proposed new tasks are labelled INV-P1 onwards and get P-numbers at merge time.

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 2716 | INV | Employees' compensation insurance: same question as GOV 238 (Code on Social Security 2020) |
| 2729 | INV | "Dialog" and other US database names are dated examples; name Indian sources (MCA21-based services, eCourts) or drop the brand names |
| 2787–2790, 2803–2813 | INV | Collection of urine, blood, saliva, buccal swabs, hair and tissue: in India this is done by a registered medical practitioner or the police (BNSS medical-examination provisions), never by private security. Recast as "Verify that…/Leave to…" |
| 2839 | INV | "Scan cartridge cases into the national ballistics network" is the US NIBIN model; private parties in India have no access. Police and FSL only (as 2840) |
| 2846 | INV | Processing surveillance film is dated; today it is digital export |
| 2917 | INV | Red-flag list comes from the US identity-theft rule; the Indian anchor is RBI fraud and KYC directions plus DPDP |
| 3027 | INV | "Hearsay admissibility", "statements against self-interest" are US evidence terms; recast in BSA terms (admissions, confessions, s.63 records) with counsel |
| 3054 | INV | "Every 30 days in the private sector" is a US norm; keep as a RAIVAN benchmark or drop the claim |
| 3067 | INV | "Regular business record" is the US business-records exception; Indian anchors are the BSA provisions on entries in books of account and the s.63 certificate (counsel to name sections) |
| 3195–3199, 3208, 3211, 3231, 3232 | INV | Controlled drug purchases and buy-bust arrests: under the NDPS Act a private operative who buys narcotics commits an offence; only police can run controlled buys. Recast as "refer to police" (see B) |
| 3255–3263 | INV | Accusatory interrogation method (behaviour-provoking questions, themes, blocking denials, alternative question built on guilt): conflicts with C-07 (rapport, not interrogation) and risks inducement under BSA s.22. Recast or mark as police-only reference |
| 3264 | INV | "One of the four approved formats" points to a list that is not in the catalogue (as PERS 566) |
| 3277 | INV | "Decide the proposed disciplinary outcome at the outset" reads as prejudging the case, against natural justice and 2862; GOV 163 (define the acceptable outcome) is the right wording |
| 3370 | INV | Task text ends with "(unsure)": a drafting note left in the xlsx |
| 3385 | INV | CFE and CFI are US certifications; India has no statutory investigator qualification. Keep as examples, not requirements |
| 3408 | INV | "Investigate harassment and sexual harassment allegations": under the POSH Act 2013 the Internal Committee inquires; security only preserves evidence on request |
| 3415 | INV | "EAP participation" is US practice; Indian anchors are the Standing Orders, MHCA 2017 and the client's own policy (see PERS 669) |
| 3417 | INV | "Drug-testing exemptions for injured staff" comes from US workers'-compensation practice |
| 3432 | INV | "Ethnicity" and "socioeconomic background" for blending an operative: in India, region, language and community; any selection by such traits needs counsel's view |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 2787, 2803, 2811 | INV | Biological samples from victims or suspects: consent, bodily privacy, BNSS medical-examination rules | Already L3 |
| 2983, 2984 | INV | Mining HR, payroll, disciplinary, tax and vehicle records for intelligence: DPDP purpose limits (s.7 employment use) | Already L3 |
| 3001 | INV | Criminal history of a subject: presumption of innocence and DPDP (as PERS 508, 509) | Already L2 |
| 3013, 3381 | INV | Social-media investigation and monitoring of employees: Puttaswamy proportionality, DPDP | Already L3 |
| 3071 | INV | Publishing incident outcomes: defamation (BNS and civil) | Already L2 |
| 3077 | INV | "Identify and detain perpetrators": private arrest only within BNSS s.40, hand-over to police at once | Stays L1 (core-taught exception, C-03) |
| 3195–3199, 3203–3205, 3208, 3209, 3211, 3231, 3232 | INV | Drug buys, operative-assisted theft, criminal associates, ruses, stings and buy-busts: NDPS Act, abetment and entrapment under BNS | Already L3 |
| 3235 | INV | Covert operations as last resort with no intrusion into privacy or protected activity: same issue as the flagged undercover rows 3142 and 3149 | Already L2 |
| 3247, 3276 | INV | Clear exit; no private interrogation: false imprisonment and BNSS s.40 | Stay L1 (core-taught exception, C-03, C-07) |
| 3256, 3261 | INV | Accusatory themes and the alternative question: inducement under BSA s.22 | Already L3 |
| 3308 | INV | Recording interviews: consent and notice (DPDP); covert recording is GOV 183 | Stays L1 (core-taught exception, C-07) |
| 3335 | INV | Personnel, payroll and salary-attachment files before interviews: DPDP purpose limits | Already L3 |
| 3408 | INV | POSH Act route (see A) | Already L3 |
| 3412 | INV | Lifestyle and financial inquiries into executives: privacy and DPDP (as EXEC 1072) | Already L3 |
| 3427 | INV | Asking about alcohol and medication: health data under DPDP | Already L3 |

#### C. Misplaced and duplicate rows

- **TECH's open question (5.3 digital evidence and 5.6 forensic rows → INV?).** Agree, in part. Move the investigative handling rows (TECH 1503–1518, 1521, 1522, 1525, 1627–1635) to INV, under a new sub-category "Digital evidence & computer forensics" or into 5.3/5.9. Keep in TECH the system-side rows (1520, 1524, 1616, 1626, 1802–1806), which test the client's video and log systems. TSCM (1526) stays with INFO 5.11. Levels do not change on the move. INV already holds overlapping rows that would then sit together: 2820 ≈ TECH 1507/1508; 3114 = TECH 1522; 3124 ≈ 2843 ≈ TECH 1520; 3122 ≈ TECH 1802; 2912 ≈ TECH 1616.
- **Also into INV, as proposed by others:** ACC 1393, 1394 (evidence-store keys and chain of custody) → INV 5.9, beside 3115. PERS 749–769 (scene safety: PPE, sharps, confined spaces): CRIS fits better than INV, as they are responder safety, not investigation.
- **Duplicates of the Core Module (C-07, C-03):** 3289, 3290, 3291, 3293, 3298, 3304, 3305, 3306, 3308, 3310, 3321, 3325, 3357 are already C-07's checklist; 3271 (PEACE) is C-07's method; 3247 and 3276 repeat GOV 189 and C-07; 3392 ≈ 3357 ≈ 3268 ≈ GOV 187; 2738 and 3017 repeat GOV 137 (polygraph); 3096, 3099 and 2647 are cited in C-06.
- **Duplicates of GOV 5.8 and 5.2:** 2606 ≈ GOV 163; 2908 ≈ 2919 ≈ GOV 166; 3029 ≈ GOV 170; 3144 ≈ GOV 181; 3372, 3447 ≈ GOV 182; 3152, 3167 ≈ GOV 50, 52; 2615 ≈ GOV 120; 2618–2620, 2622, 3370 ≈ GOV 60, 66 (hotline and vigil mechanism); 3408 ≈ GOV 4154 (POSH).
- **Duplicates of PERS:** 2863 ≈ PERS 571; 2675 ≈ PERS 505; 2654, 2669 ≈ PERS 677; 3001 ≈ PERS 496; 2865, 3422, 3423 ≈ PERS 5.13; 3415, 3425, 3426, 3433 ≈ PERS 5.11.
- **Duplicates of INFO 5.7:** 2953 ≈ INFO 899; 3073 ≈ INFO 914; 3066 ≈ INFO 919, 922; 2652, 2639 ≈ INFO 912.
- **Duplicates within INV:**
  - Case records: 2603 ≈ 2635 ≈ 2636; 2631 ≈ 3053 ≈ 3054 ≈ 3056 ≈ 3065 ≈ 3074 (report cadence); 2647 ≈ 2649 ≈ 3119.
  - Records searches: 2726 ≈ 4166 ≈ 3005; 2727 ≈ 3006; 3001 ≈ 3009 ≈ 4165; 2699 ≈ 2700.
  - Lab requests: 2731 ≈ 2732; 2801 ≈ 2802; 2751 ≈ 2836 ≈ 2837.
  - Information compromise: 2902 ≈ 2907 ≈ 2919; 2911 ≈ 2922; 2909 ≈ 2921 ≈ 2923; 2906 ≈ 2918; 2904 ≈ 2920.
  - Method: 2926 ≈ 2928; 2929 ≈ 2965 ≈ 2990 ≈ 3007; 2980 ≈ 2985 ≈ 2986.
  - Reporting and scene: 3024 = 3233; 3120 ≈ 3121 ≈ 3122; 3128 ≈ 3129 ≈ 3130; 3131 ≈ 3132 ≈ 3133.
  - Undercover: 3142 ≈ 3149 ≈ 3235; 3151 ≈ 3166; 3187 ≈ 3228; 3189 ≈ 3229; 3227 ≈ 3299.
  - Fraud and misconduct: 2852 ≈ 2863; 2862 ≈ 2869; 2850 ≈ 3399; 2847 ≈ 3403; 3398 ≈ 3401 ≈ 3433.
  - People and training: 3385 ≈ 3429; 3441 ≈ 3442; 3030 ≈ 3449; 3435–3440 could be one row.
- **Conflicts within INV:** 3060 (undercover narratives in the first person) contradicts 3189 and 3229 (third person). 3324 (closed questions first) contradicts 3323 and C-07 (open first, then probe). Settle with the L3 investigator.
- **Better placed elsewhere:**
  - 2699–2724 (26 rows: articles, shareholders, business plans, capex, lenders, tax, receivables, inventory) are a corporate-finance due-diligence checklist outside RAIVAN's scope. Replace with one row ("Verify financial and legal due diligence was done by qualified accountants and counsel") in GOV 5.11, or tag them as specialist referral.
  - 2755–2764 (metallurgy, failure analysis) are engineering investigation; keep only as a specialist-referral note.
  - 2861 (property markers) → ACC; 2870, 2872 (incident audits, loss data to refine goals) → METR or RISK; 2924 and 3234 (post-travel and post-show debriefs) → INFO 5.8 or EXEC; 3374 (secure communications devices) → INFO; 3454 (crisis-plan coordination) → CRIS; 3363 (proactive theft-prevention programme) → MGMT or PERS.
  - 3434–3452 (investigator training, 19 rows) could sit in TRN; kept in INV here because the content is investigation-specific. Settle with the TRN draft.
  - 3213, 3215, 3216 (elder and childcare abuse, food plants for government clients, discrimination complaints) are sector-specific; keep, with a sector note.

#### D. Proposed new tasks

From INV. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| INV-P1 | Verify sexual-harassment complaints go to the POSH Internal Committee, and that security only preserves evidence (CCTV, access logs) at the committee's written request | L1 | 3408 has security investigating harassment; the POSH Act gives the inquiry to the IC. Propose the Legal flag (core-taught exception: GOV 4154 is L1) |
| INV-P2 | Verify a written referral rule names who decides a police, EOW or CBI complaint, the loss thresholds and the time limit, including regulator-mandated reporting (e.g. RBI fraud reporting for banks), and that recent cases followed it | L2 | The case: the referral came after the suspects left. 2878 and GOV 196 cover the matrix and override, not the time limit or sector reporting |
| INV-P3 | Verify outside detective agencies are contracted with written limits (no pretexting, impersonation, call-detail records, bank or telecom data, or covert recording) and that their methods are checked on each report | L2 | Illegal data buying by private detectives is a known Indian risk; 3152 and 3167 cover selection, not methods. Propose the Legal flag |
| INV-P4 | Verify a written preservation hold is issued when a case opens, suspending overwrite or deletion of relevant CCTV, access logs, email and chat until the case closes | L2 | No xlsx task covers the hold itself; 2649 and 3120 cover retention and preservation of items already collected |
| INV-P5 | Verify investigation files and evidence hold no personal data beyond the case purpose, and are deleted or anonymised at the end of the retention period (DPDP) | L1 | 2648–2650 cover retention, not minimisation and deletion |
| INV-P6 | Verify an HNI household has a written routine for theft by staff: no detention, search or questioning by guards or family; prompt police complaint; CCTV and records preserved; staff searched only with consent | L1 | The commonest HNI investigation, and where families break the law. Propose the Legal flag (core-taught exception, C-03) |
| INV-P7 | Verify high-value household items (jewellery, watches, art, cash) are on an inventory with photographs, descriptions and serial numbers, kept off-site, so a loss can be proven and reported | L1 | A police complaint and an insurance claim need a description; 2890 records values only after the loss |

#### E. Cyber specialist review (D40)

- **INV, 7 IT/cyber-tagged tasks:** 2655 (due diligence on data-centre and cloud providers), 2735 (records and database checks), 2839 (national ballistics network), 2885 and 2896 (incident database), 2909 (liaison with cyber-forensics teams and ISACs), 2912 (chain of custody for seized servers, drives and logs).
- **INV, untagged tasks with cyber content (30):** 2733, 2734 (digital-examination coordination); 2820 (handling computers at a scene); 2843, 3124 (write-protecting and preserving recordings); 2902, 2905, 2907, 2910, 2913, 2915, 2916, 2917, 2919, 2920, 2921 (information compromise, payment fraud and breach notification); 2945 (browser hijacking); 2947 (IT, POS, ICS and access-control systems); 2987 (deep and dark web searches); 3122, 3123 (digital video evidence and its reliability); 3194 (secured electronic channels for operative reports); 3371 (spoofed access-control records); 3374 (secure communications devices); 3376, 3377 (data mining and analytics); 3379 (technical monitoring of an investigation); 3384, 3440 (social-media collection techniques and training); 3435 (computer forensics training).
- **Points for the specialist:** whether the TECH forensic rows move to INV (section C); 2987 (dark-web searches: approved tools and legal limits); 3371 (how to test card-record reliability before relying on it).

### METR · Items for the Catalogue Review List (D41)

Draft rows to add to `curriculum/Catalogue_Review_List.md` once METR is approved. Same section format. Nothing here appears in the lesson; the lesson quotes the xlsx unchanged.

---

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 3586 | METR | "CEO and board": name the Indian bodies (audit committee, Companies Act s.177; Risk Management Committee, SEBI LODR Reg 21) and, for HNI clients, the principal or family office |
| 3598 | METR | Breach-notification cost per record comes from US state-law studies; in India the drivers are DPDP intimation to each affected person, the Board's penalties and CERT-In reporting |
| 3599 | METR | Cyber-fraud liability: add the Indian anchors (DPDP penalties; RBI rules on customer liability in unauthorised electronic transactions, for banks) |
| 3640 | METR | "10-element" model lists only six elements; the full list is not in the catalogue (as PERS 566) |
| 3656 | METR | "Security MET criteria" is a named tool the catalogue does not explain; reword to the criteria themselves (cost to collect, risk of manipulation, return, how well it communicates) |
| 3651 | METR | "Within 24 hours or next business day" is a US norm; in India the test is the AMC contract's own SLA, often with longer spares lead times |
| 3685 | METR | Triple bottom line: the Indian anchor is SEBI's BRSR (top listed companies) |
| 3700 | METR | "Outward-facing training" is unclear: customer-facing staff, or training given to outsiders? |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 3571 | METR | In-house versus contracted guards: contract-labour law (CLRA 1970 and the OSH Code) on core activities and sham contracting; PSARA | Already L2 |
| 3594 | METR | Reporting an information compromise to the board: DPDP breach intimation, CERT-In 6-hour reporting and SEBI LODR disclosure run alongside | Already L2 |
| 3633 | METR | Leaving a matched site deliberately unprotected as a control group: duty of care and negligence if people are harmed there | Already L2 |
| 3663 | METR | Substance-policy metrics and EAP usage are health data: DPDP and confidentiality of counselling | L1 → L2 |
| 3687 | METR | Security or privacy compliance sold as a differentiator: misleading-claims risk (Consumer Protection Act 2019) and DPDP | Already L2 |

#### C. Misplaced and duplicate rows

- **Duplicates within METR:** 3703 ≈ 3662 (EP metrics); 3702 overlaps 3664 and 3670; 3583 ≈ 3597; 3592 ≈ 3593; 3621 ≈ 3627 ≈ 3628; 3658 ≈ 3670; 3659 ≈ 3660; 3696 ≈ 3699 ≈ 3700; 3612 ≈ 3618; 3608 overlaps 3609.
- **Duplicates with other categories:** 3667 = GRD 2271 (daily log review and corrective action); 3611 ≈ MGMT 3903 (IU objectives); 3595 ≈ MGMT 3883 (metric-driven briefings); 3604, 3605 ≈ MGMT 3742 (PDCA); 3609 overlaps INV 2911, 2922 and 3418; 3623 (ALE) overlaps the RISK risk-calculation rows.
- **Placement:** 3663 (substance-policy metrics) → PERS; 3661 (ethics messaging) → GOV 5.3; 3689 (VRIO for international expansion) → GOV 5.11 or MGMT; 3688 (what strategy to pursue) → MGMT; 3695 (the core functions of physical security) is not a metric → SITE or MGMT; 3603 and 3606 (exercise AARs) overlap CRIS and TEST.
- **Survey & assessment findings quality (3690–3695):** the wording reads as RAIVAN's own report method (C-08, C-09). Keep in METR as checks of the client's internal surveys, but say so in the text.
- **Investigations unit performance (3611–3620):** decide with INV and MGMT where unit metrics sit (the lesson keeps them in METR; 3618 is L3).
- **Accepted from TECH:** 1775 (motion sensors for energy saving) fits METR as a cost avoidance (with 3579, 3636).

#### D. Proposed new tasks

From METR. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| METR-P1 | Verify the client keeps one corrective-action register for audits, incidents, exercises and external reports, with an owner, a due date set by severity and closure only on evidence, and overdue items escalated | L1 | The case: audit findings reported, not closed. 3610 covers numbering only; 3608 and 3609 cover single sources |
| METR-P2 | Verify figures reported to leadership (incidents, uptime, response times, losses) can be traced to source logs on a recorded selection | L1 | Dashboards that nobody can reproduce; D23. No task checks the integrity of reported numbers |
| METR-P3 | Verify the board or its audit or risk committee has reviewed security risk at least yearly, including open Critical and High actions and accepted risks, and its minutes record the decisions | L2 | Companies Act s.177 and SEBI LODR Reg 21 (counsel to confirm). 3586 checks the dashboard is presented, not that the board acts on it |
| METR-P4 | Verify the principal or family office receives a short periodic security report: incidents, open actions, staff changes, and spend against budget | L2 | No METR task covers HNI reporting, half of RAIVAN's market (D13, CS-01) |
| METR-P5 | Verify a fall in reported incidents is checked against reporting activity (near-miss reports, patrol logs, staff surveys) before it is reported as an improvement | L2 | "Zero incidents" from under-reporting; 3656 names manipulation but not this test |
| METR-P6 | Verify repeat findings (the same finding in consecutive audits or incidents) are flagged and escalated one level above the action owner | L1 | C-10 teaches this for RAIVAN's tracker; no client-side task |

#### E. Cyber specialist review (D40)

- **METR, 4 IT/cyber-tagged tasks:** 3599 (cyber-fraud and breach liability), 3645 (enterprise loss-reporting database), 3692 (survey reports stored with incident data), 3698 (simulated phishing and drills).
- **METR, untagged tasks with cyber content (14):** 3557, 3558 (information-security maturity); 3591, 3592, 3593, 3595 (information-asset protection business case and metrics); 3594, 3646 (information-compromise impact); 3598 (ISS business case, per-record breach cost); 3647 (mean time to mitigate vulnerabilities); 3676 (mean time to detect and contain); 3677 (CSIRT performance metrics); 3678 (ISMS performance).
- **Points for the specialist:** whether 3645 and 3692 (databases) need the tag at all; whether CERT-In's 6-hour reporting should be a KPI beside 3676; Indian sources for the per-record breach cost in 3598.

### MGMT · Items for the Catalogue Review List (D41)

Draft rows to add to `curriculum/Catalogue_Review_List.md` once MGMT is approved. Same section format. Nothing here appears in the lesson; the lesson quotes the xlsx unchanged. Proposed-task labels (MGMT-P1…) are renumbered in the review pass.

---

#### A. India wording (task text that may be wrong or US-only)

| Task | Category | Issue |
|---|---|---|
| 3739 | MGMT | "Public law enforcement expects businesses to self-investigate" is US (DOJ cooperation) framing; Indian anchors are auditors' fraud reporting (Companies Act s.143(12)), SEBI LODR disclosure and SFIO |
| 3777, 3889 | MGMT | "Inspector general" is a US term; the Indian fit is an ombudsperson or the vigil mechanism (Companies Act s.177(9)–(10), SEBI LODR) |
| 3873 | MGMT | "The 11 management practices" is the old ISO 27002:2005 structure; ISO/IEC 27001:2022 uses four control themes (cyber specialist) |
| 3876 | MGMT | Cites s.177 only; add the internal financial controls reporting duties (s.134(5)(e), s.143(3)(i)) and CFO certification under SEBI LODR Reg 17(8) |
| 3921 | MGMT | "The Six Rules of Wise Procurement" points to a named list; the six are given inline, but the name should go |
| 3923, 3925 | MGMT | "Sole source, RFP or IFB" and "lowest-qualified-bid IFB" are US terms; Indian practice is single, limited or open tender and "L1" (GFR 2017 for public bodies; GeM where it applies) |
| 3924 | MGMT | "3–4 weeks" is a US rule of thumb; GFR 2017 sets minimum bid periods for public tenders; private clients need a RAIVAN benchmark |
| 3938 | MGMT | "The 13 standard headings" points to a list that is not in the catalogue |
| 3945, 3956, 3957 | MGMT | US fringe benefits (vacation, sick leave, group life and medical, vacation accrual); Indian terms are earned leave and holidays under the state Shops and Establishments Acts, ESI, EDLI, bonus and gratuity (3943 is already adapted) |
| 3947 | MGMT | Wage parity is a legal duty in India where contract workers do the same work as the principal employer's workers (Contract Labour Central Rules r.25(2)(v)(a)); "require" understates it (see also B) |
| 3949 | MGMT | "400 hours per week" threshold for a dedicated supervisor is a US benchmark; needs an Indian figure or a RAIVAN benchmark |
| 4023 | MGMT | CPWD specifications fit public works; private projects often use other formats. Add "or the client's specification format" |
| 4030 | MGMT | "Nine PMI knowledge areas" is out of date (ten since 2013; PMBOK 7 uses performance domains) |
| 4118 | MGMT | "PIO" means Public Information Officer under the RTI Act in India; use "designated spokesperson". "External Affairs Director" is a US title |
| 4132 | MGMT | "Postal inspection" is a US agency with no Indian client counterpart; drop or replace with local civic bodies |

#### B. Legal-flag additions

| Task | Category | Why | Level effect (D36) |
|---|---|---|---|
| 3860 | MGMT | Disciplinary, criminal or civil action for policy breaches: Standing Orders, IR Code 2020, natural justice | Already L2 |
| 3866 | MGMT | Legal enforcement strategy for IP and policy violations: counsel's reading of contract, IT Act and BNS routes | Already L2 |
| 3943 | MGMT | Statutory wage cost: Code on Wages 2019, EPF, ESI, Payment of Bonus and Gratuity (Code on Social Security 2020) | Already L2 |
| 3947 | MGMT | Contract-labour wage parity rule (Contract Labour Central Rules r.25; OSH Code) | Already L2 |
| 3949 | MGMT | Principal-employer liability under the Contract Labour Act 1970 and the OSH Code 2020 | Already L2 |
| 4136 | MGMT | Investigations abroad: foreign law on private investigation, data transfer and evidence | Already L3 |
| 4138 | MGMT | Gifts to police and public officials: PC Act 1988 (giving a bribe is an offence since 2018) | L1 → L2 |

#### C. Misplaced and duplicate rows

- **Investigation management:** 3707–3714 (investigation budgets), 3731–3740 (investigation lessons and capability), 3763–3767 and 3779 (investigator ethics), 3960–3982 (investigation vendor selection), 4129, 4136, 4139–4141 (rare cases, investigations abroad, joint task forces, trafficking) fit INV or need a decision that investigation-unit management stays in MGMT 5.8.
- **Other categories:** 4037 (bollards), 4038 (property upkeep), 4039 (crime hotspots), 4040 (parking) → SITE; 4041 (access-point throughput) and 4097 (balance access points) → ACC; 4099 and 4144 (workplace-violence programme) → PERS or CRIS; 4103 and 4150 (EP manager duties and EP operating model) → EXEC; 4147 (regional suppliers' raw-material quality) → GOV 5.2 or RISK.
- **Duplicates within MGMT:** PDCA appears seven times (3717, 3718, 3720, 3721, 3729, 3742, 4090); 3742 ≈ 3875; 3844 ≈ 3845 ≈ 3874; 3839 ≈ 3847 ≈ 3882; 3802 ≈ 3823; 3716 ≈ 3934 ≈ 4007; 4105 ≈ 4106 ≈ 4133; 4124 ≈ 4125 ≈ 4127 ≈ 4137; 3877 ≈ 4098 ≈ 4120; 3720 ≈ 3721.
- **Duplicates with other categories:** 3937 ≈ GOV 29 (solicitation summary); 3994 ≈ GOV 24; 3988 ≈ GOV 23; 3992 and 3993 ≈ GOV 30 and 36; 3979 ≈ GOV 50; 3932 ≈ TECH 1723 (lock-in); 3797 ≈ GOV 105; 3809 ≈ GOV 106 and 107; 3901 ≈ GOV 120 (charter); 3824 and 3825 ≈ RISK 5.1 asset identification; 4145 ≈ TEST 3552 (Check phase).

#### D. Proposed new tasks

From MGMT. Not in the checklist until approved, worded and numbered.

| # | Proposed task | Level | Why |
|---|---|---|---|
| MGMT-P1 | Verify that any cut to a security or safety control (post, contract, system, staff or training) is approved in writing by the asset owner on a risk paper before it takes effect | L2 | The case (Bhopal): cost cuts removed layers with no risk decision; 3706 and 4086 cover spending, not cuts |
| MGMT-P2 | Verify the findings of past external and internal security audits are tracked on a register with owners and dates, and closed with evidence | L1 | The case: a parent-company survey found hazards that were not all fixed; METR tracks the numbers, but no MGMT task checks old audits are closed |
| MGMT-P3 | Verify the security head has direct access to the MD, the family head or the board's risk or audit committee, and meets them at least once a year without the reporting manager | L2 | 3803 checks the hierarchy, not access; the Indian pattern is security under Admin or Facilities |
| MGMT-P4 | Verify security is consulted on, and signs off, guard and security-system purchases before Purchase awards them on price | L2 | Common Indian gap: Purchase buys on the lowest rate with no security input; 3921 sets rules but not the sign-off |
| MGMT-P5 | Verify a family office or promoter group runs one security programme across homes, offices, factories and family members, with one accountable head | L2 | Indian HNI and promoter structures; 4072 covers business units, not family assets |
| MGMT-P6 | Verify the guard agency's statutory payments (EPF, ESI challans, wage register) are checked by the client every month before invoices are paid | L1 | 3943 checks the bid; nothing checks payment during the contract; principal-employer liability |

#### E. Cyber specialist review (D40)

- **MGMT:** the 10 IT/cyber-tagged tasks (3735, 3797, 3798, 3841, 3970, 4000, 4012, 4031, 4063, 4098), plus untagged tasks with cyber content: 3738 (computer forensic capability), 3741–3744 (ISMS cycle and remediation), 3791 (AI decision tools), 3822 (logical operating environment), 3844–3846 and 3874 (CISO and board oversight), 3869–3871, 3873, 3875, 3876 (IT controls), 3877–3881 (convergence), 3928 (CERT-In empanelled audits), 4142 (CERT-In, NCIIPC, sectoral CSIRTs).
- **Tag looks wrong:** 3970 (vendor liaison network), 4012 (CPTED-based design), 4031 (scheduling software) are not cyber tasks; 4063 is marginal. Settle the tag with the specialist.
