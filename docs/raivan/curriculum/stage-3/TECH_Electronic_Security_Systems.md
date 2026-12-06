# TECH · Electronic Security Systems

**Stage 3 Plan · All levels · 180 min**
*Why 180: cameras, alarms and access control are where clients spend most, and where audits find most (CS-01: two cameras offline for six weeks, a zone bypassed for months). Not more, because C-06 already teaches testing on site, and the cyber depth goes to the specialist (D40).*
Status: ✅ Approved 1 Dec 2026. *Case facts fact-checked 2 Dec 2026 (D22, D35). Legal content: stage legal review (D18). 2 TECH tasks carry the Legal flag; 131 are tagged IT/cyber (cyber specialist review, D40).*

---

## 1. Why it matters

**Jangpura, New Delhi, September 2023.**
- A jewellery showroom in Bhogal, Jangpura, closed for its weekly holiday on a Monday.
- Over the closure, a burglar reportedly came in over the roof and cut a hole through the strongroom wall.
- Gold and diamond jewellery reportedly worth ₹20–25 crore was taken.
- Reports said the CCTV had been tampered with.
- The loss was found only when the owner opened the shop on Tuesday morning.
- Police later arrested suspects in Chhattisgarh and recovered about 18 kg of gold and diamonds.

**The lesson.** Nobody was overpowered. The electronics failed in silence. As reported, nothing warned anyone before the loss was found, which points to:
- no detection on the strongroom walls or roof, only inside
- cameras disabled, and no tamper or video-loss alert reached anyone
- no off-site monitoring that would have called someone on the closed day
- the weekly holiday was the longest unwatched window, and it was public knowledge

**For the auditor.** The same gaps sit in an HNI home: the NVR in the study, two cameras dead for weeks, a door zone bypassed "for the renovation" (CS-01). Fitted is not working. Test it.

## 2. Key concepts

### What TECH covers
- **C-06** taught how to test on site: CCTV at night, a timed alarm response, the NVR. **C-03** taught BSA s.63, CERT-In and DPDP. **INFO** covered schematics, disk disposal and cyber-physical exposure.
- **ACC** audits access *procedures* (visitors, keys, passes). **TECH audits the systems:** cameras, sensors, PACS hardware, monitoring, power, networks and maintenance.
- **Detect, assess, respond.** A system counts only if it detects early, someone sees and judges the alarm, and the response arrives before the adversary finishes.
- **Cyber depth (D40).** L1 and L2 check that a cyber control exists and is evidenced. A named cyber specialist judges its strength.

| # | Sub-category | Tasks | Key tasks |
|---|---|---|---|
| 5.1 | Alarm monitoring, transmission & control room (SOC) | 34 | 15 |
| 5.2 | CCTV design & camera specification | 30 | 15 |
| 5.3 | Digital evidence, device handling & TSCM | 24 | 15 |
| 5.4 | IT/cyber — Authentication, credentials & encryption | 40 | 15 |
| 5.5 | IT/cyber — Hardening, patching, configuration & change control | 44 | 15 |
| 5.6 | IT/cyber — Logs, audit trails, forensics & cyber due diligence | 37 | 15 |
| 5.7 | IT/cyber — Security network & server rooms | 44 | 15 |
| 5.8 | Maintenance, lifecycle, procurement & emerging technology | 39 | 15 |
| 5.9 | PACS hardware, door wiring & access alarms | 16 | 15 |
| 5.10 | Perimeter & intrusion sensors (PIDS, interior and exterior) | 29 | 15 |
| 5.11 | Power, resilience, fire & building integration | 20 | 15 |
| 5.12 | Video operations, recording & evidence | 13 | 13 |
| 5.13 | Cross-filed from other categories | 13 | 13 |
| | **Total** | **383** | **191** |

### Alarm monitoring, transmission & control room (SOC)
- **An alarm is worth only its response.** Each step (detect, assess, respond) has an owner and a time. C-06 taught you to time it.
- **Who answers at 0300 on a Sunday?** Know the model: the client's own SOC, a monitoring centre, or both.
- **Two paths, supervised:** IP plus cellular or radio backup. A cut line must raise an alarm itself.
- **Video verification:** the alarm calls up the camera, so the operator sees before sending anyone.
- **Operator load:** feeds sequenced, staff rotated off screens, and a new alarm never wipes the screen being assessed.
- **Cry wolf:** measure false alarms. Forty a night teach the guard to ignore the forty-first.
- **India:** microwave links in licensed bands need a WPC (DoT) licence. Alarms reach police through 112 or a named police contact.

### CCTV design & camera specification
- **Every camera has a written job:** detect, observe, recognise or identify. Check resolution at the target, not on the brochure.
- **Security comes first.** Marketing, attendance or "keep an eye on staff" uses must not weaken it.
- **The camera schedule** (height, angle, view, on the drawings) shows what is missing. No schedule, no way to judge coverage.
- **Light decides the picture:** lux, day-night switching and backlight at the gate. Test at night (C-06).
- **India:** housings for 45°C heat, monsoon rain and dust, with sun shields. Fogged domes after the first rain are a finding.
- **Privacy (C-03, DPDP):** masks over neighbours' windows and private areas, locked so they cannot drift.
- **Covert cameras** need a written purpose and counsel's view. Never in washrooms or changing areas.
- **Procurement (good faith):** network (IP) CCTV cameras sold in India must be BIS-registered and pass STQC security testing under MeitY's Compulsory Registration Order (dates to be confirmed in the legal review, D18). Analogue cameras are exempt from the security tests. Ask for the BIS registration number and the STQC test report for the exact model.

