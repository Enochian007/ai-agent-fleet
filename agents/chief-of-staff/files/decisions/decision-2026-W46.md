Decisions, week 2026-W46. No metrics page and no market page exist this week, so this brief reads from `fleet/fleet.json`, `brief-latest.md`, `runlog.jsonl`, the charter, the decision ledger and 2 new dossiers. Eight earlier moves stay open on the register and are not repeated. Two moves this week; no third had evidence on both sides.

## 1. Decide whether the Customer Service and Sales Employees should run, then register their jobs in Brisbane time or pause both
### The case for
- Eight customer service and sales weekday silent stop faults were raised this week, `runlog.jsonl` (cos-fleet-reconcile, 2026-11-13).
- Each of those faults shows periods open `4`, missed 2026-11-09 to 2026-11-12, `fleet/fleet.json`.
- The dossier finds no csat routine on this host's routine list, while the kit's own command list names them, `dossiers/dossier-customer-service-employee--csat-inbox-sweep--silent-stop.md`.
- The fleet now reads `38` running, `14` stopped, `9` open faults, `runlog.jsonl` (cos-fleet-reconcile, 2026-11-13), against priority 3, getting the Employees firing on schedule, `charter/priorities.md`.
### The case against
- The last five inbox sweep records show `+0 new, +0 stale`, `dossiers/dossier-customer-service-employee--csat-inbox-sweep--silent-stop.md`, so the desk had nothing to work on before it stopped.
- Its last record was partial because no support mailbox is named or connected on this computer, same dossier, so registered jobs would keep running against an empty input.
- No priority in `charter/priorities.md` mentions support or sales.
### What would have to be true
- You still want a support desk and a sales desk working for this business.
- The jobs are missing from the scheduler rather than registered and failing.
### What it costs if it is wrong
- Registering: eight daily jobs that record runs with nothing to process. Pausing: `8` faults closed by choice, reopened later with one command list each.
### The cheapest test
- Register `csat-inbox-sweep` alone first, or pause both desks | shows up as the csat-inbox-sweep fault closed in `fleet/fleet.json` | visible by 2026-11-20

## 2. Read the failed run output for this week's weekly jobs on the Web Dev and SEO Employees and clear the stale platform guard claim
### The case for
- web-dependency-run, seo-calendar-refill and seo-answer-visibility left no record on their due days, `brief-latest.md` (2026-11-13).
- web-platform-guard has periods open `2`, missed 2026-W45 and 2026-W46, `fleet/fleet.json`.
- Its 2026-11-09 run took a claim with spent_ms `0` and never finished, `dossiers/dossier-web-dev-employee--web-platform-guard--silent-stop.md`.
- The failure reason sits only in the failed run's own output, which no Chief of Staff routine reads, same dossier.
### The case against
- The same kits' daily routines kept recording, as the reconcile counted `38` running, `runlog.jsonl` (cos-fleet-reconcile, 2026-11-13), so the cost is weekly checks, not daily work.
- A similar repair move for this kit's own market and metrics jobs has sat unticked since 2026-10-30, `decisions/decisions.jsonl`, and those jobs failed again this week, `brief-latest.md`.
### What would have to be true
- The weekly failures share a cause you can read in the run output, rather than four separate faults.
### What it costs if it is wrong
- About fifteen minutes reading four run outputs that turn out to hold no error text.
### The cheapest test
- Read the 2026-11-09 web-platform-guard output before its next run on 2026-11-16 | shows up as the web-platform-guard fault closed in `fleet/fleet.json` | visible by 2026-11-20

## Why I might be wrong about the top move
- A similar register the jobs move for the Web Dev Employee has waited unticked since 2026-10-23, `decisions/decisions.jsonl`, so a third jobs move may simply age beside it; and the support desk's last records found `+0 new`, `dossiers/dossier-customer-service-employee--csat-inbox-sweep--silent-stop.md`.
