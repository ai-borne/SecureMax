# Deploying to the VPS (Hostinger KVM 2, Ubuntu 24.04)

Everything runs in Docker on one server: Caddy (HTTPS) → Next.js → FastAPI → Postgres + pgvector.
Only Caddy is reachable from the internet (ports 80/443).

Shorthand used below (run from the repo directory on the server):

```bash
alias dc='docker compose --env-file .env.docker -f docker-compose.yml -f docker-compose.prod.yml'
```

> `--env-file .env.docker` is required: compose substitutes `${...}` from it. Without it the DB
> passwords in the connection URLs are empty.

## 1. Server hardening (once)

1. In Hostinger hPanel: OS = **Ubuntu 24.04** (plain), add your **SSH public key**.
2. Confirm key login works: `ssh root@<VPS_IP>`.
3. From your Mac:
   ```bash
   scp deploy/server-setup.sh root@<VPS_IP>:/root/
   ssh -t root@<VPS_IP> 'bash /root/server-setup.sh'
   ```
4. In a **new** terminal, confirm `ssh deploy@<VPS_IP>` works before closing the root session.
   Root login and password login are now disabled.

## 2. DNS (Cloudflare in front, registration stays at Hostinger)

1. Add `raivanglobal.com` to Cloudflare (free plan). Copy the two nameservers it gives you.
2. Hostinger hPanel → Domains → raivanglobal.com → **Nameservers** → set Cloudflare's two.
3. Cloudflare DNS: `A raivanglobal.com → <VPS_IP>` and `A www → <VPS_IP>`, **DNS only (grey cloud)**
   for now, so Caddy can obtain its certificate.
4. After the site works over HTTPS (step 5): switch both to **Proxied (orange cloud)** and set
   SSL/TLS mode to **Full (strict)**.

## 3. Code + secrets on the server

The `ai-borne` org disallows deploy keys, so the server has no GitHub access. Ship the
**committed** tree from your Mac (local `.env*` files and uncommitted work never leave it):

```bash
deploy/ship.sh deploy@<VPS_IP>
```

`deploy/ship.sh` streams `git archive HEAD` to `~/app` and records the shipped file list in
`~/app/.shipped-files` (see section 8 for why).

Then on the server:

```bash
ssh deploy@<VPS_IP>
cd ~/app && cp .env.docker.example .env.docker && chmod 600 .env.docker
# random secrets: replace each CHANGE_ME_... with `openssl rand -hex 32`
# third-party keys: hidden prompt, value never hits history or logs
./deploy/set-env.sh GEMINI_API_KEY
# required: Next.js will not boot without both (widget from Cloudflare → Turnstile)
./deploy/set-env.sh TURNSTILE_SECRET_KEY
./deploy/set-env.sh NEXT_PUBLIC_TURNSTILE_SITE_KEY
sudo ./deploy/gen-db-cert.sh   # Postgres TLS cert into secrets/pg-tls
```

Copy the CPP source files into `~/app/cpp-pdfs/` (they are not in git), e.g.
`scp -r cpp-pdfs deploy@<VPS_IP>:~/app/`.

`ENCRYPTION_KEY` encrypts answers and reports at rest. **Store a copy off the server** (password
manager). Losing it makes all encrypted data unreadable. To replace it, see "Rotating
ENCRYPTION_KEY" below.

## 4. Database: migrate → provision roles → seed

```bash
dc up -d postgres
dc run --rm migrate                       # prisma migrate deploy (owner role)
dc run --rm provision                     # least-privilege role passwords + verification
dc run --rm seed python scripts/seed_question_graph.py
dc run --rm seed python scripts/seed_cpp_embeddings_md_sync.py --dry-run
dc run --rm seed python scripts/seed_cpp_embeddings_md_sync.py   # calls Gemini; takes a while
```

## 5. Start the app

```bash
dc up -d --build
dc ps                       # all services "running"/"healthy"
dc logs -f caddy            # watch for "certificate obtained successfully"
```

Open https://raivanglobal.com.

## 6. Production settings in third-party consoles

| Service         | Setting                                                                      |
| --------------- | ---------------------------------------------------------------------------- |
| Google OAuth    | Redirect URI `https://raivanglobal.com/api/auth/callback/google`             |
| Microsoft Entra | Redirect URI `https://raivanglobal.com/api/auth/callback/microsoft-entra-id` |
| Razorpay        | Live keys in `.env.docker`; webhook URL pointing at the production domain    |
| Turnstile       | Add `raivanglobal.com` to the widget's hostnames                             |

