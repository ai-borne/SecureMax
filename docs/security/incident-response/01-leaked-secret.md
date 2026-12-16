# Playbook 01: leaked secret

Use when a secret may be visible to someone it should not be: committed to git, pasted in chat or
a ticket, in a screenshot, in a log, or `.env.docker` read from the server. **Assume it is used
until you can show otherwise.** Severity: SEV2, SEV1 if there is any sign of use.

## Steps

1. Run the first 30 minutes in `README.md`.
2. **Find out what it unlocks** in the table below. Rotate the leaked item and anything that
   could have been read with it (a leaked `.env.docker` means all of them).
3. **Revoke at the provider first**, then set the new value on the server, so the old one stops
   working even if the server step fails.
4. Set every new value with `./deploy/set-env.sh KEY` (hidden input, nothing in shell history).
   Generate random values on your own machine with `openssl rand -hex 32` and save them in the
   password manager before they touch the server.
5. Apply: `dc up -d` (add `--build` only if code changed). Check `https://raivanglobal.com/api/health`
   returns 200 and `dc logs fastapi nextjs` shows no startup errors.
6. If it was in git: remove it from the current tree **and** treat it as public forever, because
   history keeps it (this is what S19 found). Rotation is the fix, not deletion. Run the
   gitleaks scan and record the result.
7. Log what was rotated, when, and the evidence of use (or its absence).

## What each secret unlocks and how to rotate it

| Secret (`.env.docker`)                                                                          | Unlocks                                                                                                        | Rotate                                                                                                                                                                                                                                                                    |
| ----------------------------------------------------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| `ENCRYPTION_KEY`, `ENCRYPTION_KEY_PREVIOUS`                                                     | Decrypts answers, AI reasoning, report PDFs, stored API keys, **if the attacker also has DB data or a backup** | `DEPLOY.md` "Rotating ENCRYPTION_KEY (S5)". Old backups stay readable with the old key: treat them as exposed                                                                                                                                                             |
| `SERVICE_TOKEN_PRIVATE_KEY` / `_KID`                                                            | Calling FastAPI as any user                                                                                    | `DEPLOY.md` "service tokens (S8)", rotation paragraph: make `k2`, publish both, switch, drop `k1`                                                                                                                                                                         |
| `INTERNAL_CALLBACK_SECRET`                                                                      | Forging the "report ready" call to the web app                                                                 | New value with `set-env.sh`, `dc up -d` (both services read the same value)                                                                                                                                                                                               |
| `NEXTAUTH_SECRET`                                                                               | Forging session cookies, including admin                                                                       | New value, `dc up -d nextjs`. **Every signed-in user is signed out** (sessions are signed tokens)                                                                                                                                                                         |
| `POSTGRES_PASSWORD` (owner)                                                                     | Everything in the database                                                                                     | _Untested._ Needs `ALTER ROLE` as db_admin plus the `MIGRATE_DATABASE_URL` users. Prove it in the Phase 4 drill                                                                                                                                                           |
| `WEB_APP_`, `APP_USER_`, `SCRAPER_USER_`, `AI_READONLY_`, `WEB_ADMIN_`, `APP_ADMIN_DB_PASSWORD` | That role's tables (see `ai-service/CLAUDE.md`)                                                                | New values, then `dc run --rm provision` (re-running rotates the passwords), then `dc up -d`. Drilled locally 2026-12-16 on a separate cluster: old passwords stop working, new ones work. Restart the services afterwards (their connection pools hold the old password) |
| `GOOGLE_CLIENT_SECRET`, `AZURE_AD_CLIENT_SECRET`                                                | Impersonating the sign-in app                                                                                  | Create a new secret in the Google / Entra console, delete the old one, `set-env.sh`, `dc up -d nextjs`                                                                                                                                                                    |
| `GEMINI_API_KEY` (and any key in Admin → API keys)                                              | Spending your Gemini quota, reading prompts sent                                                               | Delete the key in Google AI Studio, create a new one, `set-env.sh`. Also replace it in Admin → API keys if stored there                                                                                                                                                   |
| `RAZORPAY_KEY_ID` / `RAZORPAY_SECRET`                                                           | Creating orders, reading payments                                                                              | Regenerate in the Razorpay dashboard, `set-env.sh`, `dc up -d nextjs`                                                                                                                                                                                                     |
| `RAZORPAY_WEBHOOK_SECRET`                                                                       | Faking "paid" webhooks and unlocking reports for free                                                          | New secret in the Razorpay webhook settings **and** `set-env.sh` together; check Admin → Reports for unlocks you cannot match to a payment                                                                                                                                |
| `LINKEDIN_ACCESS_TOKEN`                                                                         | Posting as the company page                                                                                    | Revoke in the LinkedIn developer portal, generate a new token, `set-env.sh`. Review the page for posts you did not make; Admin → LinkedIn lists every post we sent                                                                                                        |
| `RESEND_API_KEY`                                                                                | Sending email as the company                                                                                   | Delete in Resend, create a new key, `set-env.sh`                                                                                                                                                                                                                          |
| `TURNSTILE_SECRET_KEY`                                                                          | Bypassing the bot check                                                                                        | Rotate in Cloudflare Turnstile, `set-env.sh`                                                                                                                                                                                                                              |
| `UPSTASH_REDIS_REST_TOKEN`                                                                      | Reading or resetting rate-limit counters                                                                       | Reset in the Upstash console, `set-env.sh`                                                                                                                                                                                                                                |
| `SENTRY_DSN_*`, `*_HEARTBEAT_URL`                                                               | Sending fake events or fake "healthy" pings                                                                    | Regenerate in Sentry / Better Stack, `set-env.sh`                                                                                                                                                                                                                         |
| `BACKUP_PASSPHRASE_FILE` (`~/.backup-passphrase`)                                               | Decrypting every backup in R2                                                                                  | New passphrase on your own machine first, re-encrypt or retire old backups. _Untested._ Also rotate the R2 token (Cloudflare, bucket-scoped)                                                                                                                              |
| SSH key for `deploy@`                                                                           | Shell on the VPS (SEV1)                                                                                        | Playbook 03                                                                                                                                                                                                                                                               |

## Checks after rotating

- Sign in as a client and as admin; answer one question in a test audit.
- Open a paid report PDF (proves the encryption key and the PDF path).
- Admin → API keys loads. Admin → LinkedIn loads.
- A test payment in Razorpay test mode still unlocks (proves the webhook secret).
- Better Stack shows the heartbeats arriving again.

## Not covered here

Billing abuse on third-party accounts (Gemini quota burn, Resend sending): check each console's
usage page for the leak window and report abuse to the provider.
