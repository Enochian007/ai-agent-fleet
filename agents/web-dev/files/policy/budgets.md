# Budgets and thresholds

## Performance budgets
quantumapp | site root | load time | not yet measured | set from the first four weeks of checks | 2026-10-22

## Incident threshold
count: 5

## Expiry warning window
domains: 30 days (default from INSTALL-PROMPT.md Phase 4)
certificates: 14 days (default from INSTALL-PROMPT.md Phase 4)

## Page load caps
quantumapp | 2 page loads per sweep run (declared paths in inventory/projects.json plus two)

## Replay cap
6 flows per weekly report run

## Branch push cap
1 branch per fix runner run (default from INSTALL-PROMPT.md Phase 4)
3 branches per dependency run (default from INSTALL-PROMPT.md Phase 4)

## Guardrail review
consecutive_clean_merges_to_widen: 3

## Working days and hours
mon-fri 09:00 to 18:00, Australia/Brisbane

## Member set
Anything you write under this heading is yours and is carried across every
rebuild of this file, word for word.
