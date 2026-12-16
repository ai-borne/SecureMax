# Playbook 02: stolen admin or user session

Use when someone else may be signed in as an admin or a client (stolen cookie, malware on a
device, a phished Google or Microsoft account, an unexplained admin action). Severity: SEV2 for a
client account, SEV1 for admin or if client data was read.

## What the system gives you today

- **Admin access is re-checked on every request** (`verifyAdmin()`, `src/lib/admin/auth.ts`): the
  role must still be admin in the database, the email must still equal `ADMIN_EMAIL`, and admin
  access ends 8 hours after sign-in whatever the cookie says.
- **Client sessions are signed 24-hour tokens that cannot be revoked one by one.** There is no
  per-user suspend flag in the schema. This is a gap, listed at the end.
- Every admin action is in Admin → Audit log (who, what, when). Every answer is in
  `session_events`.

## Steps: admin account

1. First 30 minutes in `README.md`. Export Admin → Audit log (CSV) before anything else.
2. **Cut access now.** Pick one:
   - Change `ADMIN_EMAIL` to a different address: `./deploy/set-env.sh ADMIN_EMAIL`, then
     `dc up -d nextjs`. The old email fails `verifyAdmin()` immediately, on every admin page and
     all `/api/admin/*` routes.
   - Or rotate `NEXTAUTH_SECRET` (signs everyone out; see playbook 01).
3. **Secure the account itself**: sign out everywhere in Google or Microsoft, change the
   password, check recovery email and phone, review third-party app access and forwarding rules
   in that mailbox. The attacker may have got in through it, not through us.
4. **Review what the session did** in the audit log: reports regenerated or unlocked, coupons
   created, API keys added, rotated or revoked, LinkedIn posts, threat-intel changes, emails sent.
   Reverse by hand what you can (revoke coupons, restore threat-intel, delete a LinkedIn draft in
   Admin; delete a published LinkedIn post on LinkedIn). Do not edit the audit log.
5. **Assume stored API keys were read** if Admin → API keys was opened: rotate them
   (playbook 01).
6. Restore admin access with the right `ADMIN_EMAIL` once the account is safe.

## Steps: client account

1. Ask the client to secure their Google or Microsoft account (we do not hold a password).
2. Find what the session did in `session_events` for that user (read-only role). If a report
   PDF was downloaded and it is paid, assume its contents are exposed.
3. If several accounts are affected, or you cannot tell which: rotate `NEXTAUTH_SECRET` to sign
   everyone out.
4. If client data was viewed by someone else: SEV1, and Phase 3 (notification) applies. Note
   the time you became aware.

## Is it us or them?

| Sign                                                    | Likely cause                                                                                                                            |
| ------------------------------------------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| Sign-ins from new countries in Caddy logs or Cloudflare | Stolen cookie or account takeover                                                                                                       |
| Admin actions at hours the admin was not working        | Same                                                                                                                                    |
| Many failed sign-ins then one success                   | Credential stuffing on the provider (not on us: there are no passwords here)                                                            |
| Account takeover only after Entra SSO was enabled       | S17: users are matched by email alone, so an unverified Entra email could match a Google user. **Do this fix before turning Entra on.** |

## Gaps this playbook exposes (to add to MASTER.md after the drill)

1. **No per-user session revocation** (client sessions, 24 h). A "suspend user" flag checked on
   each request would close it, test-first.
2. **Admin audit log has no alert.** An admin sign-in from a new IP is not flagged.
