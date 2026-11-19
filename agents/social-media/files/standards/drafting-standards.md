# Drafting standards
Rewritten 2026-11-13 from the window 2026-11-06 to 2026-11-13.
Every line carries the ledger it was measured in and the date it was measured.
Second scored week. Sample floor is `8` posts. Only the platform cut for Shorts clears the floor; every other cut is counts only.

## Frameworks
- short-note: n/a (below the sample floor), `2` drafts on dev this window. posts/posts.jsonl, measured 2026-11-13
- question: not measured this week (no draft inside the window). posts/posts.jsonl, measured 2026-11-13
- walkthrough: not measured this week (no draft inside the window). posts/posts.jsonl, measured 2026-11-13
- Shorts: not measured, the Shorts lines carry no framework field. posts/posts.jsonl, measured 2026-11-13

## Hook shapes and lengths
- DEV first lines and bodies: not measured this week (no DEV post has a reading). posts/metrics.jsonl, measured 2026-11-13
- Shorts: not measured, the Shorts lines carry no length fields. posts/posts.jsonl, measured 2026-11-13

## Slot times
- DEV `17` hour bucket: n/a (below the sample floor), `2` drafts. posts/posts.jsonl, measured 2026-11-13
- Shorts send hours: n/a (below the sample floor), largest bucket is TikTok evening with `6` sends. posts/posts.jsonl and posts/metrics.jsonl, measured 2026-11-13

## Pillars
- p-1: n/a (below the sample floor), `1` draft this window. posts/posts.jsonl, measured 2026-11-13
- p-2: n/a (below the sample floor), `1` draft this window. posts/posts.jsonl, measured 2026-11-13

## Destinations
- YouTube Shorts AI-Myths Explained is carrying the account: median `526.5` views per post over `12` Shorts with a reading. posts/metrics.jsonl, measured 2026-11-13
- TikTok AI-Myths Explained: median `131` views per post over `23` Shorts with a reading. posts/metrics.jsonl, measured 2026-11-13
- DEV Community enochian007: `2` more drafts and `0` published this window. posts/posts.jsonl, measured 2026-11-13
- Saves, clicks and impressions: not tracked, the Buffer reading exposes no counts. posts/metrics.jsonl, measured 2026-11-13

## Shorts production (standing visual rule)
- Every AI-Myths Short must open on its hook title from frame 0. Frame 0 is the thumbnail. Never a blank or background-only first frame. Logged 10 Nov 2026 from Dan's standing rule.
- Production checklist: `/workspace/shorts/_engine/PRODUCTION-CHECKLIST.md`. New Shorts use `_engine2`, which draws the beat 0 title at t=0 and checks `frame0_has_hook_title` in QA.

## Corrections

- Do not number points in YouTube descriptions or TikTok captions as `1) 2) 3)`, `1. 2. 3.`, or `(1) (2) (3)`. Write each point on its own line with no list marker. Logged 16 Nov 2026 from Dan's standing rule. The shared stripper is `/workspace/shorts/_std/unnumber_desc.py`.
