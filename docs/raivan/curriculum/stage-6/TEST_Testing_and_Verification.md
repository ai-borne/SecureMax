# TEST · Testing & Verification

**Stage 6 Assure · All levels · 150 min**
*Why 150: testing turns a RAIVAN finding from opinion into proof, and red-team work is a premium service clients buy on its own. Not 180, because C-06 already teaches on-site testing and TECH the system checks; red-team depth goes to the L3 specialist case study (D34).*
Status: ✅ Approved 2 Dec 2026. *Case facts fact-checked 2 Dec 2026 (D22, D35). Legal content: stage legal review (D18), cleared 6 Dec 2026. Legal flag: 14. IT/cyber tag: 5 (D40).*

---

## 1. Why it matters

**Delhi High Court, New Delhi, 7 September 2011.**
- On a busy hearing morning, a bomb in a briefcase went off near Gate 5, where visitors queued for entry passes.
- More than a dozen people were killed and dozens injured.
- It was not the first warning. On 25 May 2011, a small bomb had gone off in the court's car park. Nobody was hurt.
- After the second blast, reports said the gates still had no CCTV, more than three months after the first. A camera project had been stuck in tenders for about three years.
- Visitors queued in the open at the pass counter by the gate.
- The NIA took over the investigation.

**The lesson.** The first blast was a free test result. What followed it was never proved:
- a warning event handled as an incident, not as a test of the defences
- measures discussed, but nobody verified them in place and working
- the gate never re-tested against the threat the May blast had shown
- the queue outside screening was a crowd target, never tested as one

**For the auditor.** A finding closes when a retest passes, not when someone says the work is done. The client's last incident, last drill and last audit are free test results: check what was fixed, then test it again.

## 2. Key concepts

### What TEST covers
- **C-03** taught the law that limits testing: no authorisation, no test; no trespass (BNS s.329); no posing as police or officials (BNS s.204). **C-04:** scope changes by signed addendum. **C-06:** how to test on site and time a response.
- **TECH** set what each system must do. **CRIS** sets the plans that drills test. **TEST proves that they work,** today, against the threat.
- **Two jobs:**
  - audit the client's own testing: acceptance, routine tests, drills, audits
  - run RAIVAN's own tests: functional, performance and red team, under written authorisation
- **Every test** is coordinated with the client contact and stopped at once if anyone's safety is at risk (C-06).

| # | Sub-category | Tasks | Key tasks |
|---|---|---|---|
| 5.1 | Acceptance, commissioning & reliability testing | 7 | 7 |
| 5.2 | Alarm, access & door-hardware functional tests | 14 | 14 |
| 5.3 | BCM & exercise programme design | 11 | 11 |
| 5.4 | Camera, video & lighting performance tests | 5 | 5 |
| 5.5 | Compliance, policy & security audits | 18 | 15 |
| 5.6 | Cyber & ISS testing | 3 | 3 |
| 5.7 | Emergency drills & live response exercises | 13 | 13 |
| 5.8 | Hardware, barrier & structural rating verification | 8 | 8 |
| 5.9 | Investigation & business-record verification | 2 | 2 |
| 5.10 | Red teaming & adversary simulation | 18 | 18 |
| 5.11 | Sensor, perimeter & detection performance tests | 6 | 6 |
| 5.12 | Survey, programme & system-effectiveness verification | 7 | 7 |
| | **Total** | **112** | **109** |

### Acceptance, commissioning & reliability testing
- **Acceptance is the client's last free fix.** After it, every fault is a new bill.
- **FAT** at the factory on a full mock-up. **SAT** on site, every point, not a sample.
- **Test the hard cases:** a camera facing the rising sun, headlights at the gate at night, a housing opened (tamper alarm).
- **Calibration certificates** from the contractor before SAT.
- **Reliability run:** 24/7 in two 15-day phases; a failure restarts the phase. Then 30 days live before final acceptance.
- **Breach simulation** stresses the whole system to the threat, not just each device (L2).
- **Evidence:** signed SAT sheets. "Handed over" with no SAT record is a finding.

