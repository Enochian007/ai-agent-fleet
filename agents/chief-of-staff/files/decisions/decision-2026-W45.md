Decisions, week 2026-W45. Read from metrics/metrics-2026-W45.md, market/market-2026-W45.md, fleet/fleet.json, the charter, the decision ledger and 2 dossiers. Five earlier moves stay open on the register and are not repeated.

## 1. Tick accept, reject, or defer on every open row on the decision register
### The case for
- Decisions accepted and done sit at `0` and `0`, `metrics/metrics-2026-W45.md`.
- Decisions proposed all time sit at `5`, with `0` proposed in this window, `metrics/metrics-2026-W45.md`.
- Calibration still reads `n/a (too few closed decisions)`, `charter/priorities.md`.
- All five register rows still have empty boxes, `decisions/REGISTER.md`.
### The case against
- Last week's repair move still shows status `proposed`, `decisions/decisions.jsonl`, yet both a metrics page and a market page exist this week, `metrics/metrics-2026-W45.md`, `market/market-2026-W45.md`.
- The fleet recorded `109` runs this window without any accepted decision, `metrics/metrics-2026-W45.md`.
### What would have to be true
- At least one open row is wrong enough that leaving it open keeps later briefs aiming at the wrong work.
- A closed row is how this kit scores advice, so ticks are the input the monthly review needs.
### What it costs if it is wrong
- About ten minutes ticking five boxes, against a register that was already ageing harmlessly.
### The cheapest test
- Tick every open row once this weekend | shows up as Decisions accepted above `0` in `metrics/metrics-YYYY-Www.md` | visible by 2026-11-13

## 2. Name one file that will carry a business figure and add it under Business metrics in the metric map
### The case for
- Business metrics read `not wired`, `metrics/metrics-2026-W45.md`.
- The metric map says none are mapped and no business number is published in any file on this computer, `charter/metric-map.md`.
- Needs you on this week's metrics page asks for exactly that file, `metrics/metrics-2026-W45.md`.
### The case against
- This is the first scored week and every comparison still reads baseline week, `metrics/metrics-2026-W45.md`, so the fleet side is only just measurable.
- Market week recorded `0` changes worth a line, `market/market-2026-W45.md`, so there is still no external demand signal to hang a business figure on.
### What would have to be true
- A traffic, signup, or similar export for the three sites already exists, or can be written to one path this week.
### What it costs if it is wrong
- One wrong path in the metric map, and next Thursday's Business metrics cell stays empty or points at a file that does not update.
### The cheapest test
- Add one Business metrics line naming a real file, then wait for next Thursday | shows up as Business metrics no longer `not wired` in `metrics/metrics-YYYY-Www.md` | visible by 2026-11-13

## 3. Confirm the Friday weekly jobs for all six sibling Employees are registered so their weekly files start appearing
### The case for
- Sibling weekly files published sit at `0` of `6`, `metrics/metrics-2026-W45.md`.
- One open fault remains: silent stop on web-weekly-report, first seen 2026-11-02, `metrics/metrics-2026-W45.md`, `fleet/fleet.json`.
- Needs you asks to check that the Friday weekly jobs are registered and fire, `metrics/metrics-2026-W45.md`.
### The case against
- Web Dev already shows `13` runs this window with site sweep, standup and test runner ok, `metrics/metrics-2026-W45.md`, so daily jobs are no longer the gap.
- The weekly report fault lists periods open `1` and the metrics window ended before Friday afternoon, `fleet/fleet.json`, `metrics/metrics-2026-W45.md`, so today's fire may still clear it without a new move.
### What would have to be true
- The six Friday weekly routines are either unregistered or registered outside their windows.
### What it costs if it is wrong
- A short check of six job registrations, against weekly files that would have appeared on the next Friday anyway.
### The cheapest test
- Confirm each Friday weekly job once, then wait one week | shows up as Sibling weekly files published above `0` of `6` in `metrics/metrics-YYYY-Www.md` | visible by 2026-11-13

## Why I might be wrong about the top move
- Last week's repair move is still `proposed` with no accept tick, `decisions/decisions.jsonl`, yet `metrics/metrics-2026-W45.md` and `market/market-2026-W45.md` both exist, so formal ticks may not be what gets the useful work done.
