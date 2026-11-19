# Week 2026-W45

Window: 2026-11-02T00:00:00+10:00 to 2026-11-06T15:40:06+10:00
Every number below carries the file it was counted in. A cell reading n/a says
why. Nothing here has been changed in any project or any account.

first scored week in this series

## Numbers

| Metric | Project | This week | Last week | Source |
|---|---|---|---|---|
| Uptime | aegis-pegasus | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | aegis-pegasus | 1278 |  | health/checks.jsonl |
| Failed paths | aegis-pegasus | 0 |  | health/checks.jsonl |
| Uptime | aeonpegasus | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | aeonpegasus | 921 |  | health/checks.jsonl |
| Failed paths | aeonpegasus | 0 |  | health/checks.jsonl |
| Uptime | astrology-pro | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | astrology-pro | 1057 |  | health/checks.jsonl |
| Failed paths | astrology-pro | 0 |  | health/checks.jsonl |
| Uptime | atlas-game-studio | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | atlas-game-studio | 1151 |  | health/checks.jsonl |
| Failed paths | atlas-game-studio | 0 |  | health/checks.jsonl |
| Uptime | atlas-nexus | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | atlas-nexus | 1531 |  | health/checks.jsonl |
| Failed paths | atlas-nexus | 0 |  | health/checks.jsonl |
| Uptime | iching-oracle | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | iching-oracle | 2301 |  | health/checks.jsonl |
| Failed paths | iching-oracle | 0 |  | health/checks.jsonl |
| Incidents opened | all | 0 |  | health/incidents.jsonl |
| Incidents closed | all | 0 |  | health/incidents.jsonl |
| Incidents regressed | all | 0 |  | health/incidents.jsonl |
| Incidents still open | all | 0 |  | health/incidents.jsonl |
| Changes drafted | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Changes merged | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Changes still open | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Changes gate failed | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Median hours push to merge | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Deps bumped | all | n/a (ledger not present; owner web-dependency-run) |  | deps/dependency-ledger.jsonl |
| Deps held | all | n/a (ledger not present; owner web-dependency-run) |  | deps/dependency-ledger.jsonl |
| Advisories closed | all | n/a (ledger not present; owner web-dependency-run) |  | deps/dependency-ledger.jsonl |
| Site sweep ok or partial mornings | all | 4 |  | runlog.jsonl |
| Runs | web-dependency-run | 1 (partial 1) |  | runlog.jsonl |
| Runs | web-fix-runner | 4 (ok 4) |  | runlog.jsonl |
| Runs | web-inventory-refresh | 5 (ok 1, skipped-already-ran 4) |  | runlog.jsonl |
| Runs | web-operator-apply | 1 (ok 1) |  | runlog.jsonl |
| Runs | web-site-sweep | 4 (ok 2, partial 2) |  | runlog.jsonl |
| Runs | web-standup | 4 (ok 4) |  | runlog.jsonl |

## Performance against budget

| Path | Metric | Median | Budget | Inside | Source |
|---|---|---|---|---|---|
| https://aeonpegasus.vercel.app/ | response time | 921 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://atlas-game-studio-lake.vercel.app/ | response time | 1151 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://iching-oracle-kappa.vercel.app/ | response time | 2301 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://astrology-pro-ten.vercel.app/ | response time | 1057 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://aegis-pegasus.vercel.app/ | response time | 1278 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://atlas-nexus-blush.vercel.app/ | response time | 1531 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| quantumapp site root | load time | n/a (no checks recorded) | not yet measured | n/a | health/checks.jsonl, policy/budgets.md |

## What moved

No week over week comparison yet. This is the first scored week in this series.

## Do this next week

None. health/incidents.jsonl has 0 lines in the window, so no fingerprint qualifies for a fix card.

## Stop this

None. green_streak has no eight week entry, board/board.json has no parked card with three failed attempts, replay_results is empty, and no six week budget miss series exists yet.

## Project order for the dependency run

quantumapp, aeonpegasus, atlas-game-studio, iching-oracle, astrology-pro, aegis-pegasus, atlas-nexus
No rotation. priority_last_set was empty before this week.

## Flow replay

n/a (replay not run). No recipes/*.json flow files present (recipes/ has only BROWSER-RECIPES.md). Browser replay skipped on this harness.

## Not measured

Uptime per project is n/a (3 observations, floor 5) from health/checks.jsonl (checks only on 2026-11-04, 2026-11-05, 2026-11-06).
changes/ directory missing, so every changes metric is n/a (ledger not present; owner web-fix-runner).
deps/ directory missing, so every dependency metric is n/a (ledger not present; owner web-dependency-run).
platform/platform-2026-W45.md absent (owner web-platform-guard); open finding count not scored.
No recipes/*.json flow files; flow replay marked n/a (replay not run).
policy/budgets.md names no numeric budget for the six live tracked paths; performance Inside is n/a (no budget recorded).
quantumapp has no public_paths and no checks in health/checks.jsonl this window.
web-platform-guard produced no runlog.jsonl record inside the window (expected Monday).
web-site-sweep has no runlog.jsonl record for Monday 2026-11-02; four ok or partial mornings remain at the floor.
No malformed ledger lines in the files read this run.