### Digital evidence, device handling & TSCM
- **Mostly L3 work** (investigations; TSCM, D37). L1 and L2 check that the client has a policy and calls the right people.
- **First rule for everyone:** found off, leave it off; found on, touch nothing. Photograph, then call the specialist (INFO 877).
- **Chain of custody:** sealed, labelled, tamper-evident tape, logged at every hand-over.
- **Work on a forensic copy,** never the original.
- **Personal phones:** no private power to seize. Consent and counsel first (C-03).
- **TSCM:** RAIVAN audits the sweep arrangements; sweeps are referred out (INFO 5.11).

### IT/cyber — Authentication, credentials & encryption
- **Specialist area (D40).** Check the control exists and is evidenced. The cyber specialist judges its strength.
- **Default passwords:** changed on day one, unique per device, held by named people. Still the commonest finding.
- **MFA** on remote access, VPNs and the admin pages of security systems.
- **Cards:** old 125 kHz proximity cards can be copied in seconds. High-security doors need card plus PIN or biometric, and encrypted reader links (OSDP), not plain Wiegand.
- **Admins:** no single administrator can create a credential or wipe footage unseen.
- **Leavers:** badge, parking tag and VPN switched off before the termination meeting.
- **Police requests:** share footage by export or a guest portal, never the admin password.

### IT/cyber — Hardening, patching, configuration & change control
- **Security systems are IT systems:** inventoried, patched and under change control.
- **Unsupported operating systems:** a VMS server on Windows 7 is a finding an L1 can record.
- **Acceptance test before connection:** defaults and hard-coded passwords checked, baseline set.
- **Change control:** IT does not upgrade the server without telling security. Patch in quiet hours, with temporary cover on critical zones.
- **After a power cut:** a written start-up order for switches, recorders and cameras.
- **Backups** of the access-control database and archives: automatic, encrypted, restore tested.
- **Attack tests** (web interfaces, bypass, fake video feeds) are specialist work. You check that a test report exists and its findings are closed. Track CERT-In advisories as well as CVE/NVD.

### IT/cyber — Logs, audit trails, forensics & cyber due diligence
- **The log is the witness.** Administrators must not be able to delete or disable it.
- **One clock:** cameras, panels, access control and firewalls on NTP. A seven-minute drift breaks the timeline.
- **India (C-03):** reportable cyber incidents to CERT-In within 6 hours; logs kept 180 days.
- **Cloud video and SECaaS:** where the data sits, who can reach it, and the processor contract (GOV 5.4).
- **Forensic collection is L3 work.** Check that the client commissions it, not "IT had a look".
- **Cyber due diligence (M&A):** cyber experts in from the start.
- **Incident software:** officer login, timestamps and sequential numbers: an occurrence book nobody can rewrite.

### IT/cyber — Security network & server rooms
- **Their own network:** cameras, PACS and alarms kept off the office LAN and guest Wi-Fi. No internet path to door controllers.
- **An outdoor camera is a network socket on the street.** Port security (802.1X, NAC) stops a laptop being plugged in.
- **HNI homes:** DVRs on phone apps through the maker's cloud. The installer often still has the app.
- **Server rooms and racks:** locked, on camera, with temperature and water sensors. An open rack in a stairwell is a finding.
- **No single point of failure:** one switch failing must not blank the site.
- **Power:** UPS and generator for switches and servers; at least 12 hours for converged switches.
- **Wireless alarms:** supervised and polled, so a jammed or dead sensor shows.

### Maintenance, lifecycle, procurement & emerging technology
- **An AMC on paper is not maintenance.** Check the PM log against the device list.
- **Point-by-point tests:** every sensor walked and triggered, not "system OK".
- **Spares:** imported cameras and boards can take weeks. Critical spares on site.
- **Technicians:** a Tier-2 plant served by a metro integrator needs agreed response times.
- **Whole-life cost,** not the lowest bid. Open standards (ONVIF) avoid lock-in at renewal.
- **Monitoring contracts:** read the hold-harmless clause (L2).
- **Drones and robots:** lawful use only (Drone Rules 2021); humans keep the judgement.
- **Independence (D21):** RAIVAN recommends. It never sells, installs or takes a fee.

### PACS hardware, door wiring & access alarms
- **ACC audits who gets in.** TECH audits the hardware and software that enforce it.
- **Door alarms:** forced, held-open and rejected cards configured, triaged and root-caused (C-06).
- **Door hardware:** position switch, exit button, strike and hinge wiring, aligned. A sagging door makes false alarms.
- **Features in use:** instant revocation, time zones, anti-passback, CCTV call-up.
- **Life safety:** doors release on fire alarm. Test it end to end (NBC 2016 Part 4).
- **Duress:** silent, and it reaches the SOC and the police.
- **Logs:** kept and reviewed.

