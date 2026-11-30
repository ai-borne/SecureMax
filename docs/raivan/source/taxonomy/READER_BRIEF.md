# Reader brief — security audit task extraction

## Goal
We are building a COMPLETE catalogue of every task a professional physical-security audit / assurance firm
performs, examines, recommends, designs, tests, trains, investigates or reports on — drawn only from your
assigned manual. Completeness matters more than elegance: the client wants 100% of the tasks.

## How to read (mandatory)
1. Read your assigned file with the Read tool in consecutive chunks of 200 lines (offset 1, 201, 401, ...)
   until you reach the last line. Do NOT skip, skim or sample. Do not use grep as a substitute for reading.
2. After EVERY chunk, append that chunk's findings to your RAW file (path given in your prompt) using Bash
   (`cat >> RAW <<'EOF' ... EOF`), so nothing is lost if your memory is compressed. Start each chunk block with
   `## Lines A-B`. If a chunk has no tasks, write `## Lines A-B — no tasks (reason: e.g. history/theory)`.
3. The files are READ-ONLY. Never modify anything under cpp-pdfs.

## What counts as a task
An actionable thing an audit firm would DO or CHECK at a client: assess X, inspect Y, verify Z, test W,
recommend/design a control, write/review a plan or policy, train/brief someone, investigate, measure, report,
follow up. Convert descriptive text into the implied audit check, e.g. "Lighting should allow facial
identification at entrances" -> "Verify entrance lighting is sufficient for facial identification".
Include checklist items, sample-policy clauses, appendix checklists, and test procedures — these are rich.
Skip pure history, theory, definitions, case-study narrative and general business/management teaching
UNLESS it implies a concrete check (e.g. leadership theory -> skip; "security budget should be justified with
a business case" -> keep as a task).

## Entry format (one line each)
`- [CODE] <task in imperative form, specific, <=25 words> (L<line>)`

## Category codes (use these; propose new ones as `[NEW: name]` only if nothing fits)
- GOV  Engagement scoping, authorisation, methodology, stakeholders, legal/regulatory & standards compliance
- RISK Threat, asset, vulnerability & risk assessment (asset valuation, likelihood/impact, DBT, risk ranking)
- SITE Site, perimeter & environmental design (CPTED, boundary, landscaping, lighting, standoff, parking, blast)
- BLDG Building & structural hardening (doors, windows, locks, walls, roofs, safe rooms, vaults, high-rise)
- ACC  Access, visitor, key, credential, delivery & material/shipping control
- TECH Electronic security systems (CCTV, intrusion alarms, ACS, control room, power/network, integration, lifecycle & maintenance)
- GRD  Guard force / security officers (selection, training, post orders, supervision, contracts, use of force, weapons, reports)
- PERS Personnel security & insider threat (screening, vetting, termination, workplace violence, substance abuse, dishonesty)
- INFO Information asset protection, privacy, OPSEC, IT-physical, disposal, IP/counterfeiting, TSCM
- EXEC Executive / principal protection, travel & meeting security
- CRIS Emergency response, crisis management, business continuity, BIA, EOC, drills, crisis comms, family support
- INV  Investigations & due diligence (incident, theft/fraud, undercover, interviews, evidence, reports, testimony)
- TEST Testing & verification (penetration/intrusion tests, alarm/response tests, exercises, audits of controls)
- METR Metrics, findings reporting, cost-effectiveness/business case, corrective-action follow-up
- MGMT Security programme management, policy, ESRM governance, budgeting, ethics, organisation
- TRN  Security awareness & training of staff/family/management (non-guard)

## Final deliverables (after the last chunk)
A. Write a CONSOLIDATED file (path given in your prompt): grouped under a `## CODE — name` heading per
   category, with near-duplicates within your manual merged into one entry that lists all line refs,
   e.g. `- Verify ... (L120, L884, L2301)`. Keep every distinct task — merge only true duplicates.
B. Your final reply to the coordinator must be SHORT (<=250 words) and contain only:
   - last line number read and total line count of the file (they must match — confirm full coverage);
   - total RAW entries and total CONSOLIDATED entries;
   - entry count per category code;
   - any `[NEW: ...]` categories you proposed and why;
   - any line ranges you could not read or were unsure about (Fail loud — never hide gaps).
   Do NOT paste the task list into your reply; the coordinator reads your files.
