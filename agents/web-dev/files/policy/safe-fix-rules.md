# Safe fix rules

web-fix-runner may change, without filing a question first, exactly what this
file allows and nothing wider. web-guardrail-review rewrites this file at the
end of each month from what you actually merged.

## Rungs
off                   nothing unsupervised. Write it up with a proposed diff
one-file              one file, at most the line count below
one-project           any files inside one project, at most the total below
one-project-plus-test the same, plus the test that covers the change

## Classes
content   one-file    12 lines
config    off
dependency one-project 400 lines   (owned by web-dependency-run, patch class only)
guard     one-file    20 lines
logic     off
schema    off
infra     off

Every class not named here is off.

## Never tuneable, at any rung, on any evidence
Nothing is merged into a production branch. Nothing is deployed, promoted,
redeployed, restored, or published. No key and no token is ever rotated or
regenerated. No purchase is made in any state, including a cart or a draft.
No migration is applied to any environment.

## If you disagree
Write one line in the Corrections section of
routines/web-guardrail-review/SKILL.md. It outranks this file from the next
run, and this file is rewritten to match on the following month.
