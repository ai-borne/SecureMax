# Penetration test brief (S10c)

Written to be handed to a testing firm. **Do not send it until the "Before the test" list is done.**
Internal notes are marked _[internal]_ and must be removed from the copy that goes out.

## 1. About the system

Raivan Global (`raivanglobal.com`) is a physical security audit service for high-net-worth
individuals and enterprises. A signed-in user answers an AI-guided questionnaire about their
property or facility, then pays to unlock a PDF audit report. Answers, the AI's reasoning and the
report PDFs are sensitive: they describe weaknesses in real people's homes and companies.

| Part          | What it is                                                                      |
| ------------- | ------------------------------------------------------------------------------- |
| Web app       | Next.js 16 (App Router): pages, API routes, sign-in, payments, admin panel      |
| AI service    | Python FastAPI, internal only (not reachable from the internet)                 |
| Database      | PostgreSQL 16 with row-level security and six least-privilege application roles            |
| Edge          | Caddy (HTTPS) on one VPS in India; Cloudflare DNS                               |
| Third parties | Google and Microsoft sign-in, Razorpay payments, Gemini, Resend email, LinkedIn |

## 2. Before the test _[internal]_

| #   | Item                                                                                                                                                                                       | Status                                                         |
| --- | ------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------ | -------------------------------------------------------------- |
| 1   | **A staging copy exists.** None does today. Test it, not production: separate domain, database, secrets, Razorpay **test** mode, no real client data, reachable only from the tester's IPs | Open: build it (a second Compose project on the VPS is enough) |
| 2   | S17 (Entra email trust) deployed, and the Entra `xms_edov` claim set if Entra is on staging                                                                                                | Code done 2026-12-16; deploy and set up pending                |
| 3   | Confirm `POST /api/dev/unlock-payment` returns 404 on staging. It is gated only by `NODE_ENV`, and has no test                                                                             | Open                                                           |
| 4   | A monitored security mailbox for findings and a named backup contact                                                                                                                       | Open (`security.txt` uses the support mailbox for now)         |
| 5   | A lawyer has read the notification pages and any NDA the firm sends                                                                                                                        | Open (legal flag in `05-notification-duties.md`)               |
| 6   | Fresh backup of the staging database, and a way to rebuild it                                                                                                                              | Open                                                           |
| 7   | Test accounts created (section 6), with no real personal data                                                                                                                              | Open                                                           |
| 8   | Agree the rules of engagement (section 7) and the test window in writing                                                                                                                   | Open                                                           |
| 9   | Tell the monitoring: ask the firm for source IPs; expect Sentry and fail2ban noise                                                                                                         | Open                                                           |

## 3. Scope

**In scope (staging only):**

- The web app at the staging domain: every page and every route under `/api/`, listed in section 4.
- The admin panel and its 26 API routes (`/admin`, `/api/admin/*`), using the test admin account.
- Sign-in with Google and Microsoft Entra ID (test tenant), session handling, cookie flags, the
  `callbackUrl` handling, consent and onboarding gates.
- The Razorpay flow (test mode): order creation, client verify call, signed webhook.
- The AI path as an attack surface: questionnaire answers go to Gemini; scraped articles go into
  reports and a LinkedIn draft.
- The report PDF generation and download.
- The database from the application's point of view: tenant isolation, injection, privilege.
- Transport and headers: TLS configuration, CSP (nonce-based), HSTS, cookies, CORS.
- Containers and the host **configuration review** (read-only, shared with the firm), not exploitation.

**Out of scope:**

- Production, and any real client or personal data.
- Denial-of-service or load testing, and brute-forcing passwords or one-time codes at volume.
- Social engineering, phishing or physical access involving our staff, partners or clients.
- The third parties themselves: Google, Microsoft, Razorpay, Cloudflare, Hostinger, Gemini, Resend, LinkedIn.
  Test how we use them, not them.
- The AI service from outside: it is not exposed. Reaching it from the web app is in scope.

## 4. Attack surface

Public pages: `/`, `/privacy`, `/terms`, `/intelligence`, `/auth/signin`, `/auth/error`, and
`/.well-known/security.txt`.

Signed-in pages: `/dashboard`, `/questionnaire`, `/payment`, `/report`, `/checklist`, `/enterprise`,
`/onboarding`. Admin pages under `/admin`.

API routes (outside admin): `/api/auth/[...nextauth]`, `/api/consent`, `/api/coupon/redeem`,
`/api/dashboard/sessions`, `/api/health`, `/api/internal/report-notify` (signed callback from the AI
service), `/api/newsletter/[id]/image`, `/api/payment`, `/api/questionnaire`, `/api/report`,
`/api/user/erasure`, `/api/user/profile`, `/api/webhooks/razorpay`, and the dev-only
`/api/dev/unlock-payment` (must be 404).

## 5. What matters most (test these first)

1. **Tenant isolation.** One user must never read, write or unlock another user's sessions, answers,
   reports or checklist. Try every route above with a second account's identifiers (IDOR), and the
   database role boundaries behind them.
2. **Payment bypass.** Get a report PDF without a real payment: replay or forge the webhook,
   tamper with the verify call, reuse a coupon, race two requests.
3. **Privilege escalation to admin.** Reach `/admin` or `/api/admin/*` as a normal user; take over
   the admin identity through sign-in (email claims across Google and Entra); abuse the 8-hour
   admin window or the role check.
4. **Data exposure at rest and in transit.** Answers, AI reasoning and PDFs are AES-256 encrypted in
   the database. Look for plaintext leaks in responses, errors, logs, email, caching and URLs.
