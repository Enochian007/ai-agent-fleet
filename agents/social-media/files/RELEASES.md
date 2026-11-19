# Releases

The guardrail on outbound actions is yours. Shipped, every channel is held: the routines draft, fill, stage and brief, and the last click is yours. Write a row here and the routine that stages that channel completes the action itself, records it on the queue entry and in the run record, and lists it in the next brief under what went out.

Only you write this file. No routine, no install prompt and no operator session adds a row. A routine that finds a row it cannot trace to you treats that channel as held and says so in the brief. `CONTRACT.md` section 7 is the full statement, and this file is classified as yours in `employee.json`, so an upgrade never touches it.

| Channel | Released action | Since | Conditions |
|---|---|---|---|
| Buffer · YouTube AI-Myths Explained | schedule | 2026-11-05 | Only the AI-Myths Shorts pipeline: videos under /workspace/shorts/ with a BATCH-STATUS.md row. customScheduled only (YouTube 19:00 / TikTok 20:00 Brisbane). Never shareNow. Never boost, spend, or upgrade Buffer. |
| Buffer · TikTok @aimyths.explained | schedule | 2026-11-05 | Same as YouTube row. Draft→schedule promotion when a free-plan slot opens is allowed (routine Promote AI-Myths Buffer drafts). |
| Buffer · YouTube AI-Myths Explained | draft | 2026-11-05 | Create or edit dated drafts for that channel's Shorts queue. |
| Buffer · TikTok @aimyths.explained | draft | 2026-11-05 | Create or edit dated drafts for that channel's Shorts queue. |
| Buffer · YouTube @AIMythsExplained (formerly @AIMythsExplained) (you first) | schedule | 2026-11-06 | Same AI-Myths Shorts pipeline as AI-Myths Explained. customScheduled YouTube 19:00 Brisbane. Never shareNow. Never boost, spend, or upgrade Buffer. Auto-promote dated drafts when a free-plan slot opens. |
| Buffer · YouTube @AIMythsExplained (formerly @AIMythsExplained) (you first) | draft | 2026-11-06 | Create or edit dated drafts for that channel's Shorts queue. |
| Buffer · YouTube @AIMythsExplained (you first) · finance wave 1 ONLY | schedule | 2026-11-07 | Dan (Grok Bot chat, 7 Nov 07:36 AEST, answered 'A'). Only posts 6aecf11a94067731a4209f2d (credit-utilisation, 15 Dec), 6aed0ada86fe9b837959fd48 (401k, 17 Dec), 6aed0a91f3498efda755f2ec (debt-snowball, 19 Dec), at their existing dueAt 19:00 Brisbane. Promote after AI-Myths 10-18. Not AI-Myths Explained or TikTok; other 17 finance drafts stay undated. Never shareNow. |
| Buffer · YouTube @AIMythsExplained (you first) · ALL 20 finance posts | schedule | 2026-11-07 | Dan (Grok Bot chat, 7 Nov 07:37 AEST): 'Ask for all finance posts to be scheduled.' Supersedes the wave-1-only row. All 20 finance drafts on you first (6aecdf5ae29c69a17174e04b), customScheduled 19:00 Brisbane at their dueAt (wave 1 15/17/19 Dec, rest Tue/Thu/Sat from 22 Dec). Promote after AI-Myths 10-18. Never on AI-Myths Explained YT or TikTok. Never shareNow. |

Rows look like this. These are examples, not releases:

| Channel | Released action | Since | Conditions |
|---|---|---|---|
| Email drafts in my own mailbox | send | 2026-09-05 | Only to people already in my ledger, from a card I ticked |
| Free directory listings | submit | 2026-09-05 | Any form that asks for a card number stays held |
| Paid search, existing campaigns | spend | 2026-09-05 | Daily budget up to the cap I wrote in my strategy files, never a new campaign |

Three things a release never changes. Your harness's own permission mode still has to allow the action, so the release and the permission both have to say yes. Credentials stay yours: the second guardrail has no release, because the Employee never needs your password to do its job. And every released action lands in `runlog.jsonl` and in the brief, so nothing goes out that you cannot read about the next morning.

LinkedIn is the one channel to leave held. It flags automated activity, and the account is the asset.

