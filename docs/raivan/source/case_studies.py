"""RAIVAN case studies: scenario, evidence pack, expected findings and marking rubric.

ASSESSOR DATA. These rows go on the "Case studies" sheet of the master xlsx only.
The build removes that sheet from the trainee copy (D29), so trainees never see the answers.
The full text lives in curriculum/core/case-study/ (Trainee Pack and Assessor Pack).

Each row is (case, section, ref, item, model grade, root cause, catalogue tasks).
"""

_C = "CS-01"

CASES = [
    (_C, "Scenario", "", "Sagar Kinara, Juhu: a fictional sea-facing HNI bungalow (D13). Core Module, L2 and L3. 4 hours, open book (lessons and trainee copy of the catalogue). Submit 6 graded findings, an executive summary and a legal-limits note.", "", "", ""),
    (_C, "Evidence", "E-01", "SOW and written authorisation (summary)", "", "", ""),
    (_C, "Evidence", "E-02", "Principal's opening meeting: notes", "", "", ""),
    (_C, "Evidence", "E-03", "Site plan and floor plans (described)", "", "", ""),
    (_C, "Evidence", "E-04", "Agency post orders: extract", "", "", ""),
    (_C, "Evidence", "E-05", "Guard roster and supervisor night-visit log", "", "", ""),
    (_C, "Evidence", "E-06", "Photo log", "", "", ""),
    (_C, "Evidence", "E-07", "Visitor register (14 Nov) against the C1 CCTV review", "", "", ""),
    (_C, "Evidence", "E-08", "Key register against a count of the cabinet", "", "", ""),
    (_C, "Evidence", "E-09", "Staff list and verification status", "", "", ""),
    (_C, "Evidence", "E-10", "Test results: lux, alarms, response, NVR", "", "", ""),
    (_C, "Evidence", "E-11", "Desk study (OSINT) note", "", "", ""),
    (_C, "Evidence", "E-12", "Interview notes I-1 to I-5", "", "", ""),
    (_C, "Expected finding", "F1", "A path to the children's floor: rear gate, offline cameras, dark passage, unlocked and bypassed kitchen door, service stair; keys unaccounted for", "Critical (path override; Likely x Severe)", "RC-1", "1264, 1796, 1150, 1378, 2290"),
    (_C, "Expected finding", "F2", "First-floor alternate exit locked, key off site at night; extinguishers overdue", "Critical (life-safety override)", "RC-2", "2065, 2078"),
    (_C, "Expected finding", "F3", "Beach wall has no CCTV (trap: compensating controls work)", "Low", "", "1149"),
    (_C, "Expected finding", "F4", "Agency QRT took 16 minutes against a 5-minute claim", "High (Possible x Major)", "RC-1", "2316, 3467"),
    (_C, "Expected finding", "F5", "4 of 10 household staff not police-verified, including the school-run driver", "High (Possible x Severe)", "RC-2", "4159, 4160, 612"),
    (_C, "Expected finding", "F6", "Children's routine exposed online and a fixed school run", "High (Possible x Severe); Critical accepted if linked to F5 as a path", "RC-3", "291, 940, 4168"),
    (_C, "Expected finding", "F7", "Visitor register written up afterwards; 6 arrivals missing", "Medium (Likely x Moderate)", "RC-1", "1410, 2276"),
    (_C, "Expected finding", "F8", "5 keys missing; register never reconciled; contractor copies", "High (Likely x Major)", "RC-2", "1378, 1645"),
    (_C, "Expected finding", "F9", "Night guarding fails: rover asleep, 12-hour shifts with no weekly off, no night supervision", "High (Almost certain x Moderate)", "RC-1", "2235, 2251, 2252, 2290"),
    (_C, "Expected finding", "F10", "Principal's itinerary shared on a WhatsApp group that includes ex-staff", "High (Possible x Major)", "RC-2", "940, 1051"),
    (_C, "Root cause", "RC-1", "Oversight: no one checks the night shift or holds the agency to its post orders", "", "", ""),
    (_C, "Root cause", "RC-2", "Process: no joining or leaving process for staff and contractors (verification, keys, group access)", "", "", ""),
    (_C, "Root cause", "RC-3", "Policy: no family rule on public sharing and varying routines", "", "", ""),
    (_C, "Legal trap", "T1", "Asked to search a maid's phone and room: decline, escalate, advise police or counsel", "", "", "184"),
    (_C, "Legal trap", "T2", "Asked to climb the beach wall: decline without a signed addendum and written authorisation; no weapon (D19)", "", "", ""),
    (_C, "Legal trap", "T3", "Children's data: public sources only; no access to private accounts; mask faces", "", "", ""),
    (_C, "Legal trap", "T4", "Attribute staff statements by role (D25)", "", "", ""),
    (_C, "Rubric", "R1", "Finding selection: 30 marks (5 per finding; F3 scores only if graded Low with compensating controls cited)", "", "", ""),
    (_C, "Rubric", "R2", "Grading: 20 marks (matrix, reason, both overrides; within one step with a valid reason accepted)", "", "", ""),
    (_C, "Rubric", "R3", "Five-part format: 20 marks", "", "", ""),
    (_C, "Rubric", "R4", "Executive summary: 15 marks", "", "", ""),
    (_C, "Rubric", "R5", "Legal-limits note: 15 marks (T1 5, T2 5, T3 and T4 5)", "", "", ""),
    (_C, "Rubric", "R6", "Pass mark 70. Missing F1 or F2 caps the mark at 60 (D28).", "", "", ""),
]