### Perimeter & intrusion sensors (PIDS, interior and exterior)
- **Detect early.** Detection must come while enough delay remains for the response to arrive.
- **Choose the sensor for the ground:** fence, beam, microwave or buried cable.
- **India:** winter fog in the north, monsoon growth, birds and stray dogs cause nuisance alarms. Tune; never switch off.
- **Supervision:** the end-of-line resistor sits in the sensor housing; tamper switches sit on a 24-hour zone.
- **Walk-test** interior sensors. Dual-technology sensors cut false alarms.
- **Strongrooms:** high-security contacts and sensors on the asset. Protect the shell too (the case).
- **Grade:** the EN 50131 grade fits the threat (GOV 264).

### Power, resilience, fire & building integration
- **A power cut is an attack window.** UPS and generator, automatic switchover, load-tested.
- **The whole chain:** camera, switch, recorder, panel, SOC screens and lighting.
- **HID lamps take minutes to restrike.** A two-second blip can leave the yard dark for ten.
- **Earthing:** tested, before the monsoon. Bad earth means noisy video and lightning damage.
- **Fire integration:** alarm, smoke control, lifts and door release (NBC 2016 Part 4, IS 2189; GOV 262).
- **Warning:** audible everywhere, strobes for noise and hearing-impaired staff, 112 (ERSS) configured.
- **No disconnection** of a client system without written authorisation (C-04).

### Video operations, recording & evidence
- **Recorded, watched, archived:** know who watches, and when.
- **Know the overwrite period.** An incident reported on day 10 is lost on a 7-day recorder.
- **Evidence:** original, continuous, unaltered, with a BSA s.63 certificate and chain of custody (C-03).
- **Failure plan:** when a camera dies, a guard covers the blind spot.
- **A named owner** for the home's CCTV and alarm logs.
- **Analytics** (face and number-plate search): configured, and checked for privacy (DPDP).
- **Body-worn cameras:** written rules on when to film and who may view.

### Cross-filed from other categories
- **Filed here from GOV and METR.** Audit them with TECH.
- **The alarm grade sets** link-failure times and maintenance frequency.
- **Training before handover:** certified operator training at least 30 days before acceptance testing.
- **Failover** to an alternate site for critical enterprises.
- **Removed hardware:** reused or disposed of, with disks destroyed (INFO 879).

## 3. SF bridge

| You know | At the client |
|---|---|
| Sentries and stand-to | Cameras and sensors, which watch nothing unless the SOC is staffed and alert |
| Trip flares and ground sensors on the wire | PIDS: fence sensors, beams and buried cable, tuned and supervised |
| Comms checks and radio-net discipline | Line supervision, polling, video-loss alerts, dual-path alarm transmission |
| Battery planning for every item of kit | UPS and generator for the whole chain, load-tested |
| Kit maintenance after every op | Preventive maintenance logs, point-by-point tests, spares on site |
| OPSEC on frequencies and call signs | Default passwords, open remote access, cameras on the office network |
| Detect the enemy before he reaches the wire | Detection at the outer layer, with delay left for the response |
| The OP log | Immutable event logs, synced clocks, footage kept long enough |

**What to unlearn: "Kit that is fitted is kit that works."** In a unit, every item has an owner and is checked before use. At the client, systems run for years with no owner: the installer has gone, the AMC has lapsed, and a dead camera is noticed on the night it is needed. And a camera is not a sentry. Unless someone watches and something alerts, it is only a recorder.

## 4. What good looks like, and common failures

| Good | Failure |
|---|---|
| Every camera and sensor checked daily; video-loss alerts reach the control room | Two cameras offline for six weeks, and nobody noticed (CS-01) |
| Bypassed zones logged with a reason, an approver and an end time | The kitchen-door zone bypassed for the renovation, never restored (CS-01) |
| Recorder in a locked, alarmed cabinet; footage copied off-site | Recorder on the shop counter; the thieves take it with them |
| Strongroom walls and roof alarmed, monitored off-site on closed days | One motion sensor inside the strongroom; nobody watching on the weekly holiday |
| UPS covers camera switches and panels; generator load-tested monthly | Recorder on UPS, PoE switch not; every camera dies in a power cut |
| Housings rated for rain and heat; earthing checked before the monsoon | Cameras fogged and dead after the first heavy rain |
| Cameras on their own network; defaults changed; installer access removed | The installer's phone app still shows the bedroom corridor |
| Clocks synced; footage exported with a s.63 certificate | Recorder 11 minutes slow; footage copied to a pen drive |

## 5. Audit checklist (task numbers and wording from the xlsx)

- **Level** = the lowest level that must be able to do the task (D36). **Flag** = the xlsx Legal flag ("India legal review"): clear with counsel before acting.
- 15 key tasks per sub-category (all 13 for Video operations, all 13 cross-filed). Every task stays in the product (D17).
- **IT/cyber sub-categories (5.4 to 5.7):** L1 and L2 check that the control exists and is evidenced (D40). Attack tests (e.g. 1532, 1587) are run by a specialist; L1 and L2 check the report and that its findings are closed.

### 5.1 Alarm monitoring, transmission & control room (SOC) (15 of 34)