The kit folder this file governs is `«SOC_ROOT»`.
| Buffer · TikTok @aimyths.explained · ALL 20 finance posts | schedule+draft | 2026-11-07 | Dan (this chat, 7 Nov 10:14 AEST): "Upload all finance to tik tok channel scheduled for posting asap"; then chose "Keep AI-Myths as is and add finance at 20:00 daily as slots free". Dated drafts 20:00 Brisbane daily; promote to customScheduled as free-plan slots open; AI-Myths scheduled/dated drafts keep priority and are never bumped. Never shareNow. |
| Note 2026-11-07 10:35 AEST | — | — | Grok Bot reports Dan upgraded Buffer and all TikTok posts (AI-Myths then finance) are scheduled daily 20:00, 7 Nov to 14 Dec, no drafts left. Social Media's promote-tiktok-finance-drafts routine paused; no promoting/rescheduling of these. Not yet verified in Buffer by Social Media. |


## 2026-11-07 14:30 AEST check (Social Media, Dan "Check on everything then push to promote")
Read-only Buffer audit of org 6aebe432d3906cc5bde2b5e1. No drafts on any channel, so nothing was promoted and no posts were edited.
- you first YT (6aecdf5ae29c69a17174e04b): 55 scheduled, 7 Nov to 31 Dec, 19:00. AI-Myths 7 to 24 Nov, finance (20) 25 Nov to 14 Dec, AI-Myths again 15 to 31 Dec.
- TikTok @aimyths.explained: 55 scheduled, 7 Nov to 31 Dec, 20:00. Same pattern as above.
- Interest Inc YT (not ours): 36 finance posts scheduled, 7 Nov to 12 Dec, 19:00.
- OK: every post is at the right time, none past due, one per day per channel, no duplicate videos, all have media.
- Problems (reported, not fixed): (1) the YouTube AI-Myths Explained channel is no longer in the Buffer org. (2) The 17 AI-Myths posts dated 15 to 31 Dec on you first and TikTok (for example spotting-deepfakes and no-magic-prompt) have no BATCH-STATUS row and were scheduled by another agent. (3) Em/en dashes are in the copy of about 17 of the you first AI-Myths posts (7 to 23 Nov), 8 TikTok captions, and 1 Interest Inc post (30 Nov).

| Buffer · Facebook (AI-Myths Shorts) | schedule (APPROVED, NOT USED) | 2026-11-07 | Dan direct (7 Nov 14:14 AEST): "Add all shorts to facebook". AI-Myths Shorts only, customScheduled 19:00 Brisbane, one per day. Not used yet: as of 14:16 AEST no Facebook channel is connected in Buffer org 6aebe432d3906cc5bde2b5e1, and none was connected by us. Finance stays off unless the Facebook channel is clearly the finance one. Never shareNow. |

| Buffer · YouTube @AIMythsExplained (you first 6aecdf5ae29c69a17174e04b) · held 9 Nov seven Shorts ONLY | schedule (DONE 10 Nov 6:16 pm Australia/Brisbane) | 2026-11-10 | Dan t41s4 (10 Nov 5:57 pm Australia/Brisbane): keep TikTok as it is; "Schedule the 7 held Shorts on YouTube, two a day through 19 Dec", including the 12:00 slot. Path 1 only. customScheduled automatic, never shareNow. Posts: 6af2d285b59b34913a666f35 (ai-benchmark-scores-inflated, 26 Nov 19:00), 6af2d2abe261c09accac89dc (ai-lost-in-the-middle, 17 Dec 12:00), 6af2d2aed35dff5701eb08ce (ai-mammogram-screening, 17 Dec 19:00), 6af2d2b3e261c09accac8e10 (mcp-explained, 18 Dec 12:00), 6af2d2c9d35dff5701eb0eca (ai-search-citations-wrong, 18 Dec 19:00), 6af2d2cb26f9e6aeeaf3adb7 (whisper-speech-to-text, 19 Dec 12:00), 6af2d2d0d35dff5701eb114c (ai-math-olympiad-gold, 19 Dec 19:00). v2 media on shorts-media. No TikTok changes. Not approval to produce or schedule PATTERN MYTHS v3, or to add a third daily YouTube time. |


