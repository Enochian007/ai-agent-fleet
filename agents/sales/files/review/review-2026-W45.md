Sales week 2026-W45, counted from 2026-11-02 to 2026-11-06.
`12` prospects qualified, `11` drafted, `0` sent by you, `0` replies, reply rate `n/a (below the rate floor, 0 of 30 sent)`.
Kill: nothing yet, `1` windows of data. Scale: nothing yet, `1` windows of data.
`sent_on` is the date the kit observed your tick, not the date you pressed send.
## Numbers
| Metric | This window | Last window | Source |
|---|---|---|---|
| Prospects qualified | `12` | baseline week | `crm/prospects.jsonl` |
| Drafted (step 1) | `11` | baseline week | `crm/contacted.jsonl` |
| Sent by you | `0` | baseline week | `crm/contacted.jsonl` |
| Replies this window | `0` | baseline week | `crm/contacted.jsonl` |
Dropped `9` Number rows (disqualified, rates, opt outs, drops, contacts, cards); full set in `state/sales-pipeline-review.json`.
## By segment
| Segment | Qualified | Drafted | Sent | Replies | Source |
|---|---|---|---|---|---|
| segment-1 | `6` | `8` | `0` | `0` | `crm/prospects.jsonl` |
| segment-2 | `6` | `3` | `0` | `0` | `crm/prospects.jsonl` |
## By qualification test
| Test | Qualified rows it carried | Drafted | Sent | Replies | Source |
|---|---|---|---|---|---|
| role-fit | `12` | `8` | `0` | `0` | `crm/prospects.jsonl` |
| practice-fit | `12` | `8` | `0` | `0` | `crm/prospects.jsonl` |
| business-contact | `8` | `8` | `0` | `0` | `crm/prospects.jsonl` |
| no-casting-tool | `10` | `6` | `0` | `0` | `crm/prospects.jsonl` |
| no-ai-objection | `11` | `7` | `0` | `0` | `crm/prospects.jsonl` |
| active-recently | `4` | `4` | `0` | `0` | `crm/prospects.jsonl` |
## Moved
- nothing crossed the threshold this window (baseline week, no prior `last_values`)
## Kill
- nothing yet, `1` windows of data and `0` sends so no reply evidence yet
## Scale
- nothing yet, `1` windows of data and `0` sends so no reply evidence yet
## Needs you
- Name the mailbox under ## Mailbox in `strategy/accounts.md` so first touch drafts can land in Drafts.
- Tick or send from the queue files so `sent_on` appears and reply rates become measurable.
- From `review/manual.md`: 2026-03-04: two people said the price was the objection, both in segment-2
