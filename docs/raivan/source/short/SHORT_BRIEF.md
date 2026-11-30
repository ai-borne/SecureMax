# Brief — write 3–5 word mobile labels for security-audit tasks

Each input line is: `id|code|sub-category|full task`.
Write ONE short label per task for a phone screen. Read the whole input file (Read tool, 250-line chunks,
until the end). Every id must get exactly one label — no skipping, no merging, no extra ids.

## Label rules
- **3 to 5 words.** Count hyphenated words as one. Never more than 5.
- Lead with what is being checked or done; drop "verify / ensure / assess" unless the verb IS the meaning
  (e.g. "Test alarm response time", "Brief children on strangers").
- Keep the specific thing that makes this task different from its neighbours in the same sub-category
  (e.g. "NDA before vendor access", "NDA clause template review", "NDAs cover JV partners"), so labels are
  not near-identical.
- Plain English, Indian/British spelling, no trailing full stop, sentence case.
- Keep standard acronyms readers know: CCTV, NDA, BIA, EOC, CPTED, TSCM, OPSEC, KPI, SOC, VPN, MFA, HR, IP.
- Never add facts that are not in the task. Never mention line numbers.

## Output
Write `id|label` lines to your OUTPUT file (path in your prompt), in input order, appending after every
chunk with Bash heredoc (`cat >> OUT <<'EOF' ... EOF`) so nothing is lost.

When done, run: `awk -F'|' '{n=split($2,w," "); if(n<3||n>5) print}' OUT` and fix any line it prints
(rewrite in place with a short script or re-append corrected lines and remove the old ones).

## Final reply (<=80 words)
Input lines vs output lines (must match), and how many labels you had to fix for length.
