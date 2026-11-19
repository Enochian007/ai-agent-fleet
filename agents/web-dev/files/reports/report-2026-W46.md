# Week 2026-W46

Window: 2026-11-09T00:00:00+10:00 to 2026-11-13T15:42:36+10:00
Every number below carries the file it was counted in. A cell reading n/a says
why. Nothing here has been changed in any project or any account.

## Numbers

| Metric | Project | This week | Last week | Source |
|---|---|---|---|---|
| Uptime | aegis-pegasus | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | aegis-pegasus | 887 | 1278 | health/checks.jsonl |
| Failed paths | aegis-pegasus | 0 | 0 | health/checks.jsonl |
| Uptime | aeonpegasus | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | aeonpegasus | 886 | 921 | health/checks.jsonl |
| Failed paths | aeonpegasus | 0 | 0 | health/checks.jsonl |
| Uptime | astrology-pro | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | astrology-pro | 590 | 1057 | health/checks.jsonl |
| Failed paths | astrology-pro | 0 | 0 | health/checks.jsonl |
| Uptime | atlas-game-studio | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | atlas-game-studio | 829 | 1151 | health/checks.jsonl |
| Failed paths | atlas-game-studio | 0 | 0 | health/checks.jsonl |
| Uptime | atlas-nexus | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | atlas-nexus | 1231 | 1531 | health/checks.jsonl |
| Failed paths | atlas-nexus | 0 | 0 | health/checks.jsonl |
| Uptime | iching-oracle | n/a (3 observations, floor 5) |  | health/checks.jsonl |
| Median response ms | iching-oracle | 2249 | 2301 | health/checks.jsonl |
| Failed paths | iching-oracle | 0 | 0 | health/checks.jsonl |
| Incidents opened | all | 0 | 0 | health/incidents.jsonl |
| Incidents closed | all | 0 | 0 | health/incidents.jsonl |
| Incidents regressed | all | 0 | 0 | health/incidents.jsonl |
| Incidents still open | all | 0 | 0 | health/incidents.jsonl |
| Changes drafted | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Changes merged | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Changes still open | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Changes gate failed | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Median hours push to merge | all | n/a (ledger not present; owner web-fix-runner) |  | changes/changes.jsonl |
| Deps bumped | all | n/a (ledger not present; owner web-dependency-run) |  | deps/dependency-ledger.jsonl |
| Deps held | all | n/a (ledger not present; owner web-dependency-run) |  | deps/dependency-ledger.jsonl |
| Deps advisories closed | all | n/a (ledger not present; owner web-dependency-run) |  | deps/dependency-ledger.jsonl |
| Site sweep ok or partial mornings | all | 3 | 4 | runlog.jsonl |
| Runs | web-fix-runner | 3 (ok 3) |  | runlog.jsonl |
| Runs | web-site-sweep | 3 (partial 3) |  | runlog.jsonl |
| Runs | web-standup | 3 (ok 3) |  | runlog.jsonl |

## Performance against budget

| Path | Metric | Median | Budget | Inside | Source |
|---|---|---|---|---|---|
| https://aegis-pegasus.vercel.app/ | response time | 887 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://aeonpegasus.vercel.app/ | response time | 886 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://astrology-pro-ten.vercel.app/ | response time | 590 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://atlas-game-studio-lake.vercel.app/ | response time | 829 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://atlas-nexus-blush.vercel.app/ | response time | 1231 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| https://iching-oracle-kappa.vercel.app/ | response time | 2249 | n/a (no budget recorded) | n/a | health/checks.jsonl, policy/budgets.md |
| quantumapp site root | load time | n/a (no checks recorded) | not yet measured | n/a | health/checks.jsonl, policy/budgets.md |

## What moved

median response aegis-pegasus 1278 to 887
median response astrology-pro 1057 to 590
median response atlas-game-studio 1151 to 829

## Do this next week

None. health/incidents.jsonl has 0 lines in the window, so no fingerprint qualifies for a fix card.

## Stop this

None. green_streak in state/web-weekly-report.json reached 2 weeks for each of six paths (floor for a stop card is 8), board/board.json has 15 parked cards each with 1 recorded attempt and none with 3, replay_results is empty, and no six week budget miss exists because policy/budgets.md names no budget.

## Project order for the dependency run

quantumapp, aeonpegasus, atlas-game-studio, iching-oracle, astrology-pro, aegis-pegasus, atlas-nexus
No rotation. priority_last_set in state/web-weekly-report.json shows the same head leading for 1 consecutive week, below the three week rule.

## Flow replay

n/a (replay not run). No recipes/*.json flow files exist and no browser tool is available on this harness. Nothing was opened, typed or clicked.

## Not measured

Uptime per project is n/a (3 observations, floor 5) from health/checks.jsonl (checks only on 2026-11-09, 2026-11-10, 2026-11-13).
Site sweep ok or partial mornings counted 3 in runlog.jsonl, below four: every health figure this week rests on 3 mornings. No web-site-sweep record exists for 2026-11-11 or 2026-11-12.
No web-standup or web-fix-runner record exists in runlog.jsonl for 2026-11-11 or 2026-11-12.
changes/ directory missing, so every changes metric is n/a (ledger not present; owner web-fix-runner).
deps/ directory missing, so every dependency metric is n/a (ledger not present; owner web-dependency-run).
platform/platform-2026-W46.md absent (owner web-platform-guard); open finding count not scored. web-platform-guard has no runlog.jsonl record inside the window.
web-dependency-run has no runlog.jsonl record inside the window.
No recipes/*.json flow files exist (recipes/ holds only BROWSER-RECIPES.md), and this harness has no browser tool, so the browser replay was not run.
policy/budgets.md names no numeric budget for the six live tracked paths; performance Inside is n/a (no budget recorded).
quantumapp has no public_paths and no checks in health/checks.jsonl this window.
Median response last week values come from state/web-weekly-report.json series for 2026-W45 (counted last run); uptime last week was n/a and is left empty.
No malformed ledger lines in health/checks.jsonl or runlog.jsonl this run.
