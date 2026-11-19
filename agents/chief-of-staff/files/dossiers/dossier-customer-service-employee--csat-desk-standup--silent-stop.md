# csat-desk-standup on customer-service-employee: no run record since 2026-11-06, and the desk's scheduled jobs were removed on 2026-11-13

- fault: customer-service-employee--csat-de<ask the user for …>
- class: silent-stop
- open since: 2026-11-09
- employee root: /workspace/customer-service-employee
- routine file: /workspace/customer-service-employee/routines/csat-desk-standup/SKILL.md
- fleet state read from: fleet/fleet.json, generated 2026-11-16

## What is happening
The desk standup has left no run record for five weekdays, 2026-11-09 to 2026-11-13 (fleet/fleet.json, csat-desk-standup row, periods_open 5). The inbox sweep, reply desk and churn watch are silent for the same days, so this is the whole customer-service desk, not one routine. The same pattern covers the four sales-employee weekday routines.

## The first record that shows it
n/a (no record shows this). The last record before the silence is 2026-11-06 | customer-service-employee runlog.jsonl line 23 | status ok (fleet/fleet.json, last_record_line 23).

## What changed around that date
- 2026-11-06 | /workspace/customer-service-employee/ | every file in the folder carries the modified time 2026-11-06 20:42 and nothing has moved since (ls -la of the folder, read 2026-11-16)
- 2026-11-13 | the member deleted every csat-* and sales-* scheduled routine to free routine slots; the kit folders were left on disk (Grok Bot memory note learned 2026-11-14)
- 2026-11-16 | this host's routine list holds no csat-* or sales-* routine at all (automation status shown to this run)

## Three candidate causes
1. The scheduled jobs were removed on purpose on 2026-11-13, and nothing was ever re-registered | evidence: Grok Bot memory note of 2026-11-14 recording the deletion, and the 2026-11-16 routine list with no csat-* entry
2. For 2026-11-09 to 2026-11-12 the jobs were already missing, lost when the folder was restored on 2026-11-06 | evidence: every file dated 2026-11-06 20:42; no skipped-out-of-window record for the routine after line 23; the sibling dossier for csat-inbox-sweep reaches the same reading from schedule-commands.txt
3. n/a (no record shows this). A routine-level failure is ruled out, because there is no run record at all after line 23, not a failed one

## What it has cost
Cost: n/a (no record carries counts above zero for this routine). It has missed 5 eligible runs since 2026-11-09 (fleet/fleet.json).

## The one line to paste
No correction line fits, because the routine's instructions are not what is wrong, and the removal looks deliberate.
Decision for you: if the customer-service and sales desks are parked on purpose, say so in /workspace/chief-of-staff-employee/RELEASES.md or in a reply to the brief and this fault family can be closed as retired. If you want them back, register the tasks listed in /workspace/customer-service-employee/schedule-commands.txt with Australia/Brisbane as the timezone.

## What this does not tell you
- whether the member intends to bring the desks back: n/a (only the member knows)
- whether any support mail arrived unanswered since 2026-11-06: n/a (the evidence would be in mailbox files this Employee does not read)

## History
- 2026-11-16 | first written, silent-stop, open since 2026-11-09; supersedes the registration advice in the csat-inbox-sweep dossier, since the removal on 2026-11-13 looks deliberate