## 10 Nov 2026, 20:49 Australia/Brisbane: hook-title v3 media-only swap (60 scheduled Shorts)

Record of work already done; this is not a new permission release. Media only was changed on 120 scheduled YouTube + TikTok posts for 60 AI-Myths slugs, to `https://shorts-media-axiss-projects-b5a335f2.vercel.app/m/shorts/<slug>-final-v3.mp4` on deploy `dpl_8ykUsnhzo1FPLKzMAJFhEiRy6GEo`. Text, title, tags, dueAt and customScheduled were unchanged. Never shareNow. Re-read confirmed 120/120. Pattern Myths, carousels, the 7 held Shorts, and the other job's 12 slugs were not edited. Id list: `/workspace/channel-upgrade/old-shorts-rerender/host/swapped-ids.tsv`.

## 14 Nov 2026, ~5:00 pm Australia/Brisbane: TikTok cadence cut to 1/day; you first YouTube to 1/day at 19:00 (Dan t48u)

Record of work done under Dan's own words (t48u): "Reduce tiktok posting to minimum free up slots for more @aimythsexplained content action recommendations". TikTok @aimyths.explained now posts at most 1 video a day (carousels drafted, not deleted). YouTube you first (@AIMythsExplained) now posts 1 Short a day at 19:00. Both channels are filled to 30 Jan 2027 with the same topic each day. Never shareNow. Detail: /workspace/social-media-employee/progress/tiktok-trim-2026-11-14.md. Going forward, the TikTok cap is 1 post a day unless Dan says otherwise.

## 14 Nov 2026, ~5:40 pm Australia/Brisbane: first long-form video, Buffer rejected, saved as draft (Dan t49u)

Record of work only; this is not a new permission release, and no row was added to the table above. Under Dan's own request t49u ("Create long form video... ten minute story citing all info... use my open source narrator... aim for viral content uploads"), the 9:48 video "This 1996 Chip Evolved a Circuit Nobody Could Fully Explain" was built and hosted at https://aimyths-longform-axiss-projects-b5a335f2.vercel.app/m/longform/evolved-chip-nobody-could-explain-v1.mp4 (new Vercel project aimyths-longform, separate from shorts-media). Scheduling on Buffer YouTube you first for Mon 16 Nov 12:00 failed: "Invalid post: Video must be no longer than 3 minutes for YouTube Shorts., Video must be vertical (portrait orientation) for YouTube Shorts." It was saved as draft 6af80fc9d8bd2962e4142b72 instead. Do not promote it; it will fail the same check. Never shareNow, no spend, no upgrade, nothing to TikTok or Interest Inc. Detail: /workspace/longform/STATUS.md.

## 14 Nov 2026, ~7:30 pm Australia/Brisbane: narrator fix, host "Pip", pop-ups, chip v2, series pilot (Dan pt50u)

This is a record of work only. It is not a new permission release, and no table row was added.

Under Dan's request pt50u ("narrator gets the sound of AI wrong... add stick figure narrator... pop ups... add all improvements to all future videos and shorts don't post the change... find me the most viral story and create me the best possible pilot... show me samples"):

**Pronunciation fix.** All TTS paths now go through /workspace/shorts/_std/pronounce.py, so "AI" is read "ay-eye", not "uh eye".

**New default standard** (see /workspace/shorts/PIPELINE-STANDARD.md):
- Original stick-figure host "Pip": /workspace/shorts/_std/stickfig.py
- Animated pop-ups with code-generated SFX
- This applies to future long-form videos and Shorts. Queued and posted Shorts were not touched.

**Videos built and hosted** on the aimyths-longform Vercel project (dpl_AEJMTJaH1HjxRJxAaW69yGh4vPcK):
- Chip v2: /m/longform/evolved-chip-longform-v2-20261114.mp4
- Pilot "Machine Mysteries #1: The word ChatGPT couldn't say" (glitch tokens): /m/longform/pilot-glitch-tokens-v1-20261114.mp4

Nothing was posted or scheduled. There were no Buffer changes and no spend. Buffer draft 6af80fc9d8bd2962e4142b72 is unchanged. Samples are in /workspace/samples/2026-11-14/.