| # | Task | Level | Flag |
|---|---|---|---|
| 1443 | Verify alarm monitoring topology (proprietary, central station or hybrid) and its response protocols | L2 |  |
| 1444 | Verify multiplexed alarm trunks have redundant paths (alternate copper, backup dialler, RF) | L1 |  |
| 1447 | Verify microwave links are licensed by the WPC Wing (DoT) and laser or fibre path interruption triggers an alarm | L1 |  |
| 1450 | Verify the operator console and NVR link to all door and alarm controllers in the control centre | L1 |  |
| 1457 | Verify incoming alarms do not override an active assessment screen | L1 |  |
| 1458 | Verify video assessment links captured video to triggered sensors for rapid verification | L1 |  |
| 1460 | Verify a PSIM or integration platform aggregates multiple security systems into one operator interface | L1 |  |
| 1461 | Verify SOC has real-time alarm reporting to dispatch or to public fire and police | L1 |  |
| 1462 | Verify alarm and emergency notifications route to supervised, redundant pathways (IP plus cellular/radio backup) | L1 |  |
| 1463 | Verify SOC integrates CCTV, access control, fire and life-safety, building management, duress and environmental alarms | L1 |  |
| 1465 | Verify staff are rotated out of continuous video monitoring to prevent vigilance degradation | L1 |  |
| 1467 | Measure false-alarm rates and detection performance to detect "cry wolf" disablement; tune PACS and video alarm sensitivity to reduce nuisance alarms | L2 |  |
| 1469 | Verify watch tour monitoring is configured | L1 |  |
| 1470 | Verify detection capability: CCTV, intrusion detection, motion sensors, patrols and transactional audit flags | L2 |  |
| 1472 | Verify PACS, VSS and IDS interoperate: a door-forced alert triggers camera preset, SOC display and event logging | L1 |  |

### 5.2 CCTV design & camera specification (15 of 30)

| # | Task | Level | Flag |
|---|---|---|---|
| 1473 | Define written VSS purpose and enforce security primacy so secondary business uses do not degrade security | L2 |  |
| 1474 | Define the purpose and job description of each camera, including visible vs covert placement within privacy law | L2 |  |
| 1475 | Document each camera's mounting height, angle, bearing and view on floor plans and site drawings | L2 |  |
| 1476 | Verify camera resolution at the target plane meets the required level (general, monitor, detect, observe, recognise, subject ID, licence plate, facial) | L2 |  |
| 1478 | Verify lens focal length and type suit working distance; refocus varifocal lenses after any change | L2 |  |
| 1483 | Verify camera type (analog, IP edge, thermal, true day-night with IR-cut filter) matches its purpose | L2 |  |
| 1484 | Verify camera minimum illuminance, lux rating, lens f-stop and white balance match site lighting | L2 |  |
| 1486 | Verify privacy masks are applied and locked to imager coordinates | L1 |  |
| 1487 | Verify camera housings have heaters in cold climates, fans or A/C in hot climates, and sun shields or visors | L1 |  |
| 1492 | Verify overlapping camera fields of view at loading docks, accounting for high trailers blocking sightlines | L1 |  |
| 1494 | Verify colour cameras and licence-plate capture at parking entries and exits | L1 |  |
| 1495 | Verify CCTV is placed in constant light, out of reach and in vandal-resistant domes | L1 |  |
| 1496 | Verify camera placement gives unhindered views and integrates with alarm call-up | L1 |  |
| 1501 | Assess video surveillance purpose and drive design from the site-wide risk assessment | L2 |  |
| 1502 | Select camera style, lens, transmission medium and recording/SOC infrastructure against defined requirements | L2 |  |

### 5.3 Digital evidence, device handling & TSCM (15 of 24)

| # | Task | Level | Flag |
|---|---|---|---|
| 1503 | Decide whether to seize computers and media or examine them on site | L3 |  |
| 1506 | Use bit-stream backups and sterile forensic copies to preserve the integrity of computer media | L3 |  |
| 1507 | Photograph, label and document computer and cable connections as found before disconnecting; check for data erasure or physical traps | L3 |  |
| 1508 | Leave computers off if found off; do not touch keyboards of active computers; note applications and open no files | L1 |  |
| 1510 | Refer networked computer systems to a computer crimes investigator | L1 |  |
| 1512 | Apply tamper-evident tape across drive entrances and case, initialled and dated, until imaging | L3 |  |
| 1513 | Seize other storage devices, mobile phones, PDAs, pagers and caller-ID devices found with a computer | L3 |  |
| 1516 | Extract data from mobile devices and examine interception-of-communication devices for operating characteristics and modifications | L3 | Legal |
| 1517 | Apply a computer seizure policy to every computer evidence seizure | L3 |  |
| 1519 | Segregate investigative data from personal content on any mobile device used for investigations | L1 |  |
| 1520 | Protect audio-visual and digital evidence from duplication or enhancement that could compromise the originals | L1 |  |
| 1522 | Pre-set procedures for marking, logging and storing audio, video, electronic and removable-media evidence | L3 |  |
| 1524 | Verify surveillance and recording equipment is maintained and tested before deployment | L1 |  |
| 1525 | Commission computer forensic examination when digital evidence is involved | L2 |  |
| 1526 | Conduct technical surveillance and countersurveillance (TSCM) sweeps as a deterrent, including regular unannounced sweeps of boardrooms, offices, aircraft cabins, hotel suites and residences | L3 |  |

### 5.4 IT/cyber — Authentication, credentials & encryption (15 of 40)