### Alarm, access & door-hardware functional tests
- **Every alarm, door and duress button** is tested on a schedule (monthly or quarterly) and after every repair.
- **Silent test alarms at random,** timed against the SOC log (C-06). An announced test measures nothing.
- **Subsystems:** a door alarm must call up its camera preset (TECH 5.1).
- **Life safety first:** electric locks and delayed-egress doors release on fire alarm *and* on power loss. Test both (NBC 2016 Part 4).
- **Small checks:** door contacts, REX, sensor self-tests and EOL loops; critical alarms delivered with no data lost.
- **Server-room entry attempts (3464)** are covert entry: L3, under the red-team rules in 5.10.

### BCM & exercise programme design
- **CRIS writes the plans; TEST proves them.**
- **A programme,** not a one-off: approved by top management, scheduled, and re-run after major change.
- **Three types:** tabletop (talk it through), functional (one part, e.g. the comms loop or EOC activation), full-scale (everyone, real time).
- **Before it starts:** measurable objectives, trained controllers and evaluators, and a way to halt it for a real emergency.
- **Worst case:** power and phones down in monsoon rain, the CMT head absent. Alternates play.
- **Play the written plan only.** An improvised fix in the exercise hides a gap in the plan.
- **Lessons go back into the BCP,** with an owner and a date.

### Camera, video & lighting performance tests
- **Measure; do not eyeball.**
- **Light:** a light meter on a grid, at commissioning and every year, against the level each area needs.
- **Resolution:** test targets at the far edge of the view. A crawling person at the far edge must be seen.
- **Speed:** alarm reported in under a second; camera switching latency; recorder write speed.
- **Test at night,** under the lighting actually in use (C-06, TECH 1800).

### Compliance, policy & security audits
- **Policy says one thing; the floor does another.** Random audits find the gap.
- **Audit against the client's own rules:** information protection, trade secrets, privacy (DPDP), vendor QA.
- **Outsourced providers:** their sites audited before the contract and periodically.
- **Independent audits:** technical controls and management processes at least yearly; ISMS internal and third-party audits.
- **Companies Act IFC:** IT controls tested quarterly (GOV 5.9).
- **After an incident:** audit every response and every gap it showed.
- **Contract guards:** unannounced inspections, day and night (C-05).
- **India:** CISF's consultancy wing audits industrial sites. Benchmark against its practice where relevant.

### Cyber & ISS testing
- **Specialist area (D40, D42).** The cyber specialist runs the tests. L1 and L2 check that testing happens and its findings are closed.
- **Security systems are targets:** cameras, panels and PACS tested for network compromise.
- **Management ISS assessment:** interviews, baseline documents, compliance audits (L2).
- **ISS risk assessment** against PCI DSS, ISO 27001 and DPDP, as they apply.
- **Penetration tests and scans** sit in 5.10 (3512, 3513): L3.

### Emergency drills & live response exercises
- **Make the drill real enough to fail.** Block an exit; run until every head is counted.
- **Bomb-threat drills** use the real standoff distances in the plan.
- **Mass notification** is tested when the building is full, so staff learn the signal.
- **Tell the local police, fire and ambulance services** the date, time and scope, even if they do not take part. A drill mistaken for a real attack is its own emergency.
- **Joint drills** with police, fire and ambulance for an armed attack. Tabletops with the threat-management team.
- **HNI homes:** evacuation and shelter-in-place once a year, household staff included; lobby lockdown with reception and guards; the police speed-dial tested.
- **Simulated force:** role-players, controlled and safe conditions.
- **After-action review** changes the training. Phishing simulations (3522) go to the cyber specialist.

### Hardware, barrier & structural rating verification
- **Ratings are proved by test certificates,** not brochures.
- **Match the certificate to what is fitted:** same model, same frame, same fixing (GOV 260).
- **Vehicle barriers:** crash rating. **Safes:** burglary and fire grades. **Glazing:** blast rating.
- **Doors and locks** against prying, cutting and heat; fences by pull test.
- **Wall and roof attack tests** are destructive: an engineer's job, with the owner's written consent (L2).
- **Fire-alarm testing:** in India, NBC 2016 Part 4 and IS 2189 (GOV 262).

### Investigation & business-record verification
- **Two investigation methods filed here.** Investigation itself is L3 (INV).
- **Informant information:** tested for consistency and contradiction before anyone acts on it (L3).
- **Records:** test accuracy, timeliness and completeness, as an auditor tests accounts. A month of visitor entries in one hand and one pen, with no corrections, was written at the end of the shift.

