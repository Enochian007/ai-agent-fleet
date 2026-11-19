# web-site-sweep on web-dev-employee: the daily site sweep has never run once

- fault: web-dev-employee--web-site-sweep--silent-stop
- class: silent-stop
- open since: 2026-10-30
- employee root: /workspace/web-dev-employee
- routine file: /workspace/web-dev-employee/routines/web-site-sweep/SKILL.md
- fleet state read from: fleet/fleet.json, generated 2026-10-30

## What is happening
The Web Dev Employee's weekday site sweep has never produced a single record, so no health checks, incidents or error fingerprints have reached its board since install on 2026-10-22. The same is true of web-fix-runner, and web-standup has not run since 2026-10-22 (fleet/fleet.json, faults list).

## The first record that shows it
2026-10-22 | web-dev-employee runlog.jsonl line 2 | status partial | the last record before the silence, written by web-inventory-refresh at install; no web-site-sweep record exists at any line of that file (2 lines total)

## What changed around that date
- 2026-10-22 | web-dev-employee runlog.jsonl line 2 | blocker quoted: "scheduled jobs not registered by this run, the Grok Bot parent registers them as routines"
- 2026-10-22 | charter/fleet-map.md line 46 | "registration: not registered by its own install run, per its own run log"
- 2026-10-23 | decisions/decision-2026-W43.md | this kit already proposed registering these eight jobs (decision d-web-dev-employee-jobs-register); no record since shows it done
- web-dev-employee improvements/CHANGELOG.md holds no amendments, and the routine's Corrections section holds no lines (routines/web-site-sweep/SKILL.md line 737)

## Three candidate causes
1. The scheduled job was never registered | evidence: web-dev-employee runlog.jsonl line 2, blocker "scheduled jobs not registered by this run"; web-dev-employee state/ holds no web-site-sweep.json, so the routine has never started; schedule-commands.txt line 3 still holds the unregistered entry "cron: 45 6 * * 1-5"
2. The machine was asleep | ruled out: chief-of-staff-employee runlog.jsonl lines 5 and 6 show routines on this same machine running on 2026-10-30
3. A third cause could not be evidenced, n/a (no record shows this)

## What it has cost
n/a (its outputs carry no counts), because the routine has never produced a healthy record. It has missed 5 eligible weekday runs, read from fleet/fleet.json (eligible_periods_missed).

## The one line to paste
There is no correction line for this one, because the routine's instructions are not what is wrong. The fix is outside every SKILL.md: register the Web Dev Employee's scheduled jobs as Grok Bot routines, using the eight entries in /workspace/web-dev-employee/schedule-commands.txt, starting with line 3 for web-site-sweep (weekdays at 06:45, Australia/Sydney). Registering all eight also clears the web-standup and web-fix-runner faults.

## What this does not tell you
- web-dev-employee state/web-site-sweep.json: does not exist, so there are no cursors to read
- web-dev-employee digest web-latest.md: n/a (not read this run)

## History
- 2026-10-30 | first written, silent-stop, open since 2026-10-30
- 2026-11-02 | still open, no record yet; a web-site-sweep routine is now registered on this host, weekdays at 06:45 Australia/Brisbane, first scheduled fire 2026-11-03