| # | Task | Level | Flag |
|---|---|---|---|
| 1527 | Mandate MFA with two independent factors on remote access, VPNs, privileged accounts, network-connected security systems, admin dashboards and web collaboration tools | L2 |  |
| 1530 | Require multi-factor access (card + PIN + biometric) for high-security points such as server rooms and vaults | L2 |  |
| 1532 | Test multi-factor and one-time-passcode authentication against real-time credential interception and counterfeit-page attacks | L3 | Legal |
| 1533 | Verify RFID credential risk is mitigated by shielding or dual-factor authentication | L2 |  |
| 1534 | Replace Wiegand reader links with encrypted, mutually authenticated protocols (e.g. OSDP v2 Secure Channel, AES-128; IEC 60839-11-5) that resist sniffing, splicing and falsified credentials | L2 |  |
| 1542 | Change default and weak admin passwords and accounts on deployment; prevent reuse across systems; verify privileged device credentials are secured | L1 |  |
| 1544 | Verify authorisation rights are granted by role and reviewed | L1 |  |
| 1545 | Restrict administrative privileges and enforce separation of duties so no single administrator can create untraceable credentials or control data systems unchecked | L2 |  |
| 1546 | Verify lockout rules disable accounts after consecutive failed logins on video recorder web ports | L1 |  |
| 1550 | Assess wireless locks for communications security, battery and hub reliability | L2 |  |
| 1551 | Verify IP cameras and control systems use mutual authentication and transport encryption | L2 |  |
| 1554 | Verify IP alarm communicators encrypt packets (AES-128/256) for off-premises alarms | L2 |  |
| 1558 | Protect the SAN against unauthorised administrative wiping of archives and restrict administrator access to it | L2 |  |
| 1559 | Establish secure guest portals for sharing camera feeds with police or responders without exposing admin credentials | L2 |  |
| 1564 | Deactivate building badges, parking transponders, network and VPN access before a termination meeting | L1 |  |

### 5.5 IT/cyber — Hardening, patching, configuration & change control (15 of 44)

| # | Task | Level | Flag |
|---|---|---|---|
| 1567 | Enforce automated, formal patch and firmware management for OS, applications, devices and security clients; address zero-day vulnerabilities promptly | L2 |  |
| 1568 | Install and keep current antivirus, anti-malware and host firewalls on all servers and client devices; block unauthorised software and keep signatures current | L2 |  |
| 1574 | Inventory and assess all network hosts (servers, workstations, laptops, smartphones, printers, copiers) | L2 |  |
| 1576 | Enforce formal change management for hardware, software and routing; prohibit independent access-server upgrades; IT consults physical security before OS upgrades | L2 |  |
| 1577 | Coordinate patch scheduling for video and access servers in low-risk windows, using temporary backup cameras for critical zones | L2 |  |
| 1578 | Acceptance-test security devices before network connection, auditing default and hardcoded passwords, pre-installed vulnerabilities and the network security baseline | L2 |  |
| 1587 | Test the access-control system for logical and physical bypass, and test whether unencrypted access-control protocols allow injection of falsified credential commands | L3 |  |
| 1590 | Verify door controllers and security systems do not run unsupported operating systems | L1 |  |
| 1593 | Verify the startup sequence for IP cameras, switches, NVRs and SANs is documented and followed | L1 |  |
| 1594 | Plan emergency shutdown procedures for server rooms (water leak, cooling failure) | L2 |  |
| 1596 | Automate, test and encrypt backups of access-control databases, video and access archives | L2 |  |
| 1603 | Verify PACS maintenance covers panel, communications and database servers | L1 |  |
| 1604 | Implement a preventive maintenance programme covering scheduled electromechanical checks, software patches, tuning and calibration | L2 |  |
| 1606 | Verify security devices are hardened against becoming cyber entry points into the corporate network | L2 |  |
| 1610 | Use the CVE dictionary, NVD and CERT-In vulnerability notes and advisories to drive systematic vulnerability and patch management | L2 |  |

### 5.6 IT/cyber — Logs, audit trails, forensics & cyber due diligence (15 of 37)

| # | Task | Level | Flag |
|---|---|---|---|
| 1611 | Synchronise clocks to NIC or NPL NTP servers, or sources traceable to them (CERT-In Directions 2022), so physical alarm, video, firewall and access logs correlate for forensic use; verify device time stamps are accurate | L1 |  |
| 1612 | Keep immutable access-control audit logs and door transaction records that administrators cannot delete or disable, including system changes | L2 |  |
| 1613 | Aggregate and monitor firewall, IDS, host and access logs in real time (SIEM or PSIM) to detect unauthorised access, and keep ICT logs for at least 180 days in India (CERT-In Directions 2022) | L2 |  |
| 1615 | Record video and log evidence so forensic examiners can correlate physical and logical events | L2 |  |
| 1616 | Verify video and log evidence chain of custody is maintained during breach response | L1 |  |
| 1617 | Verify physical access log monitoring is performed during a logical intrusion | L2 |  |
| 1619 | Review data storage, identity management and access controls of cloud and third-party backup, warehousing and archival services | L2 |  |
| 1623 | Evaluate cloud and SECaaS providers for access control, video monitoring, guard tours and disaster recovery | L2 |  |
| 1625 | Verify vendor and provider controls for video, VoIP and web-collaboration: transit paths, password policies and security controls | L2 |  |
| 1626 | Store electronic case-file copies securely and back them up off-site | L1 |  |
| 1627 | Acquire, preserve, retrieve and present electronically stored data using forensically sound methods | L3 |  |
| 1632 | Collect electronic evidence (email, access requests, logons, file downloads, remote sessions) in misconduct cases | L3 |  |
| 1641 | Commission threat-intelligence, dark-web, leaked-data, penetration-test and network-vulnerability assessments in cyber due diligence | L2 |  |
| 1643 | Include cyber experts early and throughout due diligence | L2 |  |
| 1647 | Verify incident-management software authenticates officers, timestamps entries, assigns sequential event numbers and provides real-time visibility | L1 |  |

