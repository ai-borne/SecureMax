"""Catalogue update approved 15 Dec 2026 (MASTER.md N25): new tasks, category moves and duplicates.

Levels, task types and quiz weights are in source/columns/*.csv, like every other task.
Source of the list: curriculum/Catalogue_Review_List.md (D41).
"""

# (code, sub-category, task, short label, legal review, IT/cyber); numbered from 4188 in this order.
NEW = [
    ('EXEC', 'Close-protection posture & protective operations', "Verify the principal's and family's fixed movements (office run, school run, gym, place of worship) vary in route and timing, as shown in the logs",
     'Principal routine varied', False, False),  # P1
    ('EXEC', 'Close-protection posture & protective operations', 'Verify itineraries and movement plans go only to a named need-to-know list through a controlled channel, and leavers are removed the day they leave',
     'Need-to-know movement plans', False, False),  # P2
    ('EXEC', 'Close-protection posture & protective operations', 'Verify an agreed principal-compliance rule: any movement without the detail or the protected vehicle is agreed in advance, logged and reviewed',
     'Principal-compliance rule', False, False),  # P3
    ('EXEC', 'Close-protection posture & protective operations', 'Verify that a reduction or withdrawal of protection (including a state PSO) is kept confidential and the plan is re-briefed the same day',
     'Protection cuts kept confidential', False, False),  # P4
    ('EXEC', 'Close-protection posture & protective operations', 'Verify the detail carries a trauma kit and a confidential medical card for the principal (blood group, allergies, medicines, nearest trauma centre)',
     'Trauma kit and medical card', False, False),  # P5
    ('EXEC', 'Protective intelligence & digital threat monitoring', 'Verify a kidnap and extortion plan for the principal and family: duress words, securely held proof-of-life questions, a named crisis team and police contact first',
     'Family kidnap and extortion plan', False, False),  # P6
    ('EXEC', 'Protective intelligence & digital threat monitoring', 'Verify surveillance detection around the residence, office and routine: repeated faces and vehicles near the gate or school are logged and reported',
     'Surveillance detection on routine', False, False),  # P7
    ('EXEC', 'Protective intelligence & digital threat monitoring', "Verify vehicle telematics, FASTag, ride-app and family-locator accounts that show the principal's location are access-controlled and not shared with staff or vendors",
     'Principal location accounts controlled', False, False),  # P8
    ('EXEC', 'Motorcade, vehicles & security drivers', "Verify protective vehicles carry no beacons, sirens or police-style markings, and CP officers' dress does not resemble police or armed-forces uniform",
     'No police-style vehicles or dress', True, False),  # P9
    ('EXEC', 'Travel security', "Verify armed CP officers' licences are valid in every state on the route, and that arms on flights follow BCAS and airline rules",
     'Interstate arms licences and flights', True, False),  # P10
    ('SITE', 'Perimeter layout, detection & ingress', 'Verify a patrol path runs along the inside of the whole perimeter and stays clear and usable in all seasons',
     'All-season inner patrol path', False, False),  # SITE-P1
    ('SITE', 'Perimeter layout, detection & ingress', 'Verify drains, nullahs and culverts crossing the perimeter are inspected before and after the monsoon and after each heavy rain, and grilles removed for flow are replaced the same day',
     'Monsoon drain and culvert checks', False, False),  # SITE-P2
    ('SITE', 'Fencing & perimeter barriers', "Verify structures outside the boundary that could serve as climbing aids (neighbours' sheds, water tanks, hoardings, scaffolding, parked trucks) are recorded and mitigated by height, top guard or detection",
     'Outside climbing aids mitigated', False, False),  # SITE-P3
    ('SITE', 'Sightlines & natural surveillance', "Verify views into the site from neighbouring high-rises and public vantage points are mapped, and sensitive areas (principal's routine, vehicle line-up, safe room approach) are screened",
     'Overlooking views mapped and screened', False, False),  # SITE-P4
    ('SITE', 'Vehicle barriers & blast standoff', 'Verify vehicle barriers, gates and serpentine approaches keep the fire-tender access width and headroom required by NBC 2016 and the local fire authority',
     'Fire-tender access past barriers', True, False),  # SITE-P5
    ('BLDG', 'Windows, glazing & storm protection', 'Verify every sleeping floor of a residence has an escape route through window grilles (an openable grille released from inside), and the family knows it',
     'Escape through window grilles', False, False),  # BLDG-P1
    ('BLDG', 'Vaults, safes & sensitive rooms', 'Verify vault and strongroom detection covers all six faces (vibration or seismic sensors on floor, ceiling and shared walls) and alarms reach a 24×7 responder over weekends and holidays',
     'Six-face strongroom detection', False, False),  # BLDG-P2
    ('BLDG', 'Walls, floors, roofs & structural resistance', 'Verify shared walls, floors and ceilings with neighbouring premises (shops, basements, flats) are treated as attack faces, and changes of neighbouring tenant are noticed',
     'Shared walls as attack faces', False, False),  # BLDG-P3
    ('BLDG', 'High-rise & stairwell egress', 'Verify terrace and roof doors in residential buildings are not padlocked against escape: a fail-safe lock tied to the fire alarm, or a break-glass key box',
     'Terrace doors open for escape', False, False),  # BLDG-P4
    ('BLDG', 'Openings, shafts, HVAC & services', 'Verify AC outdoor-unit ledges, duct shafts, drain pipes and adjoining roofs cannot be climbed to reach upper-floor windows and balconies',
     'Unclimbable ledges, shafts and pipes', False, False),  # BLDG-P5
    ('BLDG', 'Hardening & safe rooms', "Verify hardening works (grilles, enclosed balconies, safe rooms, strongrooms, added walls) have the society's NOC, municipal approval and a structural engineer's check, and do not breach fire NOC conditions",
     'Hardening works approvals', True, False),  # BLDG-P6
    ('BLDG', 'Seismic, storm & structural retrofit', 'Verify a structural audit is held where the municipality requires one (e.g. older buildings in Mumbai), and that its findings cover any added security loads',
     'Statutory structural audit', True, False),  # BLDG-P7
    ('ACC', 'Asset removal, segregation of duties & authorisation', 'Verify material gate passes are serially numbered, signed by named authorisers, checked against the goods at the gate, and that returnable passes are closed out on return, with an ageing report of open passes',
     'Returnable gate passes closed out', False, False),  # ACC-P1
    ('ACC', 'Visitor, contractor & pass control', "Verify every visitor pass names a host who knows the visitor and answers for the visit, and that the bearer's ID is checked against the pass at entry",
     'Accountable host for every visitor', False, False),  # ACC-P2
    ('ACC', 'Key & lock control', 'Verify alarm, door, safe and locker codes are changed when a holder leaves or a code is compromised, and that each change is logged',
     'Codes changed when holders leave', False, False),  # ACC-P3
    ('ACC', 'Key & lock control', 'Verify keys issued to contractors and vendors are signed out to a named person with a return date, and chased on the due date',
     'Contractor keys signed and chased', False, False),  # ACC-P4
    ('ACC', 'Deliveries, mail, logistics & supply-chain control', 'Verify app-based delivery riders and couriers hand over at the gate or lobby and do not reach the residence door or lift unescorted',
     'Delivery riders stopped at gate', False, False),  # ACC-P5
    ('ACC', 'Vehicle & pedestrian entry points', 'Verify housing-society vehicle stickers, RFID tags and gate remotes are registered to named holders and cancelled when a vehicle is sold or a holder leaves',
     'Vehicle stickers and tags cancelled', False, False),  # ACC-P6
    ('ACC', 'Visitor, contractor & pass control', 'Verify the client reconciles its visitor register or VMS against the CCTV on a set schedule, and acts on mismatches',
     'Client reconciles visitors with CCTV', False, False),  # ACC-P7
    ('TECH', 'Maintenance, lifecycle, procurement & emerging technology', 'Verify a daily health check of every camera and sensor (video loss, recording status, disk health), logged, with video-loss and disk-failure alerts reaching a monitored point',
     'Daily camera and sensor health', False, False),  # P11
    ('TECH', 'Alarm monitoring, transmission & control room (SOC)', 'Verify bypassed or isolated alarm zones are logged with a reason, an approver and an end time, and are reviewed daily until restored',
     'Bypassed alarm zones controlled', False, False),  # P12
    ('TECH', 'Video operations, recording & evidence', 'Verify the recorder sits in a locked, alarmed enclosure away from the area it watches, or footage is copied off-site, so taking the recorder does not take the evidence',
     'Recorder locked or footage off-site', False, False),  # P13
    ('TECH', 'Alarm monitoring, transmission & control room (SOC)', 'Verify alarms are armed and monitored off-site, with a call-out list, through weekly closures, festivals and long holidays',
     'Alarm cover through holidays', False, False),  # P14
    ('TECH', 'Maintenance, lifecycle, procurement & emerging technology', 'Verify IP cameras and recorders bought for the site are BIS-registered and tested to the MeitY/STQC CCTV security requirements',
     'BIS and STQC compliant cameras', True, True),  # P16
    ('TECH', 'IT/cyber — Security network & server rooms', 'Verify vendor and installer remote access to recorders, panels and PACS (cloud apps, remote-desktop tools) is listed, approved, time-bound and removed when the job ends',
     'Vendor remote access time-bound', False, True),  # P17
    ('TECH', 'Power, resilience, fire & building integration', 'Verify surge and lightning protection and earthing for outdoor cameras, poles and panels, checked before the monsoon',
     'Surge, lightning and earthing checks', False, False),  # P18
    ('CRIS', 'Natural hazards, utilities, HAZMAT, medical & pandemic', 'Verify a written dismiss-or-shelter rule for heavy rain and flood warnings: who decides, the IMD warning or rainfall trigger, the latest safe release time for staff routes, and the stay-put provisions (food, water, bedding, phone charging) once that time has passed',
     'Rain and flood dismiss-or-shelter rule', False, False),  # CRIS-P1
    ('CRIS', 'Crisis communications, media & people support', 'Verify a staff-in-transit welfare check after any major event: a list of staff on the road or travelling, a way to reach each when mobile networks fail, and a named owner who closes it out',
     'Staff-in-transit welfare check', False, False),  # CRIS-P2
    ('CRIS', 'Natural hazards, utilities, HAZMAT, medical & pandemic', 'Verify a heat plan for guards and outdoor staff, triggered by IMD heat warnings: shaded posts, drinking water, rest cycles, shift changes and first aid for heat illness',
     'Heat plan for outdoor staff', False, False),  # CRIS-P3
    ('CRIS', 'Evacuation, shelter & life safety', "Verify a lift-rescue arrangement for power cuts and floods: automatic rescue devices where fitted, trained staff, and the lift contractor's 24-hour number at the security desk",
     'Lift-rescue arrangement', True, False),  # CRIS-P4
    ('CRIS', 'Emergency operations, incident command & liaison', 'Verify the CMT acts on official alerts (IMD, state disaster authority, NDMA Sachet, police) and checks messages forwarded on social media against them before acting or passing them on',
     'Official alerts before forwarded messages', False, False),  # CRIS-P5
    ('CRIS', 'Evacuation, shelter & life safety', "Verify crowd safety for events and festival or religious gatherings on the client's premises: capacity, entry and exit flow, barricades, stewards, police and fire permissions",
     'Crowd safety at client events', True, False),  # CRIS-P6
    ('CRIS', 'Continuity plans, recovery & vital records', 'Verify generators, fuel, UPS and main electrical panels are above the recorded flood level or protected, so back-up power survives the flood that cuts the mains',
     'Back-up power above flood level', False, False),  # CRIS-P7
    ('GRD', 'Contracts & procurement', "Verify guards receive at least the state minimum wage by bank transfer, with PF and ESIC deposited, by checking payslips, the wage register and challans against the contract, and that the client makes this check every month before paying the agency's invoice",
     'Guard wages, PF and ESIC', True, False),  # GRD-P1
    ('GRD', 'Force model, staffing, scheduling & fatigue', 'Verify every guard has a weekly day off and that no guard works more than a set number of consecutive 12-hour nights, from the attendance register',
     'Weekly off and night limits', True, False),  # GRD-P2
    ('GRD', 'Post & general orders', 'Verify post orders are written in a language each guard on that post reads, and that the guard can explain them',
     "Post orders in guards' language", False, False),  # GRD-P3
    ('GRD', 'Response & emergency duties', "Verify the agency's QRT claim is tested at least twice a year, at night, and the measured time is recorded against the contract",
     'Agency QRT tested at night', False, False),  # GRD-P4
    ('GRD', 'Selection, screening & fitness', 'Verify no guard is deployed before police verification is complete, and that "verification applied for" cases are tracked to closure',
     'Police verification before deployment', True, False),  # GRD-P5
    ('GRD', 'Force model, staffing, scheduling & fatigue', 'Verify guards are not posted alone where the post holds cash, valuables or keys to high-value areas, or that compensating controls (two-person rule, tracking, check-ins) exist',
     'No lone guard over valuables', False, False),  # GRD-P6
    ('GRD', 'Uniform, equipment & conduct', 'Verify guard cabins have shade, a fan or cooling, light, drinking water and access to a toilet, so the guard need not leave the post',
     'Guard cabin basic amenities', False, False),  # GRD-P7
    ('TRN', 'Security awareness for all staff', 'Verify awareness and training for household staff, guards, drivers and contract workers is given in a language they understand and at their literacy level, and that understanding is checked by "show me" questions, not signatures alone',
     'Training in a language understood', False, False),  # TRN-P1
    ('TRN', 'Security awareness for all staff', "Verify every new or relief household staff member, driver and contract worker receives a security induction (house rules, alarm, who may enter, how to raise the alarm) before receiving keys, codes or the family's schedule",
     'Induction before keys and codes', False, False),  # TRN-P2
    ('TRN', 'Fraud, ethics & misconduct awareness', 'Verify payment, PA and family-office staff are trained to confirm urgent money or data requests from executives or family members by calling back on a known number, whatever the channel (WhatsApp, email, voice or video)',
     'Call-back on urgent money requests', False, False),  # TRN-P3
    ('TRN', 'Physical access, tailgating & visitor awareness', 'Verify household staff and guards are trained to verify anyone claiming to be police, tax, utility or courier officials by calling the office or police station on a known number before entry, and to inform the family first',
     'Verify callers claiming official status', False, False),  # TRN-P4
    ('TRN', 'Family, household & personal security', 'Verify drivers are briefed on security: discretion about routes and timings, no sharing of family movements, vehicle checks, what to do if followed or stopped, and a duress signal',
     'Family drivers briefed on security', False, False),  # TRN-P5
    ('TRN', 'Training programme delivery & tracking', 'Verify awareness content is updated after incidents, near-misses and new local scam patterns (police and I4C advisories) within a set period, with the change recorded',
     'Awareness content updated after incidents', False, False),  # TRN-P6
    ('TRN', 'Family, household & personal security', 'Verify children of the family receive age-appropriate security briefings agreed with the parents: safe-pickup password, not sharing location or school details, what to do if approached',
     'Security briefings for children', False, False),  # TRN-P7
    ('TEST', 'Red teaming & adversary simulation', 'Obtain signed red-team authorisation and rules of engagement before any covert, pretext or insider test: scope, dates, named testers, methods, exclusions, stop conditions, the police-notification decision and a 24-hour client contact; each tester carries a copy',
     'Signed red-team authorisation', True, False),  # TEST-P1
    ('TEST', 'Red teaming & adversary simulation', 'Verify testers carry no weapons, use no force, cause no damage beyond agreed limits, and on challenge stop, identify and call the client contact',
     'Tester conduct limits', False, False),  # TEST-P2
    ('TEST', 'Red teaming & adversary simulation', 'Verify red-team evidence (photos, recordings, captured credentials or documents) is logged, held securely and returned or destroyed after the debrief, with no third-party personal data kept',
     'Red-team evidence control', True, False),  # TEST-P3
    ('TEST', 'Red teaming & adversary simulation', 'Verify staff caught out by a test are not disciplined on the test alone; results go to training and are reported by role',
     'No discipline on tests alone', False, False),  # TEST-P4
    ('TEST', 'Survey, programme & system-effectiveness verification', 'Verify a test register for every critical control (alarms, doors, cameras, generator, drills): owner, frequency, last result and open failures',
     'Critical-control test register', False, False),  # TEST-P5
    ('INV', 'Fraud, theft, misconduct & threat investigations', "Verify sexual-harassment complaints go to the POSH Internal Committee, and that security only preserves evidence (CCTV, access logs) at the committee's written request",
     'POSH complaints to Internal Committee', True, False),  # INV-P1
    ('INV', 'Case intake, opening & case management', 'Verify a written referral rule names who decides a police, EOW or CBI complaint, the loss thresholds and the time limit, including regulator-mandated reporting (e.g. RBI fraud reporting for banks), and that recent cases followed it',
     'Written police-referral rule', True, False),  # INV-P2
    ('INV', 'Case intake, opening & case management', 'Verify outside detective agencies are contracted with written limits (no pretexting, impersonation, call-detail records, bank or telecom data, or covert recording) and that their methods are checked on each report',
     'Written limits on detective agencies', True, False),  # INV-P3
    ('INV', 'Case intake, opening & case management', 'Verify a written preservation hold is issued when a case opens, suspending overwrite or deletion of relevant CCTV, access logs, email and chat until the case closes',
     'Preservation hold at case opening', False, False),  # INV-P4
    ('INV', 'Case intake, opening & case management', 'Verify investigation files and evidence hold no personal data beyond the case purpose, and are deleted or anonymised at the end of the retention period (DPDP)',
     'Case-file data minimised and deleted', True, False),  # INV-P5
    ('INV', 'Fraud, theft, misconduct & threat investigations', 'Verify an HNI household has a written routine for theft by staff: no detention, search or questioning by guards or family; prompt police complaint; CCTV and records preserved; staff searched only with consent',
     'Household staff-theft routine', True, False),  # INV-P6
    ('INV', 'Incident reports & initial response triage', 'Verify high-value household items (jewellery, watches, art, cash) are on an inventory with photographs, descriptions and serial numbers, kept off-site, so a loss can be proven and reported',
     'Valuables inventory with photographs', False, False),  # INV-P7
    ('METR', 'Corrective action & post-incident follow-up', 'Verify the client keeps one corrective-action register for audits (including past external ones), tests, incidents and exercises, with an owner, a due date set by severity, overdue items escalated, and closure only on evidence (for a failed test, a passed retest)',
     'Single corrective-action register', False, False),  # METR-P1
    ('METR', 'Security KPIs & operational metrics', 'Verify figures reported to leadership (incidents, uptime, response times, losses) can be traced to source logs on a recorded selection',
     'Reported figures traceable to logs', False, False),  # METR-P2
    ('METR', 'Business cases, budget justification & executive reporting', 'Verify the board or its audit or risk committee has reviewed security risk at least yearly, including open Critical and High actions and accepted risks, and its minutes record the decisions',
     'Yearly board security review', True, False),  # METR-P3
    ('METR', 'Business cases, budget justification & executive reporting', 'Verify the principal or family office receives a short periodic security report: incidents, open actions, staff changes, and spend against budget',
     'Periodic report to principal', False, False),  # METR-P4
    ('METR', 'Loss, incident & theft analytics', 'Verify a fall in reported incidents is checked against reporting activity (near-miss reports, patrol logs, staff surveys) before it is reported as an improvement',
     'Incident falls tested for under-reporting', False, False),  # METR-P5
    ('METR', 'Corrective action & post-incident follow-up', 'Verify repeat findings (the same finding in consecutive audits or incidents) are flagged and escalated one level above the action owner',
     'Repeat findings escalated', False, False),  # METR-P6
    ('MGMT', 'ESRM governance, risk ownership and escalation', 'Verify that any cut to a security or safety control (post, contract, system, staff or training) is approved in writing by the asset owner on a risk paper before it takes effect',
     'Control cuts approved on risk', False, False),  # MGMT-P1
    ('MGMT', 'Security strategy, structure and programme planning', "Verify the security head has direct access to the MD, the family head or the board's risk or audit committee, and meets them at least once a year without the reporting manager",
     "Security head's access to board", False, False),  # MGMT-P3
    ('MGMT', 'Procurement, contracts, vendors and consultants', 'Verify security is consulted on, and signs off, guard and security-system purchases before Purchase awards them on price',
     'Security signs off purchases', False, False),  # MGMT-P4
    ('MGMT', 'Security strategy, structure and programme planning', 'Verify a family office or promoter group runs one security programme across homes, offices, factories and family members, with one accountable head',
     'One programme across family assets', False, False),  # MGMT-P5
]