Both provider ids match `src/lib/auth` (`google`, `microsoft-entra-id`).

### Microsoft Entra ID: required optional claim (S17)

Entra's `email` claim is not verified by Microsoft, so the app accepts an Entra sign-in only when the
ID token carries `xms_edov` (the email's domain owner is verified). In the app registration:
**Token configuration → Add optional claim → ID → `xms_edov` → Save** (accept the prompt to add the
Graph permission). Without it **every Entra sign-in is refused**, by design. Entra can never sign in as
`ADMIN_EMAIL`; the admin signs in with Google. Check, once Entra is on: a test user from another
tenant can sign in, and an account whose email is not domain-verified is refused. The `xms_edov`
value form (`true` or `1`) was taken from Microsoft's documentation, not yet seen in a real token
(L3 live check). Google sign-in likewise needs `email_verified: true`; right after deploying S17,
sign in as admin with Google to confirm nobody is locked out.

## 7. Backups (hourly, encrypted)

```bash
openssl rand -hex 32 > ~/.backup-passphrase && chmod 600 ~/.backup-passphrase
# store a copy of this passphrase OFF the server too
./deploy/backup.sh          # test once
crontab -e                  # add:
# 0 * * * * cd /home/deploy/app && ./deploy/backup.sh >> /home/deploy/backup.log 2>&1
```

Off-site copies: configure an rclone remote (`rclone config`, e.g. Cloudflare R2) and set
`BACKUP_RCLONE_REMOTE` in `.env.docker`. Until then the script warns that backups live only on
the server.

Cloudflare R2 notes (production uses `r2:raivan-db-backups`):

- Token: **Object Read & Write**, scoped to the one bucket. Do **not** set Client IP Address
  Filtering — R2 then rejects every S3 request with 403 even from the allowed IP.
- The remote needs `no_check_bucket = true` (the token cannot create buckets).
- Ubuntu's rclone 1.60 logs `NotImplemented (501)` on the first upload attempt and succeeds on
  retry; the uploaded object is byte-identical (verified by sha256 + test restore).

### Restore a backup

```bash
gpg --batch --decrypt --passphrase-file ~/.backup-passphrase backups/<file>.dump.gpg \
  | dc exec -T postgres pg_restore -U postgres -d raivan_global --clean --if-exists
```

Restore into a fresh or test database first when possible. `--clean` replaces existing objects.

## 8. Updating the site

Develop and run mock audits locally (`AI_MODE=fake`, see `ai-service/scripts/CLAUDE.md`).
Production is for a short check after deploy. Never set `AI_MODE` on the server: only `live`
starts there.

The server has no GitHub access (section 3), so code goes from your Mac with `deploy/ship.sh`.
Back up first (`./deploy/backup.sh` on the server), then from the repo on your Mac, on the
commit you want live:

```bash
deploy/ship.sh deploy@<VPS_IP> --dry-run   # lists files deleted from git since the last ship
deploy/ship.sh deploy@<VPS_IP>
```

A plain `git archive | tar -x` never deletes anything, so a file removed from git would stay on
the server, and a stale `.tsx` breaks the type-checked Docker build. `ship.sh` deletes exactly
the files that were in the last ship's list (`~/app/.shipped-files`) and are no longer in git;
files git never shipped (`.env.docker`, `secrets/`, `cpp-pdfs/`, backups) are never touched.
`~/app/.shipped-rev` holds the live commit.

**First ship with the script** (the server has no `.shipped-files` yet): pass the commit that is
live now, so files deleted since then are removed too. The script refuses to guess.

```bash
deploy/ship.sh deploy@<VPS_IP> --previous <commit now live> --dry-run
```

Then on the server:

```bash
cd ~/app
# only if prisma/migrations changed. --build matters: without it the old image
# runs, applies nothing new, and FastAPI then refuses to start on the schema check.
dc run --rm --build migrate
dc up -d --build
```

**OS security updates (S4).** Both Dockerfiles run `apk upgrade` / `apt-get upgrade`, but Docker
caches that layer, so a plain `--build` keeps the old packages. CI scans freshly built images and
fails on fixable high/critical findings; when it does, or about monthly, rebuild without the cache:

```bash
dc build --pull --no-cache nextjs fastapi migrate provision seed reencrypt
dc up -d
```

### One-time: admin database roles (migration `20261127120000_rls_admin_roles`)

Admin pages and report recovery now connect as separate `web_admin` / `app_admin` roles.
Before the first deploy that includes this migration:

`set-env.sh` only edits keys that already exist, so first copy the two `*_ADMIN_DB_PASSWORD`
placeholder lines from `.env.docker.example` into `.env.docker` (e.g. with `nano .env.docker`).

```bash
openssl rand -hex 32   # run twice; paste one value into each prompt below
./deploy/set-env.sh WEB_ADMIN_DB_PASSWORD
./deploy/set-env.sh APP_ADMIN_DB_PASSWORD
dc run --rm --build migrate
dc run --rm --build provision   # sets the new passwords, then verifies every role
dc up -d --build
```

Until both passwords are in `.env.docker`, `docker compose` refuses to start and names the missing one.

### One-time: error reporting (Sentry)

Two Sentry projects, one per service: `securemax-web` (Next.js) and `securemax-ai` (FastAPI).
Copy each DSN from Sentry → Project Settings → Client Keys (DSN). First copy the
`SENTRY_DSN_WEB=` / `SENTRY_DSN_AI=` placeholder lines from `.env.docker.example` into
`.env.docker`, then:

```bash
./deploy/set-env.sh SENTRY_DSN_WEB
./deploy/set-env.sh SENTRY_DSN_AI
dc up -d --build
```

Left empty, Sentry stays off. Only server errors are sent, with no request bodies, headers,
user data or local variables (`src/lib/monitoring/sentry.ts`, `ai-service/monitoring.py`).

Uptime monitors should poll `https://raivanglobal.com/api/health`: `200` means the web app,
the database and the AI service all answered; `503` means one of them did not.

### One-time: job heartbeats (Better Stack)

Each job pings its heartbeat URL on success and `<url>/fail` on failure; Better Stack alerts on
a failure ping or a missing one. Create four heartbeats in Better Stack:

| Heartbeat         | Env key                    | Period | Grace   |
| ----------------- | -------------------------- | ------ | ------- |
| DB backup         | `BACKUP_HEARTBEAT_URL`     | 1 hour | 30 min  |
| Daily scraper     | `HEARTBEAT_URL_SCRAPER`    | 1 day  | 2 hours |
| Weekly newsletter | `HEARTBEAT_URL_NEWSLETTER` | 1 week | 6 hours |
| LinkedIn briefing | `HEARTBEAT_URL_BRIEFING`   | 1 week | 6 hours |

Copy the four placeholder lines from `.env.docker.example` into `.env.docker`, then set each
with `./deploy/set-env.sh <KEY>` and run `dc up -d` (FastAPI reads the job URLs at start;
`backup.sh` reads its URL on every run).

### One-time: service tokens (S8)

The web app signs a short-lived token for every FastAPI call; FastAPI holds only the public key.

`set-env.sh` only edits existing keys, so first append the three placeholder lines from
`.env.docker.example` to `.env.docker` on the server (`SERVICE_TOKEN_PUBLIC_KEYS`, `SERVICE_TOKEN_KID`,
`SERVICE_TOKEN_PRIVATE_KEY`; skip any already there). Run the generator on the Mac or server (Node 24).

```bash
node scripts/generate-service-token-key.mjs k1 ~/k1.private     # prints the PUBLIC entry only
./deploy/set-env.sh SERVICE_TOKEN_PUBLIC_KEYS                   # paste: k1=<public base64>
./deploy/set-env.sh SERVICE_TOKEN_KID                           # paste: k1
./deploy/set-env.sh SERVICE_TOKEN_PRIVATE_KEY                   # paste the contents of ~/k1.private
shred -u ~/k1.private 2>/dev/null || rm -P ~/k1.private         # then delete the file
dc up -d
```

**Set all three before deploying the code that enforces tokens (S8 part 3)**: FastAPI refuses to start without `SERVICE_TOKEN_PUBLIC_KEYS` and the web app refuses to boot without the private key and `SERVICE_TOKEN_KID`. Check: FastAPI logs no `service token rejected` lines, a questionnaire start works, and Admin → health shows the AI service OK.
To rotate: make `k2`, set `SERVICE_TOKEN_PUBLIC_KEYS` to `k1=…,k2=…`, restart FastAPI, then switch the web
app's `SERVICE_TOKEN_KID` + private key to `k2`, restart, and drop `k1` from the public list.

### One-time: report-ready callback secret (S8)

FastAPI signs its "report finished" call to the web app with its own secret, not the service key.
Add `INTERNAL_CALLBACK_SECRET=CHANGE_ME` to `.env.docker` if it is not there, then:

```bash
./deploy/set-env.sh INTERNAL_CALLBACK_SECRET     # paste the output of: openssl rand -hex 32
dc up -d
```

The same value is used by both services (compose passes it to each). Set it **before** deploying the
code that requires it. `AI_SERVICE_KEY` is no longer used in production and can be removed from `.env.docker`.

### Rotating ENCRYPTION_KEY (S5)

Do it at once if the key may have leaked; otherwise on a schedule. One key string protects answers
and AI reasoning (FastAPI), report PDFs (FastAPI) and stored API keys (Next.js); it must be 64 hex
characters. Every ciphertext names the key that wrote it, so the old key keeps working while the
`reencrypt` job moves all data to the new one. This is the second permitted overwrite of audit data
(CLAUDE.md, Rule 15): the ciphertext changes, the plaintext never does.

1. **Backup first.** `./deploy/backup.sh`, and confirm the copy reached R2.
2. **New key, off the server first.** On your own machine run `openssl rand -hex 32` and save it
   in the password manager (dated) before it touches the server. Keep the old key's entry too.
3. **Switch.** The old key becomes read-only; new writes use the new key; old data still opens:

   ```bash
   cd ~/app
   cp .env.docker .env.docker.pre-rotation && chmod 600 .env.docker.pre-rotation
   OLD=$(sed -n 's/^ENCRYPTION_KEY=//p' .env.docker)
   sed -i '/^ENCRYPTION_KEY_PREVIOUS=/d' .env.docker
   printf 'ENCRYPTION_KEY_PREVIOUS=%s\n' "$OLD" >> .env.docker
   unset OLD
   ./deploy/set-env.sh ENCRYPTION_KEY       # paste the new key (hidden input)
   dc up -d nextjs fastapi
   ```

4. **Dry run.** `dc run --rm reencrypt`. Expect `undecryptable=0` on every table and the number of
   values to move. If any value cannot be decrypted, nothing was written: the log names the table
   and row ids; fix `ENCRYPTION_KEY_PREVIOUS` and repeat. Exit 3 means a bad configuration: a key that is not 64 hex chars, a missing `MIGRATE_DATABASE_URL`, or a database it cannot reach.
5. **Apply.** `dc run --rm reencrypt python scripts/reencrypt.py --apply | tee ~/rotation-$(date +%F).log`
   (counts and row ids only, no values). Exit 0 and "Done: every value uses the current key" is
   success. Exit 2: something changed while it ran, so run it again. Exit 1: it stopped; read why.
6. **Check.** Admin → API keys page loads, a paid report PDF opens, a test audit takes an answer.
7. **Retire the old key.** Delete the `ENCRYPTION_KEY_PREVIOUS=` line from `.env.docker`, delete
   `.env.docker.pre-rotation`, `dc up -d nextjs fastapi`. Note the date and the log's counts in
   MASTER.md.
8. **Backups.** Hourly backups taken before the rotation still hold data under the old key: keep
   the old key in the password manager until the last of them has aged out of R2, and treat them as
   exposed if that key leaked.

**Rollback** (any time before step 7): make the old key `ENCRYPTION_KEY` again and the new one
`ENCRYPTION_KEY_PREVIOUS`, then `dc up -d nextjs fastapi`. Values written under either key open.

## Troubleshooting

| Symptom                               | Check                                                                          |
| ------------------------------------- | ------------------------------------------------------------------------------ |
| Caddy can't get a certificate         | DNS must point at the VPS and be **grey cloud** until the first cert is issued |
| `UntrustedHost` from NextAuth         | `AUTH_TRUST_HOST=true` is set in `docker-compose.prod.yml`                     |
| Next.js exits at boot naming env vars | `validateServerEnv()` — fill the named values in `.env.docker`                 |
| Postgres won't start: key permissions | Re-run `sudo chown 999:999 secrets/pg-tls/*` and `chmod 600 server.key`        |
| Report PDF generation fails           | `dc logs fastapi` — Chromium is installed in the image (Playwright)            |
| No "report ready" email               | `RESEND_API_KEY` set; sending domain verified in Resend; `dc logs fastapi`     |
