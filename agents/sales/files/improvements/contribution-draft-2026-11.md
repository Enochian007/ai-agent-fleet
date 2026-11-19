# Fixes from real runs, ready to send back

Nothing in this file has been sent anywhere. Your Sales Employee wrote it because 1 of the repairs it made to its own instructions looks like a defect in the kit itself, which means everybody else running it still has it.

To get it fixed for everyone: read this file, change anything you like, and paste it into a new issue at https://github.com/markfulton/ai-employees/issues/new. A pull request is welcome too, and CONTRIBUTING.md in that repository says what one needs, including a sign off only a person can give. If you would rather not, delete this file. Nothing reads it.

Kit: sales-employee 1.9.0. Harness: Grok Bot.

## 1. sales-desk-setup, 2026-10-23
What happened: the guidance lines the kit ships under the Agent sourced heading of strategy/proof-inventory.md were rejected by copy-check as a malformed entry, so a freshly built strategy folder failed its own judge.
What the kit said: Append only. Written by sales-pipeline-review and sales-qualification-refresh. / Format: <the exact string that may appear in copy> | <ledger path it was read from> | <YYYY-MM-DD> / A line with no ledger path is invalid and copy-check rejects the file.
What changed: the three guidance lines were wrapped in HTML comments so copy-check skips them.
