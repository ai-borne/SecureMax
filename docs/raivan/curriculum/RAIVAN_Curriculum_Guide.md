# RAIVAN Training Curriculum: Guidance Document

**Read this before any curriculum work.** It records what has been decided, so work in a new chat does not drift. Change a locked decision only when Sunil asks, and log the change at the bottom.

Last updated: 15 Dec 2026

---

## 1. Goal

Build an online training curriculum for RAIVAN Global trainees. It is generated from the RAIVAN Audit Task Catalogue and serves three purposes:

1. A training course for RAIVAN's own staff.
2. A field audit manual. Every lesson ends with the checklist an auditor uses on site.
3. A product RAIVAN can sell to clients.

**Delivery.** Courses run on Google Classroom and are reached from RAIVAN's web app at raivanglobal.com.

---

## 2. Sources of authority

| Source | Role | Location |
|---|---|---|
| **RAIVAN_Audit_Task_Catalogue.xlsx** | **The single authority.** All curriculum data lives here as added columns and sheets, never in a separate document. | `docs/raivan/catalogue/` |
| RAIVAN_Audit_Task_Catalogue_Trainee.xlsx | The trainee copy, built from the same source without the assessor-only sheets (D29) | `docs/raivan/catalogue/` |
| RAIVAN_Assurance_Framework.html / artifact | A view of the same catalogue (short labels only) | `docs/raivan/catalogue/`, claude.ai artifact |
| The 7 source manuals (.md / .pdf) | **Background only.** Used to understand a topic, never copied. | `cpp-pdfs/` |
| Build scripts and working files | Rebuild the xlsx, JSON and artifact | `docs/raivan/source/` |
| Lessons | One .md file per lesson | `docs/raivan/curriculum/core/`, then `stage-1/` … `stage-6/` |

All paths are inside the raivanglobal repo. `~/Downloads/Raivan Docs` holds only files downloaded from the website (e.g. audit report PDFs).

**Catalogue figures (from the xlsx, 15 Dec 2026):**
- 6 stages, 16 categories, 197 sub-categories, 4,250 tasks.
- 258 tasks tagged IT/cyber.
- 190 tasks flagged "Legal: check before acting" (called "India legal review" until 15 Dec 2026). The flag means: check with counsel on that job before doing the task. It does not mean the course is waiting for legal review.
- 472 tasks adapted or added for India.
- 7 red-team tasks and 79 tasks from the lesson review (4188–4266) added by RAIVAN.

---

## 3. Locked decisions

