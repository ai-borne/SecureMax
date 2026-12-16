# 05: who must be told, and by when

> **Legal flag: confirm with a lawyer before pilot clients.** Taken from the rule texts and law-firm
> summaries on 2026-12-16, by an engineer, not a lawyer. Where sources disagreed, the rule text won.
> The Gazette PDF is the authority; re-check it before relying on any date here.

**Start the clocks the moment you become aware** (not when the breach happened). Write the time of
awareness (UTC and IST) in the incident log first. Every duty below runs from it.

## Duties at a glance

| Who                                    | Deadline                                                                                  | Source                          | In force?                           |
| -------------------------------------- | ----------------------------------------------------------------------------------------- | ------------------------------- | ----------------------------------- |
| CERT-In                                | **Within 6 hours** of noticing or being told of the incident                              | CERT-In Directions, 28 Apr 2022 | Yes, since 27 Jun 2022              |
| Each affected person (Data Principal)  | **Without delay**, no hour limit written in the rule                                      | DPDP Rules 2025, Rule 7(1)      | Not yet: about May 2027 (see below) |
| Data Protection Board, first notice    | **Without delay**                                                                         | DPDP Rules 2025, Rule 7(2)(a)   | Same                                |
| Data Protection Board, detailed report | **Within 72 hours** of becoming aware, or longer if the Board allows on a written request | DPDP Rules 2025, Rule 7(2)(b)   | Same                                |
| Enterprise clients                     | Whatever their contract says (often 24 to 72 hours). **Check each contract**              | Contract                        | Now                                 |
| Cyber insurer, if any                  | Policy terms, often immediately                                                           | Policy                          | Now                                 |

**Plan as if all of it applies today.** The practical deadline is the strictest one: CERT-In's 6 hours.

## Sources and where they disagreed

- **Rule 7 text:** users are told "without delay"; the Board gets a first intimation "without delay" and
  a detailed report "within seventy-two hours of becoming aware of the breach". Some law-firm
  summaries apply the 72 hours to the notice to users as well. The rule text does not. Follow the
  stricter reading in practice: tell users promptly, with no wait for the 72-hour report.
- **Commencement:** Rule 7 and Rule 6 are in the group that takes effect **18 months after Gazette
  publication** (Rule 1(4)). Publication was 13 or 14 November 2025 (sources differ), so about
  **13 or 14 May 2027**. Confirm the exact date.
- **CERT-In reporting address and form:** not confirmed in the sources read. Get it from
  `cert-in.org.in` now and write it in the password manager, not in this repo, so it is not
  looked up for the first time during an incident.
- **Is RAIVAN a "service provider/body corporate" under the CERT-In Directions?** The Directions
  say reporting cannot be handed off to someone else. Treat the answer as yes unless a lawyer says no.

## What counts as a personal data breach here

Anything that exposes, alters, or loses personal data without authority, including:
answers or AI reasoning read by someone else; a report PDF sent to the wrong person; a stolen
backup or database dump (note: encrypted data is exposed only if the key went with it, which
**changes the user-facing message but not the duty to assess and log it**); a stolen admin session
that opened client data (playbook 02); a compromised server (playbook 03).

A leaked secret **with no evidence anyone used it** is a security incident but possibly not a
breach. Record why you decided that, with the evidence (playbook 01 checks), and have the lawyer
agree the next time it comes up.

## Decision steps

1. Log the time you became aware.
2. **Within the first hour:** is personal data of any real person involved? Use `session_events`
   and the audit log (read-only role). If you do not know yet, assume yes and say so.
3. **CERT-In within 6 hours** if it is a reportable cyber incident (unauthorised access,
   data breach, data leak, compromise of servers or applications are on the Directions' list).
   File a first report with what you know; add later. Do not wait for the full picture.
4. **Contact the lawyer** (name in the password manager) as soon as personal data is involved.
5. **Tell affected users** promptly using template A in `06-templates.md`, by their registered
   email or user account.
6. **Tell the Board** (template B): first intimation at once, detailed report by hour 72, or ask
   in writing for longer before hour 72 expires.
7. **Tell enterprise clients** under their contract (template C).
8. **Record everything sent**, with time and recipient list, in the incident log. That is the
   "report regarding the intimations given to affected Data Principals" the Board asks for.

## Evidence you must still have (log retention)

- DPDP Rule 6(1)(e): retain the logs and personal data needed to detect, investigate and fix
  unauthorised access **for one year**.
- CERT-In: keep ICT system logs for a rolling **180 days**, in India.
- Our servers are in India. **We do not yet meet this:** container logs have no size cap or
  rotation set (`docker-compose*.yml`), and nothing copies logs off the server. Rule 6 is not yet in
  force, CERT-In already is. This is a gap for MASTER.md (a log-retention row), not solved here.
- Do not put personal data in logs to meet this (Rule 14); keep request lines and events only.

## DPDP erasure and notification do not conflict

Erasure (Rule 15, `src/app/api/user/erasure/route.ts`) overwrites a person's answers but keeps
the audit shell. If an erased person was affected, notify them at their last registered contact
if one still exists; if the contact was replaced by a placeholder, record that you could not.
Ask the lawyer how to treat this case before the first pilot client.
