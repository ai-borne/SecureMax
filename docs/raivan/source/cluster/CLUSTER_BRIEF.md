# Cluster brief — dedupe and sub-categorise security-audit tasks

## Input
Your INPUT file lists tasks extracted from 7 security manuals, grouped under `## CODE` headings.
Each line: `- [M<manual>( IT)] <task> (L<line refs>)`. `M01`..`M07` = source manual; `IT` = IT/cyber-side flag.
Read the WHOLE input file (use the Read tool in 250-line chunks until the end). Every input line must be
accounted for in your output — completeness is the priority.

## Do
1. Within each CODE, group tasks into 4–12 **sub-categories** that an auditor would recognise
   (e.g. under TECH: "CCTV / video surveillance", "Intrusion detection & alarms", "Control room & monitoring",
   "Power, network & resilience", "Lifecycle & maintenance"). Name them in plain English.
2. Inside each sub-category, merge tasks that are the SAME check (even if worded differently or from different
   manuals) into one entry. Keep tasks that differ in substance as separate entries. Do not drop anything that
   is a distinct check. Never invent tasks that aren't in the input.
3. Each output entry: `- <clear imperative task, <=25 words> [M01 L123; M07 L456]` and append ` (IT)` if any
   merged source was IT-flagged. Preserve ALL manual+line refs of everything merged into it.
4. Drop only entries that are clearly not an audit task at all (pure theory/history). List each dropped
   entry verbatim in a `## DROPPED` section at the end with a 3-5 word reason. Fail loud.
5. If a task clearly belongs to a different CODE than the one it sits under, move it to the best CODE inside
   your file if that CODE is in your group; otherwise list it under `## MISFILED (belongs to <CODE>)`.

## Output
Write your OUTPUT file (path in your prompt) as markdown:
```
# <CODE> — <name>
## <Sub-category> (<n> tasks)
- ...
```
Write the file incrementally (append per CODE with Bash heredoc `cat >> OUT <<'EOF'`) so nothing is lost.

## Final reply (<=200 words, no task lists)
- input lines read vs total input lines (must match);
- per CODE: input count -> output entries, and the sub-category names with counts;
- number DROPPED and MISFILED;
- anything you were unsure about.