### Red teaming & adversary simulation
- **A controlled attack** by a team playing a real adversary, to prove what gets through. **L3 specialist work** (D36).
- **Threat profile first:** plan from the adversaries who realistically face this client (RISK), not a film plot.
- **Written authorisation (C-03)** before any test, signed by someone with authority over the site: scope, dates, named testers, methods, exclusions, stop conditions. Each tester carries it. Any change by signed addendum (C-04).
- **Hard limits, every test:**
  - no weapons (D19), no force, no damage beyond the agreed limits
  - never pose as police, government or any official (BNS s.204); use a neutral cover, such as a courier or vendor
  - no access to networks or accounts outside the authorisation (IT Act ss.43, 66)
  - challenged: stop, identify, show the authorisation, call the client contact
- **Who knows:** a small named group at the client. Decide with the client whether the police are told (C-03).
- **The tests:** covert entry end to end; pretext visits, calls and fake vendors; what an insider could reach; hostile surveillance of the principal's routine (Legal flag); combined physical and cyber (cyber specialist, D42).
- **Unannounced drills** belong here too, with safety controls first.
- **Results to the client alone:** evidence, severity, fixes, then a retest. Staff who fail are named by role (D25) and trained, not paraded.

### Sensor, perimeter & detection performance tests
- **Probability of detection is measured,** with calibrated instruments, not assumed.
- **Walk-test every sensor** at walking, running and crawling speeds across the full zone (TECH 1766).
- **Microwave:** the standard sphere test. **Infrared:** optics attenuation.
- **Balance:** enough sensitivity to catch the crawler, not so much that guards learn to ignore alarms; every alarm verified (TECH 1467).
- **Design review:** detection and delay balanced on every entry path. The weakest path decides.
- **Survey coverage** checked against deter, detect, delay, deny and respond (C-05).

### Survey, programme & system-effectiveness verification
- **Plan, Do, Check, Act: TEST is the Check.** Measures are tested against what they were designed to do.
- **Choose the survey method** (outside-in, inside-out, by discipline, SWOT; C-05).
- **Coordinate every test** with the owner, the manager and outside agencies.
- **Repeat** surveys and vulnerability assessments on a cycle and after change. An independent evaluation every year.
- **Real-world effectiveness:** watch incidents and near misses against the controls meant to stop them (METR).

## 3. SF bridge

| You know | At the client |
|---|---|
| Rehearsals and the full dress rehearsal | FAT, SAT and the 30-day live trial before acceptance |
| Zeroing and test-firing before deployment | Calibration certificates and point-by-point tests before handover |
| Stand-to and crash-out drills | Random silent test alarms, timed against the SOC log |
| OPFOR in a training exercise | The red team, playing a real adversary from a threat profile |
| Exercise control, umpires and the safety officer | Controllers, evaluators, safety controls and a halt protocol |
| Rules of engagement and the op order | Written authorisation, scope and stop conditions (C-03) |
| Target recce | The hostile-surveillance exercise on the principal's routine |
| The post-op debrief | After-action review; client debrief; retest after the fix |

**What to unlearn: "The mission is to get in."** In the unit, the red force wins by succeeding, by whatever works. At RAIVAN the mission is to prove the gap, safely and lawfully, and to stop at the agreed line. A guard who challenges you and holds you is a pass for the client and a good result for the audit. No weapon, no force, no police cover, and no humiliating the staff you beat. And one pass is not assurance: test again after every change.

## 4. What good looks like, and common failures

| Good | Failure |
|---|---|
| Signed SAT sheets for every point; 30-day live trial before final acceptance | "Handed over" on the integrator's word; no SAT record |
| Silent test alarms at random, timed against the SOC log | Alarm test announced a day ahead; guards waiting at the panel |
| Electric locks tested to release on fire alarm and on power loss, after every change | Maglocks never tested; staff trapped in a power cut |
| Evacuation drill with a blocked exit, run until every head is counted | Drill on a Saturday with half the staff; headcount skipped |
| Exercise findings logged, owned and fed back into the BCP | The same gap found in three drills in a row |
| Red-team authorisation signed and carried; police decision recorded | "The MD said OK on the phone" (C-03) |
| Pretext tester uses a courier or vendor cover | Tester says he is from the police station or the municipality |
| Finding closed only when the retest passes | Finding closed on an email saying "done" (the case) |