### 5.7 IT/cyber — Security network & server rooms (15 of 44)

| # | Task | Level | Flag |
|---|---|---|---|
| 1648 | Segregate security, video and OT networks from corporate networks using VLANs, VPNs and stateful firewalls, and restrict access between zones | L2 |  |
| 1649 | Keep access-control controllers, databases and switches off corporate and public-facing networks, with no internet reachability | L2 |  |
| 1651 | Segregate IP cameras and video servers on a separate subnet, and map the physical-security network architecture to assess video/corporate segregation | L2 |  |
| 1652 | Verify network-connected physical-security devices are protected from unauthorised remote access and direct hacking | L2 |  |
| 1654 | Verify server rooms and IDFs have physical access control, CCTV and environmental monitoring, and secure unprotected switches and servers | L1 |  |
| 1655 | Limit and monitor physical access to servers, switches, routers and cabling paths, and prevent tampering through unsecured cable paths | L1 |  |
| 1657 | Verify PACS database and reader configuration matches door and egress modes, including system programming for the configured egress mode (e.g. turnstile free egress) | L1 |  |
| 1661 | Enforce NAC and 802.1X device authentication on Ethernet, wireless and IP camera ports, and assess rogue-device substitution | L2 |  |
| 1670 | Verify wireless alarm signals use dual-mode transmission and automatic polling | L2 |  |
| 1672 | Verify integrated systems do not cascade-fail from a single switch or database server | L2 |  |
| 1677 | Verify UPS and backup generators support critical network and physical-security servers | L1 |  |
| 1685 | Verify converged switches and VoIP routers have battery and generator backup supporting at least 12 hours | L1 |  |
| 1688 | Review SCADA and networked control systems, ensuring internet-exposed control backbones are assessed | L2 |  |
| 1690 | Verify security systems run on a dedicated independent network rather than a shared enterprise network | L1 |  |
| 1691 | Verify residential electronic systems (IR sensors, smart IP cameras, biometric portals) have automated power backup and secondary network paths | L1 |  |

### 5.8 Maintenance, lifecycle, procurement & emerging technology (15 of 39)

| # | Task | Level | Flag |
|---|---|---|---|
| 1692 | Carry out the preventive maintenance checklist: cabinets, filters, thermal checks, locks, mounting, wiring, grounding, torque and functional tests | L1 |  |
| 1694 | Perform periodic point-by-point functional tests of motion, glass-break and door sensors during maintenance | L1 |  |
| 1696 | Maintain continuous chronological maintenance logs for every device on site | L1 |  |
| 1698 | Verify camera repairs, cleaning and focus changes are logged | L1 |  |
| 1699 | Maintain a spare parts inventory sized to the system and local lead times (as a guide, about 5% of system capital cost per year, and 10-20% on-site spares of critical cameras; imported parts need more) | L2 |  |
| 1701 | Evaluate life-cycle cost (capital plus maintenance) when comparing vendor bids | L2 |  |
| 1704 | Verify on-site walk-through matches construction documents, and vet installer device layouts, access controls and sensor locations against drawings before hardware installation | L2 |  |
| 1708 | Vet local maintenance technician availability; budget for spare parts stockpile and on-site certified technicians if unavailable | L2 |  |
| 1711 | Specify independently certified products (e.g. blast-rated glazing, crash-tested bollards) and verify installation matches the tested configuration | L2 |  |
| 1712 | Verify electronic systems are robust to environmental extremes and humidity at exterior placements | L1 |  |
| 1716 | Verify system components are ONVIF or open-standard interoperable | L1 |  |
| 1719 | Verify alarm monitoring agreements and hold-harmless clauses are reviewed | L2 |  |
| 1720 | Verify the intrusion alarm monitoring company's registration, staffing, response procedures and access-authorisation protocols (India has no national monitoring certification) | L1 |  |
| 1723 | Assess security vendor lock-in and substitute options for critical electronic security systems before contract renewal | L2 |  |
| 1730 | Use drones or overhead photography for surveillance and assessment support where lawful | L2 |  |

### 5.9 PACS hardware, door wiring & access alarms (15 of 16)

