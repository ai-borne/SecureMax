# Playbook 03: server compromise

Use when someone may have shell access to the VPS or a container: unknown SSH logins, unknown
processes or containers, changed files, outbound traffic you cannot explain, a clean-looking
site with a hijacked certificate or DNS, or a hosting-provider abuse notice. Severity: SEV1.

**Principle: do not repair a machine you cannot trust. Preserve, isolate, rebuild, rotate.**

## Steps

1. **Preserve evidence** (`README.md` §3). If the machine is reachable, also record:
   ```bash
   ps auxf > ~/incident-*/processes.txt
   sudo ss -tupn > ~/incident-*/connections.txt
   docker ps -a > ~/incident-*/containers.txt
   crontab -l > ~/incident-*/crontab.txt
   sudo find /home /root /etc /tmp -mtime -3 -type f 2>/dev/null | head -500 > ~/incident-*/recent-files.txt
   ```
   Copy the folder off the server. For a stronger copy, take a Hostinger snapshot from hPanel
   before changing anything (disk evidence survives).
2. **Isolate.** Block inbound without destroying state:
   - In Cloudflare, set Under Attack mode or pause the site; or
   - `sudo ufw default deny incoming` and keep only your own IP for SSH (`ufw allow from <your IP> to any port 22`).
     Do not power off yet; it loses memory evidence. If you must, say so in the log.
3. **Decide: rebuild.** If there is any sign of attacker access to the host (not only the app),
   rebuild the VPS from scratch (Hostinger: reinstall Ubuntu 24.04, add your SSH key), then
   `DEPLOY.md` §1 to §5. Restore the database from the last backup known to be before the
   compromise window, using the restore steps in `DEPLOY.md` §7. Restore into a fresh database
   first.
4. **Rotate everything** the server held: all rows of the playbook 01 table, SSH keys, the
   backup passphrase and the R2 token. The attacker could read `.env.docker`.
5. **Rotate before restoring data.** An encrypted backup restored under a leaked key is still
   readable by the attacker who holds both.
6. **Check what the data store lost.** Compare table counts in the restored database with the
   preserved copy. Check `session_events` row counts and timestamps for gaps or edits (the app
   role cannot update that table, so changes mean a privileged role was used).
7. **Re-open** Cloudflare, confirm Caddy certificate, `/api/health` = 200, and run the checks
   from playbook 01.
8. Decide, with Phase 3, whether client data was accessed.

## What the existing hardening limits

| Control (already in place)                            | Why it helps                                         |
| ----------------------------------------------------- | ---------------------------------------------------- |
| Containers: `no-new-privileges`, `cap_drop: ALL` (S6) | A container escape is harder                         |
| Only Caddy is reachable (ports 80/443)                | No direct DB or FastAPI exposure                     |
| SSH keys only, root login off, ufw, fail2ban          | Less brute-force surface                             |
| Least-privilege DB roles, RLS                         | A hijacked app role cannot read or delete everything |
| Answers and PDFs encrypted at rest                    | A stolen DB dump alone is unreadable                 |

None of these helps against an attacker who has root on the host and reads `.env.docker`: the
key and the data sit on the same machine (S5 noted this).

## Hosting-provider and DNS compromise

- **Hostinger account takeover** (VPS console, registration): secure the account first, enable
  2FA, then treat the VPS as in step 3.
- **Cloudflare account or DNS takeover**: rotate the Cloudflare password and API tokens, check
  DNS records and the nameservers at Hostinger, and look for new `A`/`MX`/`TXT` records.
- **Certificate misuse**: Caddy gets certificates via Let's Encrypt. Check certificate
  transparency logs for unexpected certificates on `raivanglobal.com`.

## Untested

Everything above is a draft until the Phase 4 drill. Restoring from backup on a fresh VPS has
been tested once (`DEPLOY.md` §7 notes a test restore), the full rebuild has not.