## 5. Audit checklist (task numbers and wording from the xlsx)

- **Level** = the lowest level that must be able to do the task (D36). **"Legal" in the Flag column** = this task touches the law. On a real job, check with counsel before you do it.
- At least 15 key tasks per sub-category, or all of them where there are 15 or fewer. Every task stays in the product (D17).
- **Red-team and covert tasks (5.10, and 3464):** L3 specialist work, only under signed written authorisation (C-03), with no weapons (D19) and never posing as police or officials. 4183 (pretext tests) is L3 too: C-03 teaches every level the limits, but running the test is red-team work (D43).
- **Cyber tests (3511, 3512, 3513, 3522, 4186):** run by the cyber specialist (D40, D42). L1 and L2 check the report and that its findings are closed.

### 5.1 Acceptance, commissioning & reliability testing (7 of 7)

| # | Task | Level | Flag |
|---|---|---|---|
| 3455 | Verify factory acceptance testing (FAT) with mock-up of full system, sensors, cameras, monitors and NVR | L1 |  |
| 3456 | Obtain contractor written certification of calibration before site acceptance testing | L1 |  |
| 3457 | Execute 100% point-by-point site acceptance test (SAT) | L1 |  |
| 3458 | Verify camera sun-aim below horizon, headlight blooming and enclosure tamper alarms in SAT | L1 |  |
| 3459 | Run 24/7 reliability testing in two consecutive 15-day phases with restart on failure | L1 |  |
| 3460 | Enforce a 30-day monitoring trial under live operations before final acceptance | L2 |  |
| 3461 | Perform formal acceptance testing that stresses integrated systems to threat limits with breach simulations | L2 |  |

### 5.2 Alarm, access & door-hardware functional tests (14 of 14)

| # | Task | Level | Flag |
|---|---|---|---|
| 3462 | Test shipping and receiving controls by observing shipments against invoices, e-way bills, delivery challans or GRNs | L1 |  |
| 3463 | Test intrusion alarm response: activate alarm and evaluate monitoring, officer and occupant reaction | L1 |  |
| 3464 | Test server room access by attempting unauthorised entry in working and non-working hours | L3 | Legal |
| 3466 | Verify alarm and response drills for guard force response (silent duress trigger) | L1 |  |
| 3467 | Run random silent test alarms and measure officer transmission and response times against the SOC log | L1 |  |
| 3468 | Conduct monthly or quarterly operational tests (e.g. trigger alarm by opening a door) | L1 |  |
| 3469 | Conduct post-maintenance operational checks after every repair or preventive maintenance | L1 |  |
| 3470 | Conduct subsystem tests (e.g. alarm call-up triggering video presets) | L1 |  |
| 3471 | Verify automated self-tests of sensors and EOL loops run at random | L1 |  |
| 3472 | Verify high-rise delayed-egress and stair lock release by fire-alarm and power-loss test | L1 |  |
| 3473 | Verify electronic door hardware for failsafe operation on power loss and fire alarm | L1 |  |
| 3474 | Verify contact (door position) and REX function | L1 |  |
| 3475 | Verify delayed-egress release on fire alarm and power loss | L1 |  |
| 3476 | Verify alarm communication and display (AC&D) verified delivery of critical alarms with zero data loss | L1 |  |

### 5.3 BCM & exercise programme design (11 of 11)

| # | Task | Level | Flag |
|---|---|---|---|
| 3477 | Validate response policies, command succession lists and tactical procedures through tabletop, functional and full-scale exercises | L2 |  |
| 3478 | Verify the BCM exercise programme has a top-management-approved schedule at planned intervals and after major change | L1 |  |
| 3479 | Verify each exercise has defined, measurable objectives and does not cause operational disruption or safety hazard | L2 |  |
| 3480 | Conduct post-exercise reviews against objectives and document lessons learned | L2 |  |
| 3481 | Train controllers and evaluators before exercises | L2 |  |
| 3482 | Design worst-case exercise scenarios (e.g., power and communications loss in bad weather) | L2 |  |
| 3483 | Test individual plan components (communication loops, EOC activation) in focused exercises | L1 |  |
| 3484 | Verify exercise simulations strictly reflect the written EOP with no undocumented procedures | L1 |  |
| 3485 | Verify a protocol exists to halt an exercise immediately if a real-world emergency occurs | L1 |  |
| 3486 | Involve alternate CMT decision-makers and practise alternate exits and routes in exercises | L2 |  |
| 3487 | Verify findings from exercises and actual incidents are integrated back into the BCP | L1 |  |

