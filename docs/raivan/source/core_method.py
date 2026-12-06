"""RAIVAN Core Method tasks: how a RAIVAN auditor runs an audit.

These rows are RAIVAN additions and do not come from the source manuals.
They sit on their own "Core method" sheet, so they never change the 4,181 client audit-task count.

Add a row only after its lesson has been approved (see curriculum/RAIVAN_Curriculum_Guide.md).
Each row is (id, task, lesson, level, related catalogue task ids).
"""

CORE = [
    ("CORE-01", "Confirm the engagement model and scope in writing before any work starts", "C-01", "L2", "27, 28"),
    ("CORE-02", "Filter the catalogue to the client's applicable sub-categories, and record why each excluded sub-category does not apply", "C-01", "L2", ""),
    ("CORE-03", "List the Legal-flagged tasks in scope and get counsel's clearance before fieldwork", "C-01", "L2", "Flags column"),
    ("CORE-04", "Assign every task in scope to an L1, L2 or L3 owner", "C-01", "L2", ""),
    ("CORE-05", "Run and record a conflict-of-interest check for every team member before accepting an engagement", "C-04", "L2", "62, 69"),
    ("CORE-06", "Store client data only on RAIVAN-issued encrypted devices, and send reports only by hand or by encrypted channel to named recipients", "C-04", "L1", "846, 1561"),
    ("CORE-07", "At closure, return or delete client data as the contract requires, and record the date and method", "C-04", "L2", "9"),
    ("CORE-08", "Complete a desk study (lawful OSINT, crime data, hazards, client footprint) before the first site visit", "C-05", "L1", "300, 452, 940, 2986"),
    ("CORE-09", "Send a document request list under NDA at least one week before fieldwork, and log each document received and each one missing", "C-05", "L2", "28"),
    ("CORE-10", "Prepare a one-page audit plan (scope, sub-categories, schedule, team, authorised tests, risks) and have it approved by the Lead Auditor", "C-05", "L2", "417, 3553"),
    ("CORE-11", "Schedule both day and night site visits, including at least one shift change", "C-05", "L2", "3510"),
    ("CORE-12", "Brief the whole team on the plan, roles, legal limits and safety before fieldwork", "C-05", "L2", ""),
    ("CORE-13", "Record every observation at the time, with task ID, date, time, location, evidence reference and auditor initials", "C-06", "L1", "971, 3099"),
    ("CORE-14", "Close every task in scope with a status (Compliant, Partly compliant, Non-compliant, Not applicable, Not verified) and its evidence, and record the reason for N/A and Not verified", "C-06", "L1", ""),
    ("CORE-15", "Photograph only with client consent, mask faces and any personal data not needed, and keep a photo log", "C-06", "L1", "985, 3096, 3099"),
    ("CORE-16", "Report life-safety and Critical findings to the client contact immediately", "C-06", "L1", ""),
    ("CORE-17", "Hold a daily team wash-up to pool evidence and re-plan Not-verified tasks", "C-06", "L2", ""),
    ("CORE-18", "Interview each role in scope (management, supervisors, guards from every shift, front-line or household staff) privately, away from their supervisor, in their own language", "C-07", "L1", "3304, 3306"),
    ("CORE-19", "Open every interview by stating your name, RAIVAN, the purpose, that it is voluntary, and how the notes will be used", "C-07", "L1", "190"),
    ("CORE-20", "Test guard knowledge with \"show me\" and \"what would you do if\" questions tied to the post orders", "C-07", "L1", "3325"),
    ("CORE-21", "Corroborate every interview claim used in a finding against an observation, a document or a test", "C-07", "L1", "3291"),
    ("CORE-22", "Grade every Non-compliant and Partly compliant task Critical, High, Medium or Low on the RAIVAN likelihood × impact matrix, with a one-line written reason", "C-08", "L2", "391, 392"),
    ("CORE-23", "Map findings that combine into a path to the principal or a critical asset, and grade the path as one finding", "C-08", "L2", "459, 470"),
    ("CORE-24", "Record the root cause (people, process, technology or oversight) of every High and Critical finding, and group findings that share a cause", "C-08", "L2", "461, 2946"),
    ("CORE-25", "Have the Lead Auditor review and calibrate every grade before the report is written", "C-08", "L2", "3693"),
    ("CORE-26", "Write every finding in five parts: Condition, Standard, Cause, Consequence (with grade and reason), Corrective action (with owner and due date)", "C-09", "L2", "3602, 3690"),
    ("CORE-27", "Write the executive summary last: the bottom line, counts by grade, top risks in business terms, root-cause themes, what works, and the decisions needed", "C-09", "L2", "3058"),
    ("CORE-28", "State the scope, method, record selections and every Not-verified task with its reason in the report", "C-09", "L2", ""),
    ("CORE-29", "Have the Lead Auditor sign the report only after checking that every finding traces to recorded evidence", "C-09", "L2", "3690"),
    ("CORE-30", "Hold an exit meeting with the client contact at the end of fieldwork, so no finding in the report is a surprise", "C-10", "L2", ""),
    ("CORE-31", "Send the draft report for a factual-accuracy check only; correct facts proven wrong, and never change a grade or remove a finding on request", "C-10", "L2", "3793"),
    ("CORE-32", "Brief the decision-maker in person, Critical and High findings first, each with its evidence and corrective action", "C-10", "L2", "4187, 3691"),
    ("CORE-33", "Keep a corrective-action tracker (number, owner, due date, status), and close an action only on RAIVAN evidence that the fix works", "C-10", "L2", "3609, 3610"),
    ("CORE-34", "Record every risk acceptance in writing, signed and dated by the decision-maker, with a review date", "C-10", "L2", "388"),
    ("CORE-35", "Hold a scoping conversation with the decision-maker (who's who, why now, assets, sites, success, constraints) before writing any proposal", "C-11", "L2", "28"),
    ("CORE-36", "Recommend one engagement model in the proposal, and state why it fits the client's need", "C-11", "L2", ""),
    ("CORE-37", "Base every pitch and proposal on the client's stated need and verified threats; never use incidents as hooks, name other clients or promise safety", "C-11", "L2", "3584, 3596"),
]
