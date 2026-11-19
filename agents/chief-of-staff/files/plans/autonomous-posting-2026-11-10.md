# Autonomous posting gap analysis — AI-Myths Explained Shorts

- Written: 10 Nov 2026, about 7:00 pm Australia/Brisbane
- Author: Chief of Staff (read-only audit). No other Employee's files, Buffer posts, or routines were changed.
- Scope: topic → script → SEO copy → voiceover → render → QA → Buffer schedule/promote → post-publish loop
- Publishing remains Social Media only, under `/workspace/social-media-employee/RELEASES.md`.
- `vo2.py` was not touched (Fenrir/ElevenLabs fallback is being wired by another worker).
- Buffer read at 6:54 pm Australia/Brisbane via the user-Buffer MCP, org `6aebe432d3906cc5bde2b5e1` ("My organization"). Account timezone Australia/Brisbane. Plan limits now: 4 channels, 5,000 scheduled posts (the old free-plan cap of 10 scheduled posts per channel no longer applies).

## 1. Stage table

| Stage | Owner today | Scheduled routine? | Automated now? | Human step still required? | Gap |
|---|---|---|---|---|---|
| Topic ideation / backlog | SEO Employee writes briefs when asked. No one owns a standing Shorts backlog. Production has been ad-hoc operator / Grok Bot sessions, not a kit Employee. | SEO has `seo-calendar-refill` (Wed) and `seo-intake-and-map` (first weekday), but those refill **article** calendars, not Shorts. No Shorts ideation routine exists. | No. Latest Shorts briefs (`/workspace/seo-employee/content/shorts-topic-briefs-2026-11-10.md`, 8 topics) were a one-off after Dan said "Brief all topics". | Yes. New topic batches need Dan's approval before production or scheduling. Pattern Myths and the 8 SEO briefs are not yet approved to schedule. | No recurring Shorts backlog refill. Runway ends 19 Dec 2026 unless a new batch is approved and built in time. |
| Script | Ad-hoc production (engine2 `beats.json` + `meta.json` under `/workspace/shorts/<slug>/`). No Employee kit owns this stage. | None. | Partial once a slug folder exists: the engine consumes beats, it does not write them. | Yes. Someone has to write and lock the 6-sentence house-format script. Human fact-check (`FACT-CHECK.md`) is still required by engine2's own README. | Unowned stage. Autonomous posting will stall here unless production is assigned (see plan). |
| SEO title / description / tags | SEO Employee, via handoff files under `/workspace/seo-employee/content/` (`shorts-seo-handoff-YYYY-MM-DD.md`). Social Media applies the copy in Buffer after Dan approves. | No Shorts-specific row. `seo-draft-run` / `seo-publish-run` are for site articles. | Handoff writing can be routine; applying it in Buffer is a Social Media action and has been done only after a Dan "Change all" / fix approval. | Yes, at least until Dan releases "apply SEO handoff to Buffer without per-batch review". Title rules still need a human check (`<` / `>` rejected by YouTube; over-strong claims have been caught in fact-check). | Wire a standing handoff: SEO writes the file, Social Media applies it only for slugs already in BATCH-STATUS and already released. |
| Voiceover | engine2 `vo2.py` (pipeline), default ElevenLabs Paul. Dan's standing rule (10 Nov): keep ElevenLabs until credits run out, then switch to Kokoro Fenrir. Piper Banjo/Bindi remain opt-in only. | None. Triggered when a Short is built, not on a clock. | Intended to be automatic once the Fenrir fallback lands. engine2 README already describes `"tts": "elevenlabs"` trying Paul first, then Fenrir if credits are exhausted; another worker is still wiring this. There is no `/workspace/shorts/_engine2/el_credits.json`, so remaining ElevenLabs credit is **unknown** in this audit (this file was not used to call the ElevenLabs API). | Maybe. A first Fenrir test render still needs a watch-once before the fallback is trusted unattended. Explicit `"tts": "piper"` can fail the QA transcript gate (Banjo scored 0.857 vs 0.90). Lowering that gate to ~0.85 for Piper is still waiting on Dan. | Finish and test the fallback on a copy (not this CoS pass). Cache remaining credits in `el_credits.json`. Do not make Piper the unattended path until the gate question is answered. |
| Render | engine2 `build.sh` in `/workspace/shorts/_engine2/`. Same unowned production path as script. | None. | Yes, once a slug is queued to `build.sh`. A Pattern Myths build queue was mid-run at audit time (`deepdream-not-hidden-code`). | Watch-once of the 720p review copy and contact sheet is still listed as a human check in the engine2 README. | No Employee is scheduled to drain a render queue. Builds happen only when an operator starts them. |
| QA gate | engine2 `qa2.py` (automated gates). Human fact-check stays separate. | None (runs at the end of `build.sh`). | Automated gates: duration 25–40 s, frame 0 not blank, visual-event gaps, tail, −14±1 LUFS, faster-whisper transcript_match ≥ 0.90, hook ≤ 14 words. Build exits 1 on fail. | Yes: FACT-CHECK.md per claim; watch the 720p copy; contact sheet. Dan review is the current Pattern Myths status even when fact-checked. | Piper can fail transcript_match even when the take is usable. Unattended production needs a written rule for QA fails (retry / Fenrir / hold for Dan). |
| Upload / schedule to Buffer (each channel) | **Social Media Employee only.** | Shipped kit routines do **not** drive Buffer Shorts. `soc-publish-run` (weekdays 07:45) publishes kit calendar slots (DEV Community, etc.), not Buffer customScheduled Shorts. Buffer itself publishes at dueAt. A "Promote AI-Myths Buffer drafts" practice is named in RELEASES.md but is **not** one of the seven `soc-*` rows in SCHEDULE.md. | Partially. Once a post is `customScheduled` + automatic, Buffer sends it with no further click. Creating the Buffer post, attaching the public video URL, and writing the BATCH-STATUS row have been operator sessions, not a weekday routine. | Yes, for every new Short until Dan says otherwise. RELEASES allow schedule/draft only for the AI-Myths pipeline: videos under `/workspace/shorts/` **with a BATCH-STATUS.md row**. customScheduled only. Never shareNow. Never boost, spend, or upgrade Buffer. Finance on you first / TikTok has its own rows; Interest Inc has none. | Need a Social Media weekday Buffer-queue routine (or a clearly scoped extension of standup) that only schedules slugs in a `ready-to-schedule` state. `plan/channels.md` still lists the old YouTube AI-Myths Explained Buffer id `6aebeb63e29c69a171683188`, which is no longer in the org. |
| Draft → schedule promote when slots free | Social Media, under RELEASES. | Named in RELEASES ("auto-promote dated drafts when a free-plan slot opens") but not registered in SCHEDULE.md. `soc-calendar-standup` (weekdays 07:00) currently **reads** Buffer and explicitly does not create, edit, or hold Buffer posts. | Not needed right now for AI-Myths: there are **no AI-Myths drafts**. The 10-post free-plan cap is gone (limit 5,000). It **is** needed for Interest Inc, which has 39 dated drafts and 0 scheduled posts, but Social Media has no RELEASES row for that channel (historically noted "not ours"). | Yes, until Dan either authorises Interest Inc or decides that channel is out of scope. Facebook was approved 7 Nov but no Facebook channel is connected (plan has 4 channel slots, 3 in use). | Promote is a solved pattern for AI-Myths and is idle. Interest Inc finance is stuck in drafts. Facebook cannot start until a channel is connected. |
| Post-publish analytics / feedback loop | Social Media: `soc-engagement-sweep` (weekdays 05:45) and `soc-performance-review` (Fridays 16:20). CoS `cos-metrics-review` (Thu) should cite those numbers, not recompute them. | Yes, both SM routines are scheduled and marked running. Last performance review: 6 Nov, status `partial`. Engagement sweep on 10 Nov was `partial`. | Counts can be read from Buffer (`get_aggregated_post_metrics` / `get_post` with includeMetrics) and from live pages, but the loop does not currently feed a Shorts topic backlog. | Yes, in practice. TikTok comment reads are blocked by a slider captcha (open assumption in the CoS brief). Replies stay in a queue for Dan to send. There is no formal "what worked → next 8 topics" handoff to SEO. | Close the loop: Friday performance review writes a short evidence note SEO can use on the next backlog refill. Fix or skip captcha-blocked TikTok comment reads so the review is not chronically partial. |