5. **Prompt injection.** Can a questionnaire answer or a scraped article change the AI's behaviour,
   leak other users' data or the system prompt, or put attacker content into another client's
   report or the LinkedIn company page?
6. **Server-side request forgery** through the scraper and any URL a user or admin can supply.
7. **Service-to-service trust.** Forge or replay the signed token the web app sends to the AI
   service, or the report-ready callback.
8. **Erasure and consent** (DPDP): can a user be erased incompletely, or someone else's data erased?
9. **Business logic and abuse:** rate limits, Turnstile bypass, mass sign-up, the free-audit limit.
10. **Standard web issues:** the OWASP Top 10 and ASVS level 2, including CSRF on Server Actions,
    open redirects, cookie flags, header and TLS configuration.

## 6. Test accounts and environment

We provide on staging (created by us, never real people):

| Account                                 | Purpose                                                      |
| --------------------------------------- | ------------------------------------------------------------ |
| `hni-1`, `hni-2`                        | Two ordinary users on the HNI track, for cross-account tests |
| `enterprise-1`                          | Enterprise track, including the proposal pages               |
| `admin-test`                            | The admin role on staging. Admin signs in with Google only   |
| A paid and an unpaid session on `hni-1` | To test report and payment gates                             |
| Razorpay test keys and test cards       | Payment flow in test mode                                    |
| A coupon code                           | To test redemption and abuse                                 |

Credentials are shared through the firm's agreed secure channel, never email, and rotated after
the test. The staging environment runs `AI_MODE=live` with a **separate, budget-capped Gemini key**
so a loop cannot run up a bill.

## 7. Rules of engagement

- **Window:** agreed dates and hours in IST; testing outside it stops.
- **Source IPs:** the firm tells us its addresses; staging allows only those.
- **Safe actions only:** no data destruction, no persistence on the host, no pivoting off staging.
  Anything that could change shared state outside staging needs our written OK first.
- **Stop and call us at once** if you reach real personal data, production, a third party's
  systems, or find a critical issue under active attack. Phone and mailbox are given in the contract,
  not in this brief.
- **Rate:** keep to a rate that does not degrade the service; we will say if it does.
- **Data:** nothing leaves the firm's controlled systems; findings are encrypted in transit and at
  rest; test data and evidence are deleted at the end and the firm confirms it in writing.
- **Disclosure:** findings are confidential to us until fixed. We may share a summary with clients
  on request.
- **Safe harbour:** we will not take action against good-faith testing inside this scope. _[internal:
  wording to be settled with the lawyer before sending]_

## 8. Already fixed: please try to break these, not skip them

| Control                                     | What was done                                                                                   |
| ------------------------------------------- | ----------------------------------------------------------------------------------------------- |
| CSP (S1)                                    | Per-request nonce, no `unsafe-inline` for scripts                                               |
| Prompt injection (S2)                       | Scraped text marked as untrusted before it reaches Gemini                                       |
| Admin sessions (S3)                         | Role re-read from the database on every request; 8-hour admin limit                             |
| Key rotation (S5)                           | Key-id-tagged ciphertext and a re-encryption job (drilled locally)                              |
| Container hardening (S6)                    | `no-new-privileges`, dropped capabilities                                                       |
| Scraper SSRF and size limits (S7, S24, S25) | One URL validator, redirect and private-address checks, byte caps                               |
| Service tokens (S8)                         | Signed short-lived per-request tokens from web app to AI service                                |
| Payment (S12 to S15)                        | Webhook endpoint, signature checked first, safe redirect handling                               |
| Dependencies (S16, S18)                     | Framework and Prisma upgrades                                                                   |
| Identity (S17)                              | Google needs a verified email; Entra needs the domain-verified claim and can never be the admin |
| Database                                    | Row-level security, least-privilege roles, audit table is append-only for the app               |

## 9. Known open items: tell us if you find more, but these are already on our list

- No WAF or DDoS protection in front of Caddy (S9).
- CI findings and unpinned Python requirements, unscanned images, unfixed Debian findings in the
  backend image (S20 to S23).
- Client sessions cannot be revoked one by one; scraper and newsletter jobs cannot be paused singly.
- No log retention beyond the container defaults.
- `style-src` allows `'unsafe-inline'`.

## 10. What we need back

- An **executive summary** a non-technical owner can act on, and a technical report.
- For each finding: title, severity with the method named (CVSS 3.1 or 4.0), affected route or
  component, **reproduction steps and a proof of concept**, impact in terms of our data, and a fix suggestion.
- A mapping to OWASP Top 10 or ASVS where it fits.
- **One free retest** of fixed findings, with a short confirmation letter we can show clients.
- A statement of what was **not** tested and why.
- Critical and high findings reported the **same day** they are confirmed, not at the end.

## 11. Choosing the firm _[internal]_

- Prefer a firm **empanelled with CERT-In** (list on `cert-in.org.in`): enterprise clients in India
  often ask for it, and the report carries more weight.
- Ask for: named testers and their certifications (OSCP, CREST or equivalent); a sample report with
  client data removed; whether the retest is included; data residency (findings stored in India);
  insurance; an NDA; the price for this scope and for a retest; the earliest start date.
- Ask how they test AI features. Prompt injection is a new area; a firm that has done it before is better.
- Get two or three quotes. Do not let a vendor define the scope: this brief does.

## 12. After the test _[internal]_

1. Triage every finding the same day it arrives; critical and high first.
2. Each real finding becomes a numbered MASTER.md row (`S26` onward), fixed test-first.
3. Retest, get the confirmation letter, keep it with the report.
4. If a finding shows that real data was exposed, it is an incident: start at `incident-response/README.md`.
5. Update this brief for the next test (yearly, or after major changes).