### 5.4 Camera, video & lighting performance tests (5 of 5)

| # | Task | Level | Flag |
|---|---|---|---|
| 3488 | Test exterior lighting levels on a grid with a light meter at commissioning and annually | L1 |  |
| 3489 | Test camera far-field resolution using test targets (30 cm circle, square, triangle; black and white contrast) | L1 |  |
| 3490 | Verify cameras classify a crawling person at the far edge of the zone (analogue: about 20 TV lines per metre; IP: the pixel density in the IEC 62676-4 bands) | L1 |  |
| 3491 | Test alarm reporting speed (under 1 second), camera switching latency and hard-drive write speed | L1 |  |
| 3492 | Measure illuminance against recommended levels per area (perimeter, walkways, entrances, parking, loading docks, gatehouse, control room, bank lobby/teller/ATM) | L1 |  |

### 5.5 Compliance, policy & security audits (15 of 18)

| # | Task | Level | Flag |
|---|---|---|---|
| 3493 | Conduct random audits to verify compliance with the IAP policy | L1 |  |
| 3494 | Conduct random security audits of employee adherence to trade-secret policies | L1 |  |
| 3495 | Conduct regular privacy programme audits to confirm privacy policies are implemented | L2 |  |
| 3497 | Audit whether the organisation's operating policy and actual work practices match, where routine auditing is impossible | L1 |  |
| 3500 | Conduct on-site physical and logical security audits of outsourcing provider facilities before contract signing and periodically | L2 |  |
| 3501 | Conduct independent comprehensive audits of technical controls and management processes at least annually | L2 |  |
| 3502 | Engage independent third-party security auditors to assess and certify security programmes biennially or as the regulator requires (CERT-In empanelled auditors; RBI, SEBI and IRDAI audit directions) | L2 |  |
| 3503 | Conduct regular internal audits and independent third-party ISMS assessments | L2 |  |
| 3504 | Verify ISMS controls are audited for operating effectiveness and results fed back to management | L1 |  |
| 3505 | Implement continuous monitoring and quarterly testing of IT controls for Companies Act internal financial controls | L2 |  |
| 3506 | Conduct periodic compliance audits: expense account reviews, surprise inventory counts, internal and physical security reviews | L1 |  |
| 3507 | Conduct post-incident audit of all responses and vulnerabilities | L2 |  |
| 3508 | Conduct annual WVPI programme audit of physical and electronic safeguards | L2 |  |
| 3510 | Conduct unannounced joint and independent site inspections of contract operations on day and night shifts | L1 |  |
| 4180 | Benchmark industrial clients' security against CISF consultancy audit practice where relevant | L2 |  |

### 5.6 Cyber & ISS testing (3 of 3)

| # | Task | Level | Flag |
|---|---|---|---|
| 3511 | Conduct periodic testing of physical security systems for network compromise | L3 | Legal |
| 3514 | Conduct management ISS assessment through structured interviews, baseline document review and formal compliance audits | L2 |  |
| 3515 | Conduct ISS risk and vulnerability assessment against PCI DSS, ISO 27001 and DPDP requirements as applicable | L2 |  |

### 5.7 Emergency drills & live response exercises (13 of 13)

| # | Task | Level | Flag |
|---|---|---|---|
| 3516 | Verify evacuation drills are realistic (blocked exits, practice to alternates) and continue until full accountability headcount is complete | L1 |  |
| 3517 | Verify bomb threat and HAZMAT drills practise the actual extended standoff distances defined in plans | L1 |  |
| 3518 | Test mass notification systems periodically when the facility is occupied to confirm employees recognise signals | L1 |  |
| 3520 | Control and monitor simulated use of force by armed personnel or role-players under non-hazardous conditions | L2 | Legal |
| 3521 | Notify the local police station, fire station and 108 ambulance service of drill date, time and scope even if they do not participate, and tell 112 (ERSS) not to dispatch for a drill | L1 |  |
| 3522 | Run simulated phishing exercises (with the cyber specialist, under written client authorisation) and physical egress drills | L3 | Legal |
| 3523 | Run safe, realistic scenario drills during shifts to test individual and team response | L1 |  |
| 3524 | Conduct after-action reviews of real and drilled responses and adjust training to correct deficiencies | L2 |  |
| 3525 | Conduct joint armed-attack drills with police, fire and ambulance services | L2 |  |
| 3526 | Conduct lobby lock-down drills with receptionists and guards | L1 |  |
| 3527 | Conduct annual evacuation and shelter-in-place drills for residents and household staff | L1 |  |
| 3528 | Conduct table-top armed-attack exercises with the TMT and security | L2 |  |
| 3529 | Test emergency speed-dial to 112 (ERSS) and the police station's direct number for operability | L1 |  |

