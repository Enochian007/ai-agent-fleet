Decisions, week 2026-W44. Read from fleet/fleet.json, runlog.jsonl, the charter, the decision ledger and 1 dossier. No metrics page and no market page exist this week, so both moves argue from fleet records. Last week's three moves are still open on the register and are not repeated here.

## 1. Find out why the market sweep and the metrics review failed on their first runs, and get both recording before next Wednesday
### The case for
- Both missed their first scheduled day with `0` records in the window, `fleet/fleet.json`.
- Neither left a run record or a claim at all: no line for either in `runlog.jsonl`, and no file for either under `state/run-leases`, so they stopped before their own first check.
- The monthly review already ran without a metrics page and could score nothing, `runlog.jsonl` line `6`, and this brief has no measured figure to argue from.
- Getting the Employees firing on schedule is priority `3` in `charter/priorities.md`.
### The case against
- The other routines on this machine ran today, `runlog.jsonl` lines `5`, `6` and `7`, so the host is not down and a second try may simply work.
- Each routine has only `1` eligible period behind it, `fleet/fleet.json`, which is thin evidence of a lasting fault.
### What would have to be true
- The failure happens before either routine writes anything, so its cause is in how the job is launched rather than in its instructions.
- A failure on the first run repeats on the next one unless something changes.
### What it costs if it is wrong
- About fifteen minutes of your time reading two failed runs, against two runs that would have recovered without you.
### The cheapest test
- Read the failed run of each once, fix what it shows, then wait for next week | shows up as a market sweep and a metrics review record in `runlog.jsonl` and a page under `metrics/` | visible by 2026-11-06

## 2. Write your own priorities and say what the business is, in place of the three the kit guessed
### The case for
- All three priorities are marked derived and untested, `charter/priorities.md`, so every move ranked against them rests on a guess.
- The business page says what is sold is not public and the landing URL is not found, `charter/business.md`.
- Its category heading is a working assumption that it says is wrong if QuantumApp is something else, `charter/business.md`.
- None of the `3` moves proposed so far has been ticked, `charter/priorities.md` under Calibration, which may mean they aimed at the wrong things.
### The case against
- The register first showed those `3` rows only this morning, `decisions/REGISTER.md`, so no ticks yet is expected rather than a signal.
- The monthly review already rewrites priorities on evidence, `runlog.jsonl` line `6`, so the kit corrects itself in time without you.
### What would have to be true
- You have a view of what this business is that differs from what the public pages showed on 2026-10-22.
### What it costs if it is wrong
- About twenty minutes writing a few lines under Corrections in two charter files.
### The cheapest test
- Add your corrections, then read next Friday's brief | shows up as priorities no longer marked derived in `charter/priorities.md` | visible by 2026-11-06

A third move was not written: without a metrics or market page, no other candidate had two cited clauses on each side.

## Why I might be wrong about the top move
- The fault check, the review and the reconcile all ran on schedule today, `runlog.jsonl` lines `5`, `6` and `7`, and the reconcile recovered on its own after missing its first mornings, `fleet/inbox.jsonl` resolution dated 2026-10-30, so these two may recover the same way without you.
