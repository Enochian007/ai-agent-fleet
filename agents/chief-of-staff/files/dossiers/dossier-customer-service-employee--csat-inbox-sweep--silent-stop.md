# csat-inbox-sweep on customer-service-employee: the weekday inbox sweep has left no run record since 2026-11-06

- fault: customer-service-employee--csat-inbox-sweep--silent-stop
- class: silent-stop
- open since: 2026-11-09
- employee root: /workspace/customer-service-employee
- routine file: /workspace/customer-service-employee/routines/csat-inbox-sweep/SKILL.md
- fleet state read from: fleet/fleet.json, generated 2026-11-13

## What is happening
The weekday sweep that captures new support items has produced nothing for four weekdays, 2026-11-09 to 2026-11-12 (fleet/fleet.json, csat-inbox-sweep row). The same silence covers the desk standup, reply desk and churn watch on this Employee, so the whole desk has stopped, not one routine.

## The first record that shows it
n/a (no record shows this). The last record before the silence is 2026-11-06 | customer-service-employee runlog.jsonl line 22 | status partial | "support-mailbox: no mailbox named or connected on this computer"

## What changed around that date
- 2026-11-06 | /workspace/customer-service-employee/state/ | every state file and run lease in the folder carries the same modified time, 20:42 on 2026-11-06, and none has moved since
- /workspace/customer-service-employee/CHANGELOG.md holds no amendment dated near 2026-11-09, and the routine's Corrections section holds no lines (SKILL.md line 678)

## Three candidate causes
1. The scheduled jobs are not registered on this host any more | evidence: this host's routine list holds no csat-* routine at all, while schedule-commands.txt lines 6 to 8 name csat-inbox-sweep as a recurring task for the parent Grok Bot session to create
2. The jobs were created once and lost when the folder was restored on 2026-11-06 | evidence: state/ files all dated 2026-11-06 20:42, and runlog.jsonl shows records up to line 27 on that day and none after
3. n/a (no record shows this). A window or timezone skip is ruled out, because runlog.jsonl holds no skipped-out-of-window record for csat-inbox-sweep on any silent day

## What it has cost
Cost: n/a (its outputs carry no counts that are above zero). The last five records show "+0 new, +0 stale" (runlog.jsonl lines 1, 6, 11, 17, 22). It has missed 4 eligible runs since 2026-11-09 (fleet/fleet.json).

## The one line to paste
There is no correction line for this one, because the routine's instructions are not what is wrong.
Fix: register the recurring tasks listed in /workspace/customer-service-employee/schedule-commands.txt (csat-inbox-sweep first), using Australia/Brisbane as the timezone so the run window matches the box clock. The same fix covers the sibling csat and sales desk faults.

## What this does not tell you
- why the jobs stopped: n/a (the evidence would be in this host's scheduler, which is not a file this Employee reads)
- ticket queue and mailbox files: n/a (the evidence would be in files this Employee does not read)

## History
- 2026-11-13 | first written, silent-stop, open since 2026-11-09
- 2026-11-16 | still open with no new run record; new context: the member removed all csat-* and sales-* scheduled routines on 2026-11-13, so the silence now looks deliberate. See dossier-customer-service-employee--csat-de<ask the user for …>.md
