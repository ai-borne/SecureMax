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
]
