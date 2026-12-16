# Playbook 04: poisoned scraper content

Use when scraped or AI-written content that should not be there reaches a report, the knowledge
base, the newsletter or the LinkedIn page: a hijacked news source, hostile text aimed at the
model (prompt injection), wrong claims, or a link to something malicious. Severity: SEV2, SEV1
if it reached a client or the public.

## What is already in place (so you know what to check first)

- Scraped text is marked untrusted before it goes to Gemini (S2).
- The scraper fetches only validated public URLs, blocks redirects to private addresses, and has
  size and time limits (S7, S25). Manually added article links must be public `http(s)` (S24).
- Sources are fixed in `ai-service/scraper/sources.yaml`; no admin screen edits them.
- Scraper writes only to `threat_intel` and `scraper_runs` (`scraper_user` role).
- Admin reviews briefings before posting to LinkedIn; every post is logged in `LinkedinPost`.

## Steps

1. **Stop the pipes** so nothing new goes out. Admin has no pause switch: the scraper, weekly
   briefing and newsletter jobs run on a scheduler inside FastAPI (`ai-service/main.py`), and
   Admin can only trigger or view them. Today the only way to stop them is `dc stop fastapi`,
   which also stops questionnaires and report generation for every client. Do it only for SEV1,
   log the downtime, and do not publish LinkedIn drafts. For SEV2, do not click publish and
   watch the next scheduled run by hand.
2. **Find the source.** Admin → Threat intel: look at the newest rows and their source and URL.
   `scraper_runs` shows which run added them and when.
3. **Remove the bad rows safely.** Use the Admin delete for the rows (it is a recorded action,
   `threat_intel_deleted`, and it can be restored). Do not run SQL `DELETE` (Rule 16).
4. **Remove or fix the source** in `sources.yaml` and ship the change (`DEPLOY.md` §8).
5. **Find where the content went:**
   - **Reports:** reports pick same-domain threat-intel rows (see N2 in MASTER.md). Check which
     reports were generated since the first bad row; regenerate from Admin → Reports (it is
     logged as `report_regenerated`) and tell affected clients (Phase 3).
   - **LinkedIn:** Admin → LinkedIn lists each post. Delete any published post on LinkedIn
     itself, then mark it in Admin.
   - **Newsletter:** Admin → Newsletter lists each newsletter and the platform posts made from it (status, time, which admin). It does **not** record email recipients: for who got an email, use the Resend dashboard. Pull any bad newsletter's post from each platform by hand.
6. **If a prompt-injection attempt got through**, keep the exact text (copy it to the incident
   log) and add a test-first fix to the untrusted-text handling (S2 area) before re-enabling.
7. **Re-enable** one pipe at a time: scraper, then briefing, then newsletter, watching the first
   output by hand.

## Conflicts with the CPP source (Rule 7)

If bad content contradicted the CPP Seven Precis, the PDF wins. Findings in a report that cite
threat intel must not override a CPP-derived finding. If that happened, it is a bug: fix it
test-first and list the affected reports.

## Gap this playbook exposes (add to MASTER.md after the drill)

**No per-job pause control.** Stopping the scraper or the newsletter means stopping all of
FastAPI. A config flag per job (read at run time, settable in Admin, logged) would let you stop
one pipe without taking the audit engine down.

## Untested

What Admin → Newsletter records was read from the schema (`Newsletter`, `NewsletterPost`), not run.