### Employees not on the critical path

| Employee | Relevance |
|---|---|
| Web Dev | Hosts public MP4s on shorts-media when a new batch needs Buffer-reachable URLs. Vercel Blob has 403'd before; current media is on the shorts-media production deploy. Open fleet fault: `web-platform-guard` silent-stop (first seen 10 Nov; dossier open). The older `web-weekly-report` silent-stop was **closed** on 9 Nov. Hosting is a dependency, not a daily poster. |
| Ad Manager | Not in the organic Shorts posting path. |
| Customer Service, Sales | Not in the path. Both have multiple weekday routines in `stopped-silently` (last records 6 Nov). Fleet health issue, not a Shorts blocker. |
| Chief of Staff | Read-only toward siblings. Owns no publish action (CoS RELEASES.md has **no** released rows). Should monitor runway and faults, not schedule posts. |

## 2. Current state (live Buffer + disk)

### Buffer channels (3 connected)

| Channel | Buffer id | Service | Scheduled | Drafts | Errors | First remaining due (Brisbane) | Last due (Brisbane) | Cadence now |
|---|---|---|---|---|---|---|---|---|
| YouTube "you first" (@AIMythsExplained) | `6aecdf5ae29c69a17174e04b` | youtube | **79** (hasNextPage false) | 0 | 0 in this list | 10 Nov 2026 19:00 (tonight's 12:00 already sent) | **19 Dec 2026 19:00** | 12:00 and 19:00 daily (39 of 40 remaining dates have 2 posts) |
| TikTok @aimyths.explained | `6aebf309e29c69a171689652` | tiktok | **150** (100+50, hasNextPage false) | 0 | 0 in this list | 10 Nov 2026 20:00 still pending at 6:54 pm | **19 Dec 2026 20:00** | Usually 10:00, 13:00, 17:00, 20:00 (4/day). 17–19 Dec drop to 2/day. |
| YouTube "Interest Inc" | `6aee4b54e29c69a17188c3dc` | youtube | **0** | **39** dated drafts | n/a | Drafts dated 27 Nov 2026 19:00 through 4 Jan 2027 19:00 | — | Finance. Not authorised in Social Media RELEASES. Posting goal this week: AtRisk (0 sent, 0 scheduled). |

The original YouTube "AI-Myths Explained" channel is still absent from the org (known since 7 Nov). All AI-Myths YouTube posting is on "you first".

Social Media's 7:06 am Australia/Brisbane standup had you first at 73 scheduled through 16 Dec and TikTok at 146 through 16 Dec. The 6:16 pm schedule of the 7 held 9 Nov Shorts on YouTube accounts for you first moving to 79 / 19 Dec (73, minus the 12:00 send, plus 7). TikTok's live list now also runs to 19 Dec and includes titles that match those 7 Shorts (for example MCP, search-citations, Whisper, math Olympiad on 18–19 Dec). That is a discrepancy with the t41s4 / RELEASES condition "keep TikTok as it is / No TikTok changes." Social Media should reconcile those TikTok rows against the card; CoS did not edit them.

### On-disk Shorts (`/workspace/shorts/`)

- 46 topic slug folders (excluding `_engine`, `_engine2`, `_hs_mirror`, `tts`, and the `pattern-myths-2026-11-10` helper folder).
- **41 already have a final MP4.** Almost all of those already in the Buffer queue (original topics 0–18, later Nov batches including the 40-short 27 Nov batch, and the 7 held Shorts scheduled this afternoon).
- **5 unrendered** at audit time, all Pattern Myths, all with `beats.json`, `meta.json`, `voiceover.mp3`, and `FACT-CHECK.md`, status `produced, awaiting Dan review`, `scheduled: false`:
  - `adversarial-pattern-not-magic`
  - `ai-fibonacci-trading-myth`
  - `ai-sacred-geometry-not-a-message`
  - `feature-viz-not-the-ais-mind`
  - `hat-tile-computer-proof`
- Two more Pattern Myths are in the same series (`PATTERN MYTHS / 1–7 of 7`): `ai-beauty-score-not-phi` has `publish/final-short-v2.mp4` (build finished 6:34 pm, QA `pass_all True`); `deepdream-not-hidden-code` was mid-build at 6:54 pm. All seven are fact-checked 10 Nov and are **not** in BATCH-STATUS as schedulable rows. Social Media RELEASES (10 Nov, t41s4) explicitly is **not** approval to produce or schedule PATTERN MYTHS v3.
- Ready-but-unproduced briefs (no slug folders yet): 8 SEO topics dated 10 Nov. Seven marked ready; `is-ai-art-stealing` is `needs-check` (Getty v Stability appeal, hearing reportedly 11 Nov 2026).

`BATCH-STATUS.md` is stale as a runway document. It still describes the old every-other-day free-plan draft scheme for topics 10–18. Live Buffer is the source of truth until Social Media rewrites that file.

### Queue runway

- AI-Myths YouTube and TikTok both run through **19 Dec 2026** (YouTube 19:00 / TikTok 20:00 Australia/Brisbane).
- The calendar goes dry on **20 Dec 2026** unless a new batch is scheduled.
- That is **39 full days** after today, plus tonight's remaining sends: about **five and a half weeks**.
- Comfortable, not automatic. A new approved batch needs script + VO + render + host + Buffer lead time, so work should start in early December at the latest, and sooner if Dan wants Pattern Myths or the 8 briefs in the queue with a review buffer.
- Interest Inc has no scheduled runway at all.

## 3. Blockers that would stop unattended posting

1. **No Employee owns script/render.** The fleet can watch and can schedule, but it cannot keep producing Shorts on a clock. This is the main structural gap.
2. **New topics after the current queue are not approved to produce or schedule.** After 19 Dec there is no authorised next AI-Myths batch. The 8 SEO briefs and the 7 Pattern Myths are the natural candidates; both still need Dan.
3. **Social Media RELEASES do not allow auto-publish of arbitrary new slugs.** Schedule is allowed only for videos under `/workspace/shorts/` that already have a BATCH-STATUS row, at the standing times, never shareNow. A new batch needs a BATCH-STATUS row **and** sits outside the current "held 7" / finance authorisations until Dan says so.
4. **Fenrir fallback is not yet a proven unattended path.** Dan's rule is clear; wiring is in progress; no `el_credits.json`; remaining ElevenLabs balance unknown. Pattern Myths already recorded 3,913 ElevenLabs credits for 7 takes today. A typical Paul take is ~600 credits.
5. **QA gate vs Piper.** Banjo can fail `transcript_match_ge_0.9` (0.857 on the test Short) even when the render completes. Unanswered offer to lower the gate to ~0.85 for Piper only. Until then, unattended Piper builds can exit 1 and stall a queue.
6. **Human review is still the official last step for new videos.** engine2 README: fact-check, watch 720p, contact sheet. Pattern Myths meta: "awaiting Dan review."
7. **Interest Inc finance is not posting.** 39 dated drafts, 0 scheduled, no RELEASES row, standup treats the channel as not ours. Separate from AI-Myths, but it is a channel-posting project that will stay silent.
8. **Facebook is approved but unused.** No Facebook channel in the org. One of the four plan channel slots is free.
9. **Feedback loop is weak.** `soc-performance-review` last ran partial on 6 Nov. TikTok engagement reads blocked by captcha. Nothing automatically turns performance into the next topic batch.
10. **Fleet monitoring is degraded.** `cos-fault-dossier` is `stopped-silently` (missed its 10 Nov window; last ok 6 Nov). Open fault `web-platform-guard` silent-stop could hide a shorts-media / domain issue. Customer Service and Sales weekday routines are also silent-stopped (out of Shorts path). The older web-weekly-report silent-stop is closed.
11. **Stale operating documents.** BATCH-STATUS.md, and `plan/channels.md` still pointing at the removed YouTube AI-Myths Explained Buffer id, will mislead any unattended routine that trusts them.
12. **Possible TikTok schedule drift** on the 7 held Shorts (see section 2). Needs a Social Media reconcile, not a CoS edit.

## 4. Proposed plan

CoS will not add, retimes, or register another Employee's jobs, and will not write outside `«COS_ROOT»`. What follows is a proposal for Dan to approve and for the owning Employees to implement in their own kits.

### 4.1 Standing handoff conventions in `/workspace/shorts/`

Keep one source of truth, and make state machine-readable.

Per slug, `/workspace/shorts/<slug>/meta.json` already has `status`, `scheduled`, `fact_checked`, titles and captions. Formalise `status` as:

`briefed` → `scripted` → `vo-ready` → `rendered` → `qa-pass` → `fact-checked` → `ready-to-schedule` → `scheduled`

A Short is `ready-to-schedule` only when all of these are true:

- `QA.json` `pass_all` is true (or a documented Dan exception).
- `FACT-CHECK.md` exists and `meta.json` `fact_checked.result` starts with `yes`.
- A public HTTPS MP4 URL is recorded (shorts-media or equivalent; not a local path, not a 403 Blob URL).
- SEO handoff lines are in `meta.json` (`yt_title`, `yt_desc`, `tt_caption`).
- The slug has a row in `/workspace/shorts/BATCH-STATUS.md`.

File / flag conventions:

| File | Writer | Reader |
|---|---|---|
| `/workspace/seo-employee/content/shorts-topic-briefs-YYYY-MM-DD.md` | SEO | Production, CoS |
| `/workspace/seo-employee/content/shorts-seo-handoff-YYYY-MM-DD.md` | SEO | Social Media (apply only after Dan or a standing release) |
| `/workspace/shorts/<slug>/{beats.json,meta.json,FACT-CHECK.md,QA.json,publish/final-*.mp4}` | Production | Social Media, CoS |
| `/workspace/shorts/BATCH-STATUS.md` | Social Media (schedule rows); production may add unscheduled rows marked not-yet-released | Everyone. Rewrite so it matches live Buffer. |
| `/workspace/shorts/_engine2/el_credits.json` | Voiceover worker / production, no secrets | `vo2.py` fallback |
| `/workspace/social-media-employee/queue/YYYY-MM-DD-seo-handoff-status.md` | Social Media | CoS brief |

### 4.2 Per-agent assignments and cadence

**SEO Employee**

- Adjust `seo-calendar-refill` (Wed 13:05) **or** add a sibling routine `seo-shorts-backlog` (propose Wednesday, after refill, still inside SEO's own SCHEDULE.md if Dan agrees).
- Job: when AI-Myths runway is under 21 days, or the unproduced brief list is under 8, draft the next 8 topic briefs in the house format. Do not create slug folders and do not imply they are approved to shoot.
- Friday input: read Social Media's performance note (views, completion, comments themes) before choosing the next myths.
- Keep writing SEO handoffs for any slug that reaches `qa-pass`.

**Production (owner to be named by Dan — currently no Employee)**

- New weekday job, if Dan assigns one: drain `scripted` / `vo-ready` slugs, run engine2, write QA.json, stop on QA fail.
- Voiceover rule already given: ElevenLabs Paul first; Fenrir when credits run out (or `"tts": "kokoro"`). Piper only when a Short opts in, and not as the unattended default until the transcript gate is decided.
- Web Dev only as a dependency: deploy new MP4s to shorts-media when a batch is ready to schedule. Repair `web-platform-guard` so hosting expiry does not fail silently.

**Social Media Employee**

- Keep `soc-calendar-standup` (weekdays 07:00) as the Buffer read. Extend it, or add `soc-buffer-queue` at about 07:25 (after standup, before `soc-publish-run` at 07:45), with these jobs only:
  1. Count scheduled / draft / error posts per channel; compute days of runway.
  2. Promote dated drafts to `customScheduled` automatic when that channel's RELEASES row allows it (today: AI-Myths drafts, of which there are none; **not** Interest Inc until Dan writes a row).
  3. Create Buffer posts only for slugs in `ready-to-schedule` with a BATCH-STATUS row, at the standing times (YouTube 12:00 and/or 19:00, TikTok 10:00 / 13:00 / 17:00 / 20:00 as already in use, or a simpler 19:00 / 20:00 if Dan wants to revert). Never shareNow. Never spend.
  4. Update BATCH-STATUS.md to match live Buffer.
- `soc-publish-run` stays off Buffer Shorts; Buffer is the publisher.
- `soc-performance-review` (Fridays 16:20): add a one-page Shorts evidence note for SEO (what held, what dropped, caption/title patterns). Still no outbound replies without Dan.
- Reconcile the TikTok rows for the 7 held Shorts against t41s4.
- Refresh `plan/channels.md` (drop the removed YouTube channel id; document you first + TikTok as the live pair).
- Facebook and Interest Inc stay untouched until Dan decides.

**Chief of Staff**

- Do **not** add an eighth `cos-*` routine unless Dan explicitly wants a SCHEDULE.md change. Fold monitoring into existing rows:
  - `cos-fleet-reconcile` (weekdays 07:15): in the morning brief, report Buffer runway (days to dry-up), ready-to-schedule count, drafts waiting on a release, open QA / credit blockers, and Social Media / Web Dev silent-stops.
  - `cos-metrics-review` (Thu): cite Social Media's week scores; do not recompute them.
  - `cos-decision-brief` (Fri): only when a batch, a release, or a credit/plan decision is actually needed.
- Repair CoS's own `cos-fault-dossier` silent-stop so faults like `web-platform-guard` still get a dossier.
- Still never publish, never edit sibling files, never schedule Buffer posts.

**Ad Manager, Customer Service, Sales**

- No new Shorts routines. Their silent-stops are a separate fleet item for the morning brief, not part of this posting plan.

### 4.3 Suggested run order, once approved

1. Social Media rewrites BATCH-STATUS to match live Buffer (documentation only; no new posts).
2. Finish and test ElevenLabs → Fenrir fallback on a copy; write `el_credits.json`; send Dan one Fenrir test render.
3. Dan decides the items in section 5 (especially Pattern Myths, the 8 briefs, auto-schedule vs per-post review, Interest Inc, Facebook).
4. Owning Employees add any new SCHEDULE.md rows themselves.
5. Production starts only on batches Dan approved.
6. Social Media schedules only `ready-to-schedule` slugs, dated after 19 Dec 2026 unless Dan wants earlier extra slots.
7. CoS briefs report runway every weekday and escalate if it falls under 14 days.

## 5. Decisions that need Dan

These are not assumed. Nothing below should be executed until Dan answers.

1. **Per-post review vs auto-schedule.** May Social Media schedule any future Short that meets the `ready-to-schedule` bar, without Dan watching each video? Or keep "awaiting Dan review" as the last gate?
2. **Pattern Myths (7).** Approve render-through to completion (several are still rendering or VO-only), and approve scheduling after `ready-to-schedule`? Current RELEASES text is not approval to produce or schedule PATTERN MYTHS v3.
3. **Next topic batch (8 SEO briefs, 10 Nov).** Approve production? Hold `is-ai-art-stealing` until the Getty appeal is re-checked on or after 11 Nov 2026?
4. **Who owns production** (script, VO, render, QA retry) as a standing weekday job? There is no Employee for it today.
5. **Interest Inc.** Write a Social Media RELEASES row to schedule the 39 dated finance drafts, leave them as drafts, or declare the channel out of scope?
6. **Facebook.** Connect a fourth Buffer channel and use the existing 7 Nov "schedule, not used" release, or leave Facebook idle?
7. **Piper transcript gate.** Lower `transcript_match` to about 0.85 for Piper Shorts only, or keep 0.90 and keep Piper opt-in / supervised?
8. **Cadence after 19 Dec.** Keep two YouTube times (12:00, 19:00) and four TikTok times, or revert to one per channel (19:00 / 20:00)?
9. **Social Media routine change.** May Social Media add or extend a weekday Buffer-queue / promote routine in its own SCHEDULE.md, as proposed in 4.2?
10. **SEO routine change.** May SEO add a Shorts backlog refill (or formally extend `seo-calendar-refill`) so new briefs appear before the queue runs dry?

Already decided, and not re-opened here: stay on the current Buffer plan (no upgrade spend); ElevenLabs until credits run out, then Fenrir; Banjo is an option, not the default; AI-Myths posts stay customScheduled, never shareNow; CoS does not publish.

## Decision addendum — 10 Nov 2026, 9:19 pm Australia/Brisbane

Dan answered the CoS widget in chat (t8u): drop Pattern Myths, and continue AI-Myths Explained with the new graphics and AI-tech themed animated backgrounds.

Recorded in `decisions/decision-2026-11-10-drop-pattern-myths.md`.

What this changes in the plan:

- Pattern Myths are out. They are not an approved next batch. Do not schedule them.
- The 8 SEO briefs of 10 Nov are the approved next AI-Myths production batch. Produce 1–7 as review copies with the upgraded neon / AI-tech backgrounds. Hold `is-ai-art-stealing` until after 11 Nov 2026 (Getty appeal check).
- Auto-schedule, a named weekly production owner, and Interest Inc were not answered. Existing defaults stand: Dan reviews each new video before Buffer scheduling; no new Production agent; Interest Inc stays out; CoS does not write other kits' SCHEDULE.md or authorise Social Media to auto-publish.
