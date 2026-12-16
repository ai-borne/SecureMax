# Incident response runbook (S10b)

Written for whoever is on call at 2am: follow it top to bottom, don't improvise. Framework: CPP-03
Crisis Management (assess, contain, communicate, recover, review). Server steps assume the `dc`
alias from `DEPLOY.md` and the `~/app` directory on the VPS.

**Status:** Phases 2 to 4 of S10b done. Phase 4 was a local drill, not on a server
(`07-drill-2026-12-16.md`): the key-rotation steps, the rollback, the backup restore and the database role
password rotation are **proven**. Everything on that page's "Not proven" list is still a draft: say so
in the incident log when you use it. The notification pages carry a **legal flag**: they are an
engineer's reading of the rules and need a lawyer's check before pilot clients.

| Playbook                                                      | Use when                                                        |
| ------------------------------------------------------------- | --------------------------------------------------------------- |
| [01 Leaked secret](01-leaked-secret.md)                       | A key, token, password or `.env.docker` content may have leaked |
| [02 Stolen admin or user session](02-stolen-session.md)       | An admin or client account is being used by someone else        |
| [03 Server compromise](03-server-compromise.md)               | Someone may have shell access to the VPS or a container         |
| [04 Poisoned scraper content](04-scraper-poisoning.md)        | Bad content reached a report, the knowledge base or LinkedIn    |
| [05 Who must be told, and by when](05-notification-duties.md) | Personal data may be involved: start the clocks                 |
| [06 Notification templates](06-templates.md)                  | Writing to users, the Board, enterprise clients, CERT-In        |

## 1. Severity

| Level | Meaning                                                 | Start within | Examples                                                  |
| ----- | ------------------------------------------------------- | ------------ | --------------------------------------------------------- |
| SEV1  | Client data exposed or an attacker is active            | 15 min       | Server compromise, `ENCRYPTION_KEY` leaked with a DB copy |
| SEV2  | A secret leaked or a control failed, no sign of use yet | 1 hour       | Key in a public repo, stolen admin cookie, bad deploy     |
| SEV3  | Service degraded, no data at risk                       | same day     | `/api/health` 503, scraper or backup heartbeat missing    |
| SEV4  | Vulnerability reported, no exploitation                 | 3 days       | Report to the `security.txt` contact                      |

When unsure, pick the higher level. Downgrade later with a note, never upgrade silently.

## 2. Roles

| Role           | Who                                                                        |
| -------------- | -------------------------------------------------------------------------- |
| Incident lead  | The owner                                                                  |
| Backup         | **Not yet named: the owner must decide (open item, see S10 in MASTER.md)** |
| Communications | Lead, until a second person exists                                         |

Contact details live in the password manager, never in this repo (Rule 14).

## 3. First 30 minutes (every incident)

1. **Open the incident log**: a private note with UTC and IST timestamps (the owner reads IST).
   Write down what was seen, by whom, and when. Add every action as you take it.
2. **Set the severity** from the table above.
3. **Preserve evidence before changing anything.** Restarting containers loses their in-memory
   state and can rotate logs:
   ```bash
   cd ~/app && D=~/incident-$(date +%F-%H%M) && mkdir -p "$D" && cd "$D"
   dc ps > ps.txt
   dc logs --no-color --since 48h caddy nextjs fastapi postgres > service-logs.txt
   sudo journalctl --since "48 hours ago" -u ssh > ssh.txt
   sudo fail2ban-client status sshd > fail2ban.txt
   last -n 50 > logins.txt
   chmod -R go-rwx .
   ```
   Logs hold no PII by design (Rule 14), but treat the folder as sensitive anyway.
4. **Take a backup now** (`./deploy/backup.sh`) and confirm the copy reached R2. It is the
   known-good snapshot to compare against.
5. **Contain** with the matching playbook. Containment order: stop the access, then rotate what
   it could have reached, then clean up.
6. **Never delete or overwrite session data** (Rule 15). The only permitted overwrites are DPDP
   erasure and `ENCRYPTION_KEY` rotation (`DEPLOY.md`, "Rotating ENCRYPTION_KEY"). Never run
   `DELETE`, `DROP` or `TRUNCATE` by shell (Rule 16); anything destructive is db_admin, by hand,
   after a backup, and logged.

## 4. Where to look (detection and evidence)

| Source                                                                                  | What it tells you                                                  |
| --------------------------------------------------------------------------------------- | ------------------------------------------------------------------ |
| Sentry (`securemax-web`, `securemax-ai`)                                                | Server errors, no request bodies                                   |
| Better Stack heartbeats                                                                 | Missed backup, scraper, newsletter or briefing job                 |
| `https://raivanglobal.com/api/health`                                                   | 200 = web, database and AI service all answered; 503 = one did not |
| Admin → Audit log                                                                       | Every admin action, with who and when                              |
| `session_events` table                                                                  | Immutable record of every answer and event, per session            |
| `dc logs caddy`                                                                         | Request lines: paths, status codes, source IPs                     |
| `fail2ban-client status sshd`                                                           | SSH brute-force bans                                               |
| Cloudflare dashboard (only if the orange-cloud proxy is on; S9 is still open, so check) | Traffic spikes, blocked requests, WAF events                       |

Read the DB with the `ai_readonly` role when you only need to look (Rule 16).

## 5. Communication

- Notification duties and deadlines: `05-notification-duties.md`. Templates: `06-templates.md`.
  The strictest clock is CERT-In's 6 hours, and it runs from when you became aware: write that time
  down first.
- Do not discuss the incident in public channels, LinkedIn or the newsletter. Pause the
  scheduled LinkedIn post and newsletter jobs if their content could be affected.

## 6. After the incident (within 5 working days)

Blameless review, written into the incident log and then summarised in MASTER.md:

1. Timeline (UTC and IST): first sign, detection, containment, recovery.
2. Root cause, and why existing controls missed it.
3. What worked and what did not in this runbook; fix the runbook in the same change.
4. New gaps go into MASTER.md as `S` rows with a test-first fix (CLAUDE.md, Rule 12).
5. If client data was involved: confirm the Phase 3 notifications were sent and record when.