### 5.8 Hardware, barrier & structural rating verification (8 of 8)

| # | Task | Level | Flag |
|---|---|---|---|
| 3530 | Test stud walls and metal-deck roofs for hand-tool attack resistance | L2 | Legal |
| 3531 | Test concrete wall penetration delay | L2 | Legal |
| 3532 | Verify door, lock and frame assemblies against prying, cutting and thermal tests | L1 |  |
| 3533 | Verify vehicle barrier crash ratings against IWA 14-1 (international) and, where cited, DoS, ASTM F2656 or PAS 68 ratings (India has no national crash standard) | L1 |  |
| 3534 | Verify safe and container ratings through EN 1143-1 burglary and EN 1047 / EN 15659 fire testing (UL as reference) | L1 |  |
| 3535 | Verify window and glazing performance under blast overpressure (ISO 16933 or EN 13541) | L1 |  |
| 3536 | Verify fence fabric and post rigidity limits by pull tests | L1 |  |
| 3537 | Verify fire-alarm and smoke alarm inspection and testing to NBC 2016 Part 4, IS 2189 and state fire-service rules | L1 |  |

### 5.9 Investigation & business-record verification (2 of 2)

| # | Task | Level | Flag |
|---|---|---|---|
| 3538 | Verify the reliability of informant information through consistency and contradiction tests | L3 |  |
| 3539 | Run frequent verification tests on business records (accuracy, timeliness, completeness), as in financial auditing | L1 |  |

### 5.10 Red teaming & adversary simulation (18 of 18)

| # | Task | Level | Flag |
|---|---|---|---|
| 3465 | Test general facility access by attempting unauthorised entry in working and non-working hours, recording challenges | L3 | Legal |
| 3512 | Verify a target's cyber resilience by penetration testing and network vulnerability assessment | L3 | Legal |
| 3513 | Conduct ISS risk and vulnerability assessment by vulnerability scanning, penetration testing and configuration reviews | L3 | Legal |
| 3519 | Conduct unannounced drills, subject to safety controls, to evaluate readiness | L2 | Legal |
| 3541 | Test sensors against bypass, path exploitation and spoofing | L3 |  |
| 3546 | Test whether layered defence is effective, requiring adversary to defeat each layer in sequence | L2 |  |
| 3548 | Test whether security controls can be easily replicated or bypassed by adversaries, eroding any protection advantage | L2 |  |
| 4181 | Plan each red-team exercise from a threat profile of the adversaries realistically facing the client | L3 |  |
| 4182 | Run an authorised end-to-end covert entry exercise against perimeter, building and sensitive rooms, within agreed scope and rules of engagement | L3 |  |
| 4183 | Test reception, staff and household staff against pretext visits, calls and fake vendors, without impersonating police or officials | L3 | Legal |
| 4184 | Test what an insider could reach beyond their role: keys, credentials, records and restricted areas | L3 |  |
| 4185 | Conduct a hostile-surveillance exercise on the principal's routine to show what a watcher could learn | L3 | Legal |
| 4186 | Run a combined physical and cyber exercise: physical access used to reach networks, devices or control rooms | L3 |  |
| 4187 | Debrief findings to the client alone, with evidence, severity and fixes, and retest after corrective action | L2 |  |
| 4245 | Obtain signed red-team authorisation and rules of engagement before any covert, pretext or insider test: scope, dates, named testers, methods, exclusions, stop conditions, the police-notification decision and a 24-hour client contact; each tester carries a copy | L2 | Legal |
| 4246 | Verify testers carry no weapons, use no force, cause no damage beyond agreed limits, and on challenge stop, identify and call the client contact | L1 |  |
| 4247 | Verify red-team evidence (photos, recordings, captured credentials or documents) is logged, held securely and returned or destroyed after the debrief, with no third-party personal data kept | L2 | Legal |
| 4248 | Verify staff caught out by a test are not disciplined on the test alone; results go to training and are reported by role | L2 |  |