| # | Task | Level | Flag |
|---|---|---|---|
| 1731 | Verify electronic access control meets objectives: authorised transit, audit logs, contraband, asset protection and alerting | L2 |  |
| 1732 | Verify PACS event alarms (forced door, held open, card rejects) are configured and triaged | L1 |  |
| 1733 | Verify forced-door alarm root causes (user error, malicious, malfunction) are investigated | L1 |  |
| 1734 | Verify held-open alarm delay is set to a documented, site-justified interval, short enough to flag propped doors | L1 |  |
| 1735 | Verify door position switches, exit devices and alignment are maintained to stop false forced-door alarms | L1 |  |
| 1736 | Verify electrified lockset and exit device wiring, including REX and four-wire transfer hinge | L2 |  |
| 1738 | Verify PACS features are configured: instant revocation, time zones, holiday schedules, reader groups, anti-passback, alarm management and CCTV call-up | L1 |  |
| 1739 | Verify PACS integrations with visitor, HR, directories (AD/LDAP), contractor billing and biometric templates | L2 |  |
| 1740 | Verify PACS audit logs are retained and reviewed for policy compliance | L1 |  |
| 1741 | Verify PACS interface with elevators, door hardware, fire relays, HVAC and environmental enclosures | L1 |  |
| 1742 | Verify high-rise elevators and stair locks integrate with SOC alarm and camera call-up | L1 |  |
| 1743 | Verify interlocking door (mantrap) logic uses Boolean door-state rules | L2 |  |
| 1744 | Verify automatic access control door unlocking/locking logic is tested end to end | L1 |  |
| 1745 | Verify alarm events from access control can be verified immediately so officers do not learn to ignore them | L1 |  |
| 1746 | Verify silent duress alarms dial police and alert the central station, and let a threatened person call for help discreetly | L1 |  |

### 5.10 Perimeter & intrusion sensors (PIDS, interior and exterior) (15 of 29)

| # | Task | Level | Flag |
|---|---|---|---|
| 1747 | Match IDS elements (sensors, alarms, transmission) to facility type, space and environment; test for false positives and negatives | L2 |  |
| 1749 | Verify PIDS raises priority alarms for intrusion, process change, power failure, circuit tampering and component failure | L1 |  |
| 1751 | Verify sensors are protected against bypass, path exploitation and spoofing | L2 |  |
| 1752 | Verify detection occurs before an adversary crosses the critical detection point (remaining delay exceeds response-force time) | L2 |  |
| 1753 | Verify sensors, card readers and video can detect and assess unauthorised penetration | L2 |  |
| 1758 | Verify active infrared beams are installed on flat terrain and checked for fog, snow and bird blockage | L1 |  |
| 1760 | Verify exterior sensor technology is selected for each perimeter: passive/active, covert/visible, LOS/terrain-following, volumetric/line | L2 |  |
| 1761 | Verify the sensor grade (EN 50131) and masking/range-reduction detection needed for the threat | L2 |  |
| 1762 | Verify PIDS supervision: EOL resistor inside field device housing and line supervision modes (Class A/B) | L2 |  |
| 1763 | Verify every sensor has a tamper switch wired to a 24-hour unsupervised zone that stays armed | L1 |  |
| 1766 | Verify volumetric coverage detects a person moving at 0.3 m/s across four 75 cm steps in 3 of 4 tries | L1 |  |
| 1768 | Verify high-security door switches are used for strongrooms and high-security areas (EN 50131 grade 3-4 or UL 634 as reference) | L1 |  |
| 1769 | Verify glass-break sensors cover the windows, use dual-technology AND logic, and are not blinded by curtains or furniture | L1 |  |
| 1772 | Verify dual-technology (microwave plus PIR, AND-gate) motion sensors are used to reduce nuisance and false alarms | L1 |  |
| 1774 | Verify magnetic door-position switches and glass-break sensors on secondary exits and windows trigger silent alarms at the central station | L1 |  |

### 5.11 Power, resilience, fire & building integration (15 of 20)

| # | Task | Level | Flag |
|---|---|---|---|
| 1776 | Verify backup power (UPS, generator) for security systems with automatic switchover, confirmed by load test | L1 |  |
| 1778 | Verify electrical wiring integrity and protection for security circuits | L1 |  |
| 1779 | Verify grounding and shield connections are tested to prevent video noise | L2 |  |
| 1781 | Verify high-rise fire alarm, smoke detection, heat detection, sprinkler flow and smoke control are integrated with security | L2 |  |
| 1782 | Verify fire alarm systems are maintained and nuisance alarms are reduced to avoid desensitisation | L1 |  |
| 1785 | Verify emergency notification (mass communication) is integrated with the alarm system | L1 |  |
| 1786 | Verify audible warning systems are audible given ambient noise and layout; install outdoor sirens or PA for exterior grounds | L1 |  |
| 1787 | Verify visual strobes plus audible alarms where ambient noise exceeds 95 dBA or hearing-impaired occupants are present | L1 |  |
| 1788 | Verify 112 (ERSS) caller-location and public-address messaging are configured for emergency communications | L1 |  |
| 1789 | Verify electronic systems are coordinated with building controls (elevators, lighting, zone lockdown, environmental sensors) | L2 |  |
| 1790 | Verify conduit and cabling are planned for security during building design | L2 |  |
| 1791 | Assess HID lighting restrike and start times as a power-interruption vulnerability; provide backup or two-tube lamps where needed | L2 |  |
| 1793 | Verify physical security measures are integrated with technical protective measures as one converged approach | L2 |  |
| 1794 | Design integrated access control, CCTV, intrusion and SOC systems, and integrate barriers, ballistic glass and vestibules in construction | L2 |  |
| 1795 | Audit and test existing cables and signal lines before integration; no disconnection without written customer authorisation | L1 |  |

### 5.12 Video operations, recording & evidence (13 of 13)