# Task number -> (code, sub-category) it now belongs to. Numbers and levels do not change.
MOVE2 = {
    **dict.fromkeys([749, 750, 751, 752, 753, 754, 755, 756, 757, 758, 759, 760, 761, 762, 763, 764, 765, 766, 767, 768, 769], ('CRIS', 'Natural hazards, utilities, HAZMAT, medical & pandemic')),
    **dict.fromkeys([1503, 1504, 1505, 1507, 1508, 1509, 1511, 1512, 1513, 1514, 1515, 1517, 1518, 1522], ('INV', 'Scene processing & evidence collection')),
    **dict.fromkeys([1506, 1510, 1516, 1627, 1628, 1629, 1630, 1631, 1632, 1633], ('INV', 'Information compromise & cyber-incident investigations')),
    **dict.fromkeys([1521], ('INV', 'Surveillance, undercover & covert operations')),
    **dict.fromkeys([1525], ('INV', 'Forensic examination requests & laboratory submission')),
    **dict.fromkeys([1634], ('INV', 'Case intake, opening & case management')),
    **dict.fromkeys([1635], ('INV', 'Investigation method, analysis & open-source intelligence')),
    **dict.fromkeys([1393, 1394], ('INV', 'Scene processing & evidence collection')),
    **dict.fromkeys([1638, 1639, 1640, 1641, 1642, 1643, 1644], ('GOV', 'Mergers, acquisitions & international expansion')),
    **dict.fromkeys([1681, 1682], ('CRIS', 'Continuity plans, recovery & vital records')),
    **dict.fromkeys([1686], ('CRIS', 'Crisis communications, media & people support')),
    **dict.fromkeys([1645], ('ACC', 'Key & lock control')),
    **dict.fromkeys([1821], ('ACC', 'Entry screening & contraband control')),
    **dict.fromkeys([1646], ('GRD', 'Force model, staffing, scheduling & fatigue')),
    **dict.fromkeys([1713], ('GRD', 'Patrols & inspections')),
    **dict.fromkeys([1728], ('EXEC', 'Motorcade, vehicles & security drivers')),
    **dict.fromkeys([1775], ('METR', 'Investment appraisal & cost-effectiveness')),
    **dict.fromkeys([1196], ('BLDG', 'Zoning, lobby & interior access layering')),
    **dict.fromkeys([1220], ('CRIS', 'Active threat & bomb threat')),
    **dict.fromkeys([1323], ('CRIS', 'Training, drills & exercises')),
    **dict.fromkeys([1354, 1360], ('CRIS', 'Natural hazards, utilities, HAZMAT, medical & pandemic')),
    **dict.fromkeys([2588], ('INV', 'Cross-filed from other categories')),
    **dict.fromkeys([2594], ('MGMT', 'Budget, business case and ROI')),
    **dict.fromkeys([2597], ('EXEC', 'Residential & executive site protection')),
    **dict.fromkeys([2598, 2599], ('EXEC', 'Close-protection posture & protective operations')),
    **dict.fromkeys([2601], ('INFO', 'IT, cyber & electronic-media safeguards')),
    **dict.fromkeys([2547], ('GRD', 'Training & certification')),
    **dict.fromkeys([4037], ('SITE', 'Vehicle barriers & blast standoff')),
    **dict.fromkeys([4038, 4039], ('SITE', 'CPTED & layered defence')),
    **dict.fromkeys([4040], ('SITE', 'Parking & vehicle access')),
    **dict.fromkeys([4041, 4097], ('ACC', 'Zoning & entry-point access rules')),
    **dict.fromkeys([4103, 4150], ('EXEC', 'Close-protection posture & protective operations')),
    **dict.fromkeys([4099, 4144], ('CRIS', 'Active threat & bomb threat')),
    **dict.fromkeys([4147], ('GOV', 'Contracts, consultants & third-party engagement')),
}

# Duplicates: removed task -> the copy that stays (an exception to D17). The last three were found in the recheck the
# same day: 2115 is word for word 377; 4203 and 4250 were new but repeat 1298 and 3408. NEW keeps them so numbers hold.
DUPLICATE = {733: 731, 1519: 913, 1816: 1801, 2206: 1925, 2484: 2312, 3498: 3971, 3667: 2271,
             2115: 377, 4203: 1298, 4250: 3408}