### 5.11 Sensor, perimeter & detection performance tests (6 of 6)

| # | Task | Level | Flag |
|---|---|---|---|
| 3540 | Test performance of perimeter and sensors (probability of detection) with calibrated instruments | L2 |  |
| 3542 | Walk-test all sensors at walking, running and crawling speeds across the full zone | L1 |  |
| 3543 | Test microwave sensors with a standard aluminium sphere and IR optics attenuation | L1 |  |
| 3544 | Verify detection sensitivity is balanced against false positives and is supported by verification | L2 |  |
| 3545 | Test survey coverage of physical security measures against deter, detect, delay, deny and respond functions | L1 |  |
| 3547 | Verify design-level performance (balanced delay and detection across all entry paths) by design review | L2 |  |

### 5.12 Survey, programme & system-effectiveness verification (7 of 7)

| # | Task | Level | Flag |
|---|---|---|---|
| 3549 | Coordinate all survey tests with building owner, manager and outside agencies | L1 |  |
| 3550 | Commission annual independent evaluation audits of vulnerability analysis and system effectiveness | L2 |  |
| 3551 | Verify security surveys and vulnerability assessments are repeated periodically | L1 |  |
| 3552 | Verify security measures are tested against the design objectives under the Check phase of PDCA | L1 |  |
| 3553 | Select survey methodology: outside-inward adversary, inside-outward defender, functional discipline, or SWOT | L2 |  |
| 3554 | Evaluate real-world effectiveness of existing security controls through risk monitoring | L2 |  |
| 4249 | Verify a test register for every critical control (alarms, doors, cameras, generator, drills): owner, frequency, last result and open failures | L1 |  |
**Full list: trainee xlsx, filter Lesson ID = TEST** (112 tasks; the 3 not shown above are Quiz weight "Supporting").

## 6. Quiz questions

1. **The integrator says the new CCTV "was commissioned last month" and asks for final payment. What do you check?** Answer: signed SAT sheets for every point, the contractor's calibration certificates, and the results of the reliability run and the 30-day live trial. No records, no acceptance.
2. **The guard supervisor asks when the alarm test will be, "so the men are ready". What do you do?**
   - a) Tell him, so the test is safe
   - b) Agree the test with the client contact only; run a silent test at random and time it against the SOC log ✅
   - c) Skip the test and record the agency's stated response time
3. **During an authorised covert entry, a guard challenges you and holds you at the gate. What do you do?** Answer: stop, identify yourself, show the authorisation and ask him to call the named client contact. Record a pass for the guard. Never argue, resist or run.
4. **The evacuation drill used only the main stairs and ended when the floor wardens said "all out". What is wrong?** Answer: it was not realistic. Block an exit so people use the alternates, and keep going until a full headcount is complete.
5. **Scenario: an HNI client wants his household staff "tested for loyalty" this weekend, and says the paperwork can follow. What do you do?** Answer: no test without signed written authorisation (scope, dates, names, methods, stop conditions). Plan from a threat profile; pretexts use a neutral cover only; an L3 specialist runs it; results go to the client alone, by role, for training, not punishment.
6. **Last year's audit found the loading-dock door alarm faulty. The client shows the repair invoice. Is the finding closed?** Answer: not yet. Open the door: the alarm must reach the SOC and call up the camera. The finding closes when the retest passes.

---

*Notes for the reviews:*
- *Legal review (D18): tasks 4183 (pretext tests on staff) and 4185 (hostile-surveillance exercise on the principal) carry the Legal flag. Both are L3 (D43). The review list proposes the flag for the other covert-entry, insider and cyber tests.*
- *Cyber review (D40): the 5 IT/cyber-tagged tasks (3511, 3512, 3513, 3515, 3522), plus the untagged tasks with cyber content listed in section E of the Catalogue Review List.*
- *Red-team methods stay in the product (D17). The risk is managed by vetting buyers (§8).*
- *Wording, Legal-flag, placement and new-task items found while drafting are on the Catalogue Review List (D41). The xlsx wording is quoted unchanged here.*