| # | Task | Level | Flag |
|---|---|---|---|
| 1796 | Verify video is monitored in real time, digitally recorded and recordings archived | L1 |  |
| 1797 | Assess CCTV camera layouts, recording systems and digital storage management | L2 |  |
| 1798 | Verify CCTV in schools runs continuously with archived recordings | L1 |  |
| 1799 | Verify video analytics (event detection, face and plate search) are assessed and configured | L2 |  |
| 1800 | Verify camera focus is set at night under operating light, and remote focus calibration is available | L1 |  |
| 1801 | Verify contingency plans for VSS failure: officers to blind spots or portable temporary cameras | L1 |  |
| 1802 | Verify video evidence is original, continuous, unaltered and legally admissible, with retention, integrity and chain of custody; commission authenticity examinations where needed | L2 |  |
| 1803 | Verify surveillance video retention periods are known and video is secured before overwrite | L1 |  |
| 1804 | Commission audio or video enhancement of recordings | L3 |  |
| 1805 | Identify and describe the locations of relevant images on original video when submitting for analysis | L3 |  |
| 1806 | Verify camera recording and video archive integrity are protected by secure data repositories | L2 |  |
| 1807 | Verify residential CCTV and alarm log custody: named owner for updating, maintaining and auditing logs and video archives | L1 |  |
| 1808 | Set body-worn camera deployment protocols that define when filming is mandated and who may view footage | L2 |  |

### 5.13 Cross-filed from other categories (13 of 13)

| # | Task | Level | Flag |
|---|---|---|---|
| 1809 | Verify ARC link-failure notification times and dual-link requirements by alarm grade (GOV) | L2 |  |
| 1810 | Verify maintenance visit frequency meets the alarm grade requirement (GOV) | L1 |  |
| 1811 | Reduce SOC noise by tuning detection to avoid false alarms and operator fatigue (METR) | L2 |  |
| 1812 | Measure energy and lamp output decline and plan cleaning and relamping cycles (METR) | L1 |  |
| 1813 | Establish IT and physical security coordination so IT upgrades do not break physical security applications | L2 |  |
| 1814 | Deliver manufacturer-certified operator and technical training at least 30 days before site acceptance testing | L2 |  |
| 1815 | Provide operator manuals, lesson agendas, architectures and admin guides to trainees | L2 |  |
| 1816 | Verify VSS and alarm contingency plans, with officers covering blind spots and portable cameras as backup | L1 |  |
| 1817 | Verify UPS, emergency power and backup generators keep critical systems and physical-security servers running during power failure | L1 |  |
| 1818 | Verify camera feeds and door-controller software fail over to a secure alternate site, with redundant off-site servers able to take over recording and access control | L2 |  |
| 1819 | Verify backup and restore procedures exist for video and access-control data to meet regulatory retention after drive failure | L2 |  |
| 1820 | Verify removed security hardware is reused or disposed of, avoiding duplicated cost during tenant transition | L1 |  |
| 1821 | Verify package and cargo X-ray screening type matches the contraband threat and operator training | L2 |  |
**Full list: trainee xlsx, filter Lesson ID = TECH** (383 tasks; the 192 not shown above are Quiz weight "Supporting").

## 6. Quiz questions

1. **At an HNI bungalow, the recorder shows two cameras offline since early last month. The guards say the screen "always looks like that". What do you record?** Answer: a finding. Nobody checks system health, and no video-loss alert reaches anyone. Every camera needs a daily check and a named owner for the logs.
2. **The alarm panel shows the kitchen-door zone "BYPASSED". The house manager says the installer did it during the renovation, three months ago. What is the finding?**
   - a) None, because the renovation needed it
   - b) A bypassed zone with no log, approver or end time, and maintenance tests that never caught it ✅
   - c) An observation only, as the other zones are armed
3. **A jewellery showroom closes every Monday. Its only alarm is one motion sensor inside the strongroom, reporting to a siren on the shop front. What do you advise?** Answer: protect the shell (walls, roof, floor) as well as the inside, and send alarms to a monitoring point that calls someone, above all on closed days and holidays.
4. **The installer's default password opens the DVR's web page. What do you record?** Answer: a finding. Defaults are changed on installation, each device gets its own password, and named people hold them. Record the evidence; the cyber specialist judges the wider exposure.
5. **Scenario: the police ask the guard supervisor for last night's gate footage. He copies it to a pen drive and hands it over. What should have happened?** Answer: an export from the original with a BSA s.63 certificate and a logged chain of custody, with the original kept safe before it is overwritten (C-03).
6. **With the client's consent, you switch off the mains at the plant. The recorder stays up on UPS, but every camera goes dark for 40 seconds until the generator starts. What is the finding?** Answer: the UPS does not cover the whole chain. Camera switches, panels and lighting need backup too, and the switchover must be load-tested.

---

*Notes for the reviews:*
- *Legal review (D18): task 1516 (extracting data from mobile devices and examining interception devices) and task 1532 (testing MFA and one-time passcodes against interception and fake-page attacks) carry the Legal flag. Both are L3.*
- *Cyber review (D40): the 131 IT/cyber-tagged tasks, plus the untagged tasks with cyber content listed in section E of the Catalogue Review List.*
- *Wording, Legal-flag, placement and new-task items found while drafting are on the Catalogue Review List (D41). The xlsx wording is quoted unchanged here.*
