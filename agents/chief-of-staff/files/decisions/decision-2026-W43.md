Decisions, week 2026-W43. Read from fleet/fleet.json, runlog.jsonl, brief-latest.md and the charter. No metrics page, no market page and no dossiers exist yet this week, so every move below argues from fleet records only.

## 1. Find out why this morning's reconcile did not record, and get it running again before Monday
### The case for
- The morning reconcile left no record for `2026-10-23` in `runlog.jsonl`, the first scheduled morning it was due.
- The afternoon fault check found the fleet file still dated `2026-10-22` and said so in its record, `runlog.jsonl` line `4`.
- The register is rendered by the reconcile alone and still reads `0` rows, `decisions/REGISTER.md`, so the moves on this page cannot reach you as tick boxes until it runs.
### The case against
- The same routine ran clean by hand on `2026-10-22`, `runlog.jsonl` line `1`, so the routine itself is not broken.
- The fault check fired on schedule at `14:48` on `2026-10-23`, `runlog.jsonl` line `4`, so the scheduler works and one missed morning may clear itself on Monday.
### What would have to be true
- The miss came from something that will repeat, such as the run itself erroring, rather than a one off hiccup on the host.
- Nobody else is already looking at the failed run.
### What it costs if it is wrong
- About ten minutes of your time reading one failed run, against nothing lost if Monday's run would have recorded anyway.
### The cheapest test
- Leave it alone until Monday morning and look for a reconcile line dated `2026-10-26` | shows up in `runlog.jsonl` | visible by 2026-10-27

## 2. Confirm the Web Dev Employee's eight jobs are scheduled, and register any that are not
### The case for
- Six of its eight routines had `0` records in the last reconciled window, `fleet/fleet.json`.
- Its own run log said it had no scheduled job yet, as carried into `brief-latest.md` under Waiting on you.
- Getting both Employees firing is priority `3` in `charter/priorities.md`, and the first full week of records depends on it.
### The case against
- That window was only `46.6` hours long and every routine shows `0` eligible periods, `fleet/fleet.json`, so zero records was expected rather than a fault.
- The fleet file is a day stale, `runlog.jsonl` line `4`, so the jobs may already be firing and this move would cost you a check for nothing.
### What would have to be true
- Registering those jobs is something you do by hand, since this kit never registers another Employee's jobs.
### What it costs if it is wrong
- One look at a schedule list that turns out to be complete.
### The cheapest test
- Check its schedule once | shows up in records per routine in `fleet/fleet.json` | visible by 2026-10-30

## 3. Push the first code into the QuantumApp repository
### The case for
- The repository read as empty with size `0`, `charter/business.md`, so the Web Dev Employee has nothing to watch.
- Its inventory refresh ended `partial` on `2026-10-22`, `fleet/fleet.json`, and its code fields stay empty until code lands, `brief-latest.md`.
- It is priority `1` in `charter/priorities.md`.
### The case against
- That priority is marked derived, not stated by you, `charter/priorities.md`.
- The emptiness was read on `2026-10-22`, `charter/business.md`, and nothing this week has read it since, so code may already be there.
### What would have to be true
- QuantumApp is still the repository you want watched as the business.
### What it costs if it is wrong
- One commit's worth of your time, and a month before the inventory refresh reads it again.
### The cheapest test
- Push one commit, then wait for the monthly inventory refresh | shows up as its status in `fleet/fleet.json` | visible by 2026-11-03

## Why I might be wrong about the top move
- The scheduler demonstrably fired the fault check on time on `2026-10-23`, `runlog.jsonl` line `4`, and the reconcile itself finished `ok` the night before, `runlog.jsonl` line `1`, so the likeliest reading is a single missed run that Monday fixes without you.