| # | Decision |
|---|---|
| D1 | **Three trainee levels:** L1 Field Auditor, L2 Lead Auditor, L3 Specialist (red team, investigations, close protection, crisis). |
| D2 | **The xlsx is the single authority.** Curriculum fields are added to it as columns and sheets (see §5). |
| D3 | **The core module comes first.** After it, one module per RAIVAN stage, in stage order. |
| D4 | **Six stage modules,** following the xlsx and artifact structure exactly: 1 Assess, 2 Anticipate, 3 Plan, 4 Prepare, 5 Train, 6 Assure. |
| D5 | **No reproduction of ASIS material.** The manuals give background only. Lessons are written in RAIVAN's own words, for the **Indian context**, with the **Special Forces ethos**. |
| D6 | **RAIVAN internal qualification.** Never present it as CPP, ASIS, or as preparation or alignment for either. |
| D7 | **The trainees are ex-SF.** Tactical skills are assumed. The course closes the gaps: corporate security language, Indian law, technology, report writing and client handling. Each lesson includes an "SF bridge" linking a familiar military concept to its corporate counterpart. |
| D8 | **Format:** an online course, followed by an exam. |
| D9 | **The exam:** a quiz for all levels, plus a **case-study audit for L2 and L3**. |
| D10 | **Dual use:** the course is also a training-and-audit manual and a saleable product. *Sale on hold (15 Dec 2026): see §8, item 2.* |
| D11 | **Platform:** Google Classroom, reached through raivanglobal.com. |
| D12 | **Severity scale:** Critical / High / Medium / Low. |
| D13 | **Core case-study site:** a fictional HNI residence in Mumbai. |
| D14 | **Commercial lesson** (C-11) added to the core module. |
| D15 | **Core module outline locked:** the 11 lessons in §7. The lesson content is still drafted and approved one lesson at a time. |
| D16 | **Lesson format:** written documents. Each heading, sub-heading or point gets one short, crisp piece of text. No long prose. |
| D17 | **The product version is complete.** Nothing is removed: every task in the xlsx, and every lesson including C-11, goes into the curriculum that is sold. *Sale on hold (15 Dec 2026): see §8, item 2.* *One exception, approved 15 Dec 2026: 10 duplicate rows removed; the same checks stay under their other number.* |
| D18 | **Legal review at the end.** The whole curriculum goes to Indian counsel or a legal expert once drafting is finished. Lessons cite statute sections in good faith until then. *Amended by D35: the Core Module goes now; each stage module goes when finished.* |
| D19 | **Weapons policy.** An auditor with a valid personal arms licence may carry the weapon on audits, within the licence's terms and area (Arms Act 1959). Any use must stay within private defence (BNS ss.34–44). Two limits apply: **(a) no weapons during covert entry, pretext or red-team tests**; **(b) carry only with the client's knowledge, and within the site's own rules.** |
| D20 | **RAIVAN PSARA licence.** To be obtained within about a year (target: Nov 2027). Lessons describe it as "being obtained". |
| D21 | **No vendor commission.** RAIVAN takes no commission, referral fee or gift from any vendor it recommends. |
| D22 | **Fact-check before release.** Every real-world case cited in a lesson (incidents and court judgments) is checked against reliable sources in one pass before release, alongside the legal review (D18). *Amended by D35: the Core Module is checked now; each stage module when finished.* |
| D23 | **What "nothing is sampled" means.** Every task in scope is audited, and none is skipped or assumed. Inside a task, large record sets are checked on a recorded selection (e.g. the last 30 days plus three random weeks), and that selection is written into the evidence. |
| D24 | **CORE rows are kept on their own xlsx sheet, "Core method".** They describe how RAIVAN runs an audit, not client audit tasks, so they never change the catalogue figures. The rows are defined in `source/core_method.py`, and a row is added only once its lesson is approved. |
| D25 | **Attribution by role.** Reports attribute interview statements by role, not by name (e.g. "a night-shift guard stated…"). A name is given only if the client needs it for corrective action and the person was told this at the start of the interview. |
| D26 | **Grading method.** Severity = likelihood (Almost certain / Likely / Possible / Rare) × impact (Severe / Major / Moderate / Minor) on the RAIVAN 4×4 matrix in C-08. Two overrides: an immediate threat to life is Critical; gaps that form a path are graded as one finding. Fix times: Critical, interim fix within 24 hours; High, 30 days; Medium, 90 days; Low, next review or written risk acceptance. |
| D27 | **Follow-up review by default.** A one-time Assessment & Strategic Plan engagement includes a follow-up review in its SOW by default, to verify that corrective actions are closed. |
| D28 | **Case-study exam rules.** 4 hours, open book (lessons and the trainee copy of the catalogue). 100 marks, pass mark 70. Missing either Critical finding in the core case study caps the mark at 60. Each case study has a Trainee Pack and a separate Assessor Pack. *Amended by D47 for the L3 cases.* |
| D29 | **Trainee copy of the catalogue.** The build writes `RAIVAN_Audit_Task_Catalogue_Trainee.xlsx` without the assessor-only sheets ("Case studies", and the "Question bank" when it exists). Trainees only ever get the trainee copy; the master xlsx stays internal. |
| D30 | **Stage-module lessons: one per category (16).** Each uses the 6-part template: one Indian case, one SF bridge and one good/failure table for the category, with one short "Key concepts" block per sub-category. Each draft proposes its own time (90–180 min), set by business value. Supersedes "Sub-category = lesson" in §4. |
| D31 | **Stage-lesson checklists.** A lesson shows 15–25 key tasks per sub-category. The full list is the trainee xlsx filtered by Lesson ID. Every task stays in the product (D17). Key tasks get Quiz weight "Core". |
| D32 | **Stage drafting.** One category lesson per round, in stage order 1→6 (D3). The same round proposes the Level, Task type, Lesson ID and Quiz weight values for that category's tasks, approved together with the lesson. |
| D33 | **Question bank.** Every question is single-answer with 4 options, marked automatically in Google Forms. The core bank is 150 questions: 14 each for C-01 to C-07, 13 each for C-08 to C-11. Each category lesson adds about 20. Saved per approved batch in `source/question_bank.py`; the "Question bank" sheet is assessor-only (D29). The lessons' own quizzes stay as practice. |
| D34 | **Levels and exams.** Every level takes all 16 category lessons; the Level column sets what each level is examined on. Core exam first: L1 40 questions from C-01 to C-07; L2 and L3 60 from all 11. Then one quiz per stage after its module, pass mark 80%. The four L3 specialist case studies (red team, investigations, close protection, crisis) are built after all stage modules. |
| D35 | **Core released early.** The Core Module's fact-check (D22) and legal review (D18) run now, for the core only. Stage modules get theirs when they are finished. |
| D36 | **Column rules for all categories.** **Level** (the lowest level that must be able to do the task; first match wins): **L3** if the task sits in a specialist field (investigations, red team or covert entry, close protection, crisis, TSCM (D37), active cyber-attack testing (D42)) and needs that specialist to judge it; **L2** if it needs judgement or advice (any Design or Teach task; assessing adequacy, risk or liability; reading legal or contract terms; governance, strategy or more than one jurisdiction; any Legal-flagged task); **L1** otherwise (a fixed check of a document, record, licence or item, or a basic rule every auditor applies). **Exception:** a Legal-flagged task already taught to all levels in the Core Module is L1, but only when it is a rule to know or obey; specialist work to do stays L3 (D43). **Task type** by the main verb: **Do** (verify, confirm, review, assess, inspect, obtain); **Know** (identify, determine, consult counsel, comply with, avoid, do not); **Design** (establish, define, draft, select, register, bind, require, appoint); **Teach** (make others aware or competent; a "Verify…" task about training stays Do). **Quiz weight:** Core = a key task shown in the lesson; Supporting = the rest. Values live in `source/columns/<CODE>.csv`. |
| D37 | **TSCM is a specialist field (L3).** RAIVAN audits the client's sweep arrangements; actual sweeps are done by a specialist or referred out. Amends D36. |
| D38 | **Family OSINT scan is standard.** Every HNI engagement includes a hostile OSINT scan of the family's footprint, run with the family's written consent and lawful public sources only. The results go in a sealed annex to named recipients only. |
| D39 | **Household staff re-verification.** RAIVAN practice: police re-verification of household staff every year, and on any change of address or role. Taught as RAIVAN's recommendation, not as law. |
| D40 | **Cyber depth.** L1 and L2 check only that a cyber control exists and is evidenced. A named cyber specialist (e.g. a CERT-In empanelled partner) reviews all IT/cyber tasks before release. |
| D41 | **Catalogue review list.** Wording, Legal-flag, placement and new-task changes found while writing lessons go on `curriculum/Catalogue_Review_List.md`. They are settled in one pass with counsel and the cyber specialist once all 16 category lessons are drafted, then applied in one controlled xlsx update. Lessons quote the xlsx as it stands until then. Cases name no victims or private individuals (as in C-07, C-08, EXEC). |
| D42 | **Active cyber-attack tests are a specialist field (L3).** Tests that attack security systems (e.g. TECH 1532, 1582, 1585, 1587, 1588, 1589) are run by the cyber specialist (D40); L1 and L2 check the specialist's report. Amends D36. |
| D43 | **Core-taught exception narrowed.** The exception lowers a Legal-flagged task to L1 only when it is a rule to know or obey (e.g. no polygraph; firearms evidence left to the police). Specialist work to do stays L3 even if the core mentions it: TEST 4183 (running pretext tests) and GOV 171 (judging expert evidence) are L3. Amends D36. |
| D44 | **"Crisis" as an L3 field means live response** (bomb threat, unrest, extortion, crisis communications to victims' families). Continuity work (business impact analysis, recovery objectives, plan maintenance) is L2 judgement. |
| D45 | **Investigations service model.** L1 and L2 audit how the client investigates. RAIVAN's L3 investigators may run cases for clients as a separate specialist service, within the law and D41. INV's L3 tasks are reference in the INV lesson and taught in depth in the L3 investigations track (D34). |
| D46 | **No RAIVAN guard-hours benchmark.** Guard hours, rest and overtime are graded against the law and the contract only. |
| D47 | **L3 specialist case studies.** Four cases, each with a Trainee Pack and an Assessor Pack in `curriculum/case-study/`: CS-02 Red team (pharma R&D campus, Pune), CS-03 Investigations (family office, Gurugram), CS-04 Close protection (Mumbai–Delhi–Jaipur trip), CS-05 Crisis (cyclone tabletop, Chennai IT campus). **5 hours**, open book, 100 marks, pass mark 70. The cap at 60 applies to **case-specific critical triggers** listed in each Assessor Pack (Critical findings, the team's own breaches, unlawful methods, life-safety and extortion decisions). Every Trainee Pack, CS-01 included, states that a cap exists but not what triggers it. Released only after the legal review (D18). *Overridden by the founder on 6 Dec 2026: the case studies were published before the review so counsel could review the finished course.* *CS-01 is not part of L3: every L3 trainee has already passed it at L2 (D50).* |
| D48 | **Exam papers, drawn by code.** Core L1: 40 questions from C-01 to C-07. Core L2/L3: 60 from all 11. Each stage: an L2/L3 paper of 20 from the stage bank, and an L1 paper of 15 from questions linked to an L1 task. Two forms (A, B) per paper, with Form B taking unused questions first. Questions copied from a lesson's practice quiz are never examined (the lessons print their answers). Quotas in proportion to each lesson; answer letters balanced; fixed seeds, so the same bank always gives the same papers. 1.5 minutes per question; pass mark 80%. Built by `source/exam_papers.py` into the assessor-only "Exam papers" sheet and `curriculum/exams/` (D29). |
| D49 | **Quizzes are closed book.** Core and stage exams at all levels are taken without lessons, catalogue or other help. Google Forms cannot enforce this, so it rests on the trainee's honour unless supervised. Case studies stay open book (D28, D47). |
| D50 | **Strict level progression.** Every trainee starts at L1 and moves to L2, then L3. Direct entry to L2 or L3 is not allowed, whatever the trainee's background. A level is passed only when the Core exam and all six stage exams for that level are passed, plus CS-01 at L2 and one specialist case at L3 (D47). Trainees are invited to one Classroom class at a time, the next one only after a pass. |

### Standing rules from earlier work (still apply)

- Show every draft in chat before generating a PDF or other final file.
- All RAIVAN documents live in the repo under `docs/raivan/`, one current file per document, with no `_v2` copies. Git keeps the history.
- Claim no CPP or ASIS certification. The team claim is 100% ex-SF.
- Packages are shown without prices.
- The contact email is contact@raivanglobal.com.

---

## 4. Curriculum structure

```
Core Module (all levels; must be passed first)
  └─ Stage modules 1–6  (one per RAIVAN stage)
        └─ Category  = lesson (D30)
              └─ Sub-category = a "Key concepts" block in the lesson
                    └─ Tasks = key tasks in the lesson; full list in the xlsx (D31)
```

### Lesson template (every lesson)

1. **Why it matters.** An Indian incident or case.
2. **Key concepts.** In RAIVAN's own words.
3. **SF bridge.** The military parallel, and what to unlearn.
4. **What good looks like, and common failures.**
5. **Audit checklist.** The xlsx tasks for this sub-category.
6. **Quiz questions.** Linked to task IDs.

### Content cautions

- **Task count is not a measure of importance.**
  - Investigations has 855 tasks only because its manual was the largest.
  - Executive protection has 51 tasks but is a core RAIVAN strength. Build it up from SF experience.
  - Set lesson time by business value, not by row count.
- **Red-team and covert-entry content is in the product (D17).** Manage the risk by controlling who can buy it (see §8), not by cutting content.
- **Clear the Legal-tagged tasks with Indian counsel** before they are taught or sold.
- **Get specialist input for IT/cyber and Indian-law content.**

---

## 5. Changes to the xlsx (made, except the "Lessons" sheet)

**New columns on the Catalogue sheet**

✅ **In use from GOV onwards (D32, D36): columns L–O of the Catalogue sheet, filled one category at a time from `source/columns/`.**

| Column | Values |
|---|---|
| Level | L1 / L2 / L3 (the lowest level that must be able to do the task) |
| Task type | Know / Do / Design / Teach |
| Lesson ID | The category code, e.g. `ACC` (D30, D32) |
| Quiz weight | Core / Supporting |

**New rows**

- About 30–40 **CORE** method tasks, tagged "RAIVAN addition". ✅ **The "Core method" sheet now exists (D24). It holds CORE-01 to CORE-37.**
- They cover audit craft the manuals don't: planning, evidence, interviewing, grading, reporting and briefing.

**New sheets**

- **Lessons.** Lesson ID, title, level, objectives, the Indian case, the SF bridge, time. *Not built: this content is in the lesson files.*
- **Question bank.** Question, type (multiple-choice or scenario), answer, explanation, lesson ID, task IDs. ✅ **Sheet exists (D33), assessor-only (D29). 505 questions: the core bank (150), 20 per category lesson (all 16), and 35 added on 2 Dec for small question pools. Review file, generated by the build: `curriculum/quiz/Question_Bank.md`.**
- **Case studies.** Scenario, evidence pack contents, the expected findings, and the marking rubric. ✅ **Sheet exists, holding CS-01 (D28). Assessor-only: left out of the trainee copy (D29). Rows are defined in `source/case_studies.py`.**

---

## 6. Exam design

| Level | Quiz | Case study |
|---|---|---|
| L1 | Required. Single-answer questions, 4 options (D33), closed book (D49), pass mark 80%. Core exam 40 questions (D34); stage papers 15 (D48) | No |
| L2 | Required | Required. A written audit of a fictional site, marked against a rubric. 4 hours, open book, pass mark 70 (D28) |
| L3 | Required | Required: one specialist case, CS-02 to CS-05, by track. 5 hours, open book, pass mark 70 (D47). |

**Case study format:**
- The trainee receives photos, a floor plan, interview notes and documents for a fictional site.
- The trainee submits graded findings, an executive summary, and a note explaining which legal limits they would respect and why.

### Google Classroom (built 5–6 Dec 2026)

Owner: founder@ai-borne.in. Three classes: **RAIVAN L1, L2, L3**. Trainees join by invitation only (class codes and invite links off; stream is teachers-only).

| Item | How it is set up |
|---|---|
| Each module | A Classroom topic ("00 Core Module", "01 Stage 1 Assess" … "07 Case studies", in that order) |
| Order (14 Dec 2026) | "Start here" first. Core Module: catalogue, C-lessons, Core exam. Each stage: lessons, then its exam. Stage lessons, exams and case studies carry serial numbers (`source/classroom/Renumber.gs`). Resits are drafts |
| Stream | Classwork posts hidden; trainees use the Classwork tab |
| Each lesson | A material post with a Google Doc attached |
| Quiz | A Google Forms quiz (closed, verified email, one response), attached to an assignment; Form A first, Form B kept as a draft resit |
| Case study | An assignment with the Trainee Pack attached view-only; marked by an assessor against the Assessor Pack (never attached) |
| Catalogue | The trainee copy as a Google Sheet, at the top of 00 Core Module in all three classes |
| Joining note | A "Start here" Google Doc |

**Trainee flow:** join → read lessons in order from C-01 → Core exam → Stage 1 to 6 exams, each after its lessons → case study (L2, L3). Exams are marked by hand and returned in Classroom within 3 working days; the Forms never show a mark.

**Operations live in these files, not here (do not duplicate):**

| Topic | File |
|---|---|
| Running a sitting: responders, assign, open and close the form, mark, return, resit with Form B, class settings, case-study marking, CS-05 live tabletop | `source/classroom/Trainer_Checklist.md` |
| What the trainee is told | `curriculum/Trainee_Joining_Note.md`, `curriculum/Trainee_Invite_Email.md` |
| Build and release (Apps Script: Setup, Release, StartHere, Renumber, SyncLessons, SyncD40, SyncUpdate, SyncForms, CaseStudies; `build.py`, `sync_payload.py`) | `source/classroom/` |
| Current status, invites, open tasks | `MASTER.md` (repo root) |

**Rule:** live Classroom Docs and Sheets are changed in place with Apps Script, never replaced, because replacing breaks every Classroom attachment link.

---

## 7. Core module (outline LOCKED; all 11 lessons approved)

*From Operator to Assurance Auditor.* 11 lessons of 60–90 minutes each, about 14.5 hours in total.

| # | Lesson | Levels |
|---|---|---|
| C-01 | The RAIVAN Way: 6 stages, the catalogue, the three roles ✅ approved | All |
| C-02 | Security in the Corporate World: risk-based security (ESRM) and business language ✅ approved | All |
| C-03 | Indian Law and the Limits of Authority: PSARA, BNS/BNSS/BSA, DPDP, IT Act/CERT-In, Arms Act, privacy ✅ approved | All |
| C-04 | Ethics, Confidentiality and Engagement: scope, written authorisation, NDAs, conflicts of interest ✅ approved | All |
| C-05 | Audit Method I: Planning and Recce ✅ approved | All |
| C-06 | Audit Method II: Gathering Evidence on Site ✅ approved | All |
| C-07 | Interviewing for Audit: rapport, not interrogation ✅ approved | All |
| C-08 | Grading Findings: severity, likelihood and impact, root cause ✅ approved | L2, L3 |
| C-09 | Writing the Report: Condition → Standard → Cause → Consequence → Corrective action ✅ approved | L2, L3 |
| C-10 | Client Briefing and Follow-up ✅ approved | L2, L3 |
| C-11 | Presenting RAIVAN: scoping the client's needs, choosing one of the three engagement models, writing the proposal, and avoiding fear-selling. Prices never appear in published material. ✅ approved | L2, L3 |

**Core case study:** CS-01 "Sagar Kinara", a fictional HNI bungalow in Juhu, Mumbai ✅ approved. The trainee submits 6 graded findings, an executive summary and a note on legal limits. Files: `core/case-study/CS-01_Trainee_Pack.md` and `CS-01_Assessor_Pack.md` (assessors only).

### Stage modules (D30: one lesson per category) ✅ all 16 approved

| Stage | Lesson | Status |
|---|---|---|
| 1 Assess | GOV Engagement, legal & compliance | ✅ approved 1 Dec 2026 (`stage-1/GOV_Engagement_Legal_and_Compliance.md`) |
| 1 Assess | RISK Threat & risk assessment | ✅ approved 1 Dec 2026 (`stage-1/RISK_Threat_and_Risk_Assessment.md`) |
| 2 Anticipate | PERS Personnel security & insider threat | ✅ approved 1 Dec 2026 (`stage-2/PERS_Personnel_Security_and_Insider_Threat.md`) |
| 2 Anticipate | INFO Information protection & OPSEC | ✅ approved 1 Dec 2026 (`stage-2/INFO_Information_Protection_and_OPSEC.md`) |
| 2 Anticipate | EXEC Executive / principal protection | ✅ approved 1 Dec 2026 (`stage-2/EXEC_Executive_and_Principal_Protection.md`) |
| 3 Plan | SITE · BLDG · ACC · TECH | ✅ all four approved 1 Dec 2026 (`stage-3/`) |
| 4 Prepare | CRIS Emergency, crisis & continuity | ✅ approved 2 Dec 2026 (`stage-4/`) |
| 5 Train | GRD · TRN | ✅ both approved 2 Dec 2026 (`stage-5/`) |
| 6 Assure | TEST · INV · METR · MGMT | ✅ all four approved 2 Dec 2026 (`stage-6/`) |

---

## 8. Open questions (decide before the related work)

0. ✅ **Legal review and fact-check (D18, D22, D35):** done by counsel, 6 Dec 2026, for the Core Module and all stages (MASTER.md N12). Cleared in full with no changes (confirmed by Sunil, 15 Dec 2026).

0h. ✅ **Answer-length cue fixed (3 Dec 2026).** Options rewritten bank-wide: the correct option is the longest in 23% of questions (was 85%). "Always pick the longest" scores at most 60% on any paper. Answer key check found and fixed one wrong key (Q-RISK-19).

0f. ✅ **Catalogue review pass (D41):** applied 15 Dec 2026, approved by Sunil: 79 new tasks, 90 moved to the right category, 17 raised from L1 to L2, 7 exact duplicates removed. A recheck the same day removed 3 more: 2115 (same as 377) and the new 4203 and 4250 (repeats of 1298 and 3408), so 77 new tasks stay. Near-duplicates stay. One proposal (TEST-P7, carrying inert test items through screening) waits for counsel, who also gets the 18 new Legal-flagged tasks (MASTER.md N26).
0c. ✅ **Cyber specialist (D40):** sign-off of the in-house pre-review checked and confirmed, 6 Dec 2026 (MASTER.md N13).

1. ✅ **Google Classroom:** created and published (5–6 Dec 2026), owned by founder@ai-borne.in, invite-only. See §6.
2. **Sale of the course: on hold (15 Dec 2026).** Internal training only for now. If it is sold later: to vetted organisations only, under licence terms that forbid unauthorised testing (it includes red-team methods), and only after the first trainees have completed the course. Price, branding and licence are settled then.
3. ✅ **L3 and CS-01:** CS-01 is L2 only (15 Dec 2026, D50).
4. ✅ **"In review" note:** removed from the joining note after counsel's clearance (15 Dec 2026).

---

## 9. How to work, for every new chat

1. Read this file first, then confirm which section the work belongs to.
2. Take numbers and task wording only from the xlsx. Never type them from memory.
3. Show drafts in chat. Generate files only after approval.
4. Save outputs under `docs/raivan/` in the repo, commit them, and keep the xlsx as the master.
5. If a request conflicts with a locked decision, point out the conflict. Do not quietly work around it.
6. Update §3, §7 and §8 when decisions change, and add a line to the change log.

---

## Change log

| Date | Change |
|---|---|
| 30 Nov 2026 | Document created. D1–D11 locked. Core module outline recorded as a draft. |
| 30 Nov 2026 | D12–D15 locked: severity scale, HNI case-study site, commercial lesson C-11, core outline locked. Open questions 1–3 closed. |
| 30 Nov 2026 | D16–D17 locked: lessons are short-text documents; the product version is complete, with nothing removed. D14 changed: C-11 is no longer internal only. Red-team caution moved to buyer vetting (§8). |
| 30 Nov 2026 | All RAIVAN docs moved into the repo under `docs/raivan/`. C-01 approved, including the 26/11 opening case and rows CORE-01 to CORE-04. |
| 30 Nov 2026 | C-02 approved (Manesar case, ₹ examples kept). |
| 30 Nov 2026 | C-03 approved. D18 to D20 locked: legal review at the end, weapons policy, PSARA licence target. |
| 30 Nov 2026 | D19 extended: no weapons in covert or red-team tests; carry only with the client's knowledge and within site rules. |
| 30 Nov 2026 | C-04 approved. D21 locked: no vendor commission. CORE-05 to CORE-07 approved; the CORE rows approved so far are CORE-01 to CORE-07. |
| 30 Nov 2026 | C-05 approved, including the Hosur case and a one-week document request. D22 locked: fact-check pass. CORE-08 to CORE-12 approved; the CORE rows approved so far are CORE-01 to CORE-12. |
| 30 Nov 2026 | C-06 approved (Noida case, sampling wording). D23–D24 locked. "Core method" sheet added to the xlsx with CORE-01 to CORE-17. The other sheets were checked and are unchanged. |
| 30 Nov 2026 | C-07 drafted and saved as DRAFT, pending 3 answers. `source/xq.py` added: a catalogue search helper using only the standard library. Session handed over to a new chat. |
| 30 Nov 2026 | C-07 approved (ISRO case kept). D25 locked: attribution by role. CORE-18 to CORE-21 approved and added to the "Core method" sheet; the CORE rows approved so far are CORE-01 to CORE-21. |
| 30 Nov 2026 | C-08 to C-11 approved in one batch (cases: Bandra 2025, actor not named; Uphaar 1997; Kamala Mills 2017; panic buying after 26/11). D26 locked: grading matrix, overrides and fix times. D27 locked: follow-up review by default. CORE-22 to CORE-37 approved; the CORE rows approved so far are CORE-01 to CORE-37. Lesson checklists quote xlsx task wording exactly. Core module complete; next: case-study pack and quiz bank proposals. |
| 30 Nov 2026 | Core case study CS-01 (Sagar Kinara, Juhu) approved and saved as a Trainee Pack and an Assessor Pack. D28 locked: case-study exam rules (4 h open book, pass 70, Critical-miss cap at 60). D29 locked: trainee copy of the catalogue without assessor-only sheets. "Case studies" sheet added to the master xlsx. Next: the core quiz bank (about 150 questions; L1 exam 40 from C-01 to C-07, L2/L3 exam 60 from all 11). |
| 1 Dec 2026 | Course-setting session. D30–D35 locked: stage modules as 16 category lessons; key tasks in lessons, full list in the xlsx; one category per round in stage order, with its xlsx column values; question-bank format and counts; levels and exams; the Core released early (fact-check and legal review now). Core question bank batch C-01 to C-03 (42 questions) saved; "Question bank" sheet added (assessor-only). |
| 1 Dec 2026 | Core fact-check done (D22, D35): 8 corrections applied (C-02 Manesar injuries; C-03 Khotkar and Selvi; C-04 Satyam under appeal; C-05 Hosur; C-08 Bandra; C-09 Uphaar; C-11 post-26/11), and Q-C03-12 fixed to match. Core question bank complete (150). GOV approved (Morbi case, 150 min, 172 key tasks): the first stage lesson. D36 locked: column rules, with the core-taught exception (GOV tasks 137, 171, 183, 216, 222 set to L1). Columns L–O added to the Catalogue sheet. Question-bank review file moved to `curriculum/quiz/Question_Bank.md`. |
| 1 Dec 2026 | RISK, PERS, INFO and EXEC approved (drafted in parallel by agents, checked against the xlsx): Stages 1 and 2 complete. D37–D41 locked: TSCM is L3; family OSINT scan standard, sealed annex; yearly household-staff re-verification; cyber depth and specialist review; the catalogue review list (`curriculum/Catalogue_Review_List.md`). Columns L–O filled for 5 categories; question bank at 250. |
| 1 Dec 2026 | Stage 1–2 fact-check fixes applied (Morbi tender and ticket lines; Vizag cooling pipes; Wadala screening line; Shastri Bhawan charges, not the OSA; Mansa SUV and hospital), and Q-RISK-12 fixed to match. Stage 3 complete: SITE, BLDG, ACC and TECH approved. D42 locked: active cyber-attack tests are L3. Stage 3 review items merged into the review list (section F). Question bank at 330. |
| 2 Dec 2026 | All 16 category lessons approved: CRIS, GRD, TRN, TEST, INV, METR and MGMT (cases de-duplicated: METR uses PNB 2018, INV uses Ranbaxy 2008). Stage 3 fact-check fixes applied. C-02 to C-07 checklists regenerated from exact xlsx wording (58 rows). D43–D46 locked: narrowed core-taught exception (TEST 4183 and GOV 171 to L3); crisis L3 means live response; investigations service model; no guard-hours benchmark. TRN 2595 held out of the key tasks (ASIS mention). Columns L–O now filled for all 4,181 tasks; question bank at 470; review list section G added. |
| 2 Dec 2026 | Stage 4–6 fact-check done (D22): fixes in GRD (statutory training minimum 100 + 60 hours), TRN (series of calls; I4C and PM warning), TEST (gate CCTV never installed), METR (about ₹13,000 crore; concurrent audit; ₹2 crore RBI fine), MGMT (water believed to have entered; 30–40 tonnes; two years of cost cuts) and INV (precision on the sale, deal value, tribunal finding and enforcement). Every lesson in the curriculum is now fact-checked. |
| 2 Dec 2026 | L3 specialist case studies CS-02 to CS-05 approved (drafted by parallel Sonnet agents, task IDs checked against the xlsx, no answers in the Trainee Packs). D47 locked: 5 hours for L3 cases, case-specific cap triggers, trainees told that a cap exists (CS-01 updated too). 212 case rows added to the Case studies sheet. Legal points logged for counsel. |
| 2 Dec 2026 | Exam papers built (D48): 14 papers × 2 forms, drawn by code from the bank. 5 L1 CRIS questions added for the Stage 4 L1 paper (bank 475). "Exam papers" sheet (assessor-only) and `curriculum/exams/` review files added. |
| 2 Dec 2026 | Small question pools grown: 30 L1-linked questions added (GOV 5, RISK 5, CRIS 10, GRD 7, TRN 3); bank 505. Forms A and B now share 0–5 questions on every paper. Answer-length cue found across the bank (correct option longest in about 85%); logged as a release blocker (open question 0h). |
| 3 Dec 2026 | Answer-length cue fixed: option texts rewritten for 493 of 505 questions (questions, keys, explanations unchanged; C-02 and C-06 status terms kept exact). Correct option longest in 23% (was 85%). Answer keys reviewed against explanations; Q-RISK-19 key corrected from a to b. Exam papers redrawn. |
| 4 Dec 2026 | Google Classroom pack added: `python3 source/classroom/build.py` writes `docs/raivan/classroom/` (generated, not committed): trainee/ (27 lessons as .docx without status lines or reviewer notes, 5 Trainee Packs on hold, trainee catalogue) and assessor/ (Apps Script `Code.gs` + `Data.gs` creating the 28 exam forms). |
| 4 Dec 2026 | D48 amended: the 43 lesson practice-quiz questions are excluded from exam papers. Core papers redrawn; core Forms A and B now share 4 (L1) and 13 (L2/L3). |
| 5 Dec 2026 | Google set up under founder@ai-borne.in: lessons in Drive, 28 quizzes (closed, marks released after review), classes RAIVAN L1/L2/L3 filled with drafts (`source/classroom/Setup.gs`; exam Form A only, no case studies, nobody invited). Trainee files no longer show internal decision codes. |
| 5 Dec 2026 | D49 locked: core and stage quizzes are closed book. |
| 5 Dec 2026 | First trainee test passed (L1 Core exam; quiz closed again). New instructions on all 28 quizzes; the 20 draft exam assignments remade with the exam link in the instructions. Stage questions checked against lesson text: 3 small gaps (RISK-19, GRD-26, PERS-09) fixed by one line each in the RISK, GRD and PERS lessons and their Google Docs. The posted L1 Core exam replaced by a new draft. |
| 5 Dec 2026 | All 28 quizzes record the signed-in account's email (Verified), not a typed one. |
| 6 Dec 2026 | Pilot readiness step 2: "Start here" joining note (Google Doc in the training folder; draft material in every class, then published). Trainer checklist added (`source/classroom/Trainer_Checklist.md`). All lessons and exam assignments (not the catalogue, not case studies) published in L1, L2 and L3; 21 resit (Form B) assignments kept as drafts. Class codes off and stream set to teachers only. Test run on Stage 1 exam (L1): submit, mark as done, mark, return and a Form B resit all worked; test responses exported (masked) then cleared. |
| 6 Dec 2026 | D41 India pass applied before counsel: 219 catalogue tasks reworded for Indian law and practice and all section B Legal flags added (task numbers, levels, exams unchanged). Level changes, new tasks, row moves and cyber items still held for counsel and the specialist. See `curriculum/Catalogue_Review_List.md`. |
| 6 Dec 2026 | Classroom completed for counsel review: trainee catalogue refreshed in the live Sheet and published in L1, L2, L3; case-study assignments published (L2 CS-01; L3 CS-01 to CS-05; Trainee Packs attached view-only, Assessor Packs never attached). D47's rule "released only after the legal review" was overridden by the founder so counsel can review the finished course. `source/classroom/CaseStudies.gs` and `publishCatalogue()` in `Release.gs` do this. |
| 6 Dec 2026 | D40 cyber pre-review applied before the specialist: 19 catalogue tasks reworded (current practice and CERT-In / DPDP rules), IT/cyber tag rule settled (22 removed, 49 added; 229 to 256), lesson tables, live trainee Sheet and lesson Docs synced. Levels, moves, exams unchanged. The named specialist still signs off (0c). See `curriculum/Catalogue_Review_List.md`. |
| 12 Dec 2026 | §6 now describes the built Classroom (mapping, trainee flow, pointers to the Trainer Checklist, joining note, Apps Script and MASTER.md); open question 1 closed. |
| 14 Dec 2026 | Classroom tidied in L1, L2 and L3: serial numbers, lessons before exams, catalogue at the top of Core Module, Case studies topic last, classwork posts hidden on the Stream. A Stage 1 resit posted by mistake in L1 was replaced by a draft. Guide brought up to date: catalogue figures re-counted from the xlsx, question bank 505, review and sign-off recorded as done (6 Dec), D47 override noted. |
| 15 Dec 2026 | D50 locked: strict L1 → L2 → L3 progression, one class invitation at a time. CS-01 is L2 only. Counsel's clearance recorded (no changes), so the "in final review" note is removed. Sale of the course on hold, with conditions (D10, D17). Catalogue update approved to go ahead in one pass; exams held until it is live (MASTER.md N25). |
| 15 Dec 2026 | Catalogue update applied (4,181 to 4,253 tasks; new numbers 4188–4266). Lesson tables, counts and flags regenerated from the xlsx (`source/lesson_tables.py`). Stage 2 and Stage 5 L1 papers redrawn by code; the framework-size question corrected in both Core papers (197 sub-categories, not 184). "Pending counsel" labels removed. No new exam questions. |
| 15 Dec 2026 | Live Classroom updated in place to the new catalogue: trainee Sheet, 17 lesson Docs, 7 exam Forms. All read back and matched to the repo. The hold on exams is lifted. |
| 15 Dec 2026 | Three repeated tasks removed after a recheck (4,253 to 4,250 tasks): 2115, 4203, 4250. The task count corrected in C-01, C-11 and both Core papers. |
| 15 Dec 2026 | Legal flag renamed from "India legal review" to "Legal: check before acting", and explained in plain words in all 16 category lessons, because it read as if the course were still under review. Two leftover review phrases removed (TECH camera-rule dates, METR Indian anchors). No task, level, flag or exam changed. |
