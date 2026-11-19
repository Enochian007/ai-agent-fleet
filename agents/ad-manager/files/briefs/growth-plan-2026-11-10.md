# AI-Myths Explained: lean growth plan
Written 2026-11-10 at 16:40 AEST (Australia/Brisbane) by the Ad Manager. This is a proposal only. Paid stays HELD: `RELEASES.md` was re-read at 16:30 AEST and still has no rows. No ad screen was opened, and nothing in Buffer or YouTube was changed.

## Verdict
Do not spend yet. Get more organic leverage out of the posts that are already working, then run one small paid test on a proven winner once it has seven days of data and you have set a spend cap.

Two early standouts are already visible, but the oldest Short is only four days old, YouTube Studio retention is not available here, and the offer, landing page, daily cap and ad accounts are still unresolved (board cards C-001, C-002, C-004, C-006).

## Data snapshot
All times Australia/Brisbane. Numbers are not invented. Where a figure was missing, that is stated.

### Channels (public YouTube, TubeAlfred account-2, read 16:33–16:36 AEST 10 Nov 2026)
| Field | Value | Source |
|---|---|---|
| Handle | `@AIMythsExplained` (https://www.youtube.com/@AIMythsExplained) | TubeAlfred `youtube_channel_get` / `youtube_channel_about` |
| Channel ID | `UCGWb9R1QMzF6vYW_h6DDV3A` | same |
| Public channel title | AI & Technology (Buffer still labels this channel "you first") | same; Buffer `list_channels` |
| Subscribers | 45 | TubeAlfred channel, 16:33 AEST |
| Public video count | 7, all Shorts; 0 long-form videos | TubeAlfred channel videos (empty) and Shorts list |
| Channel-page total views | 8,532 | TubeAlfred channel, 16:33 AEST |
| Sum of the 7 Shorts' public view counts | 8,866 | TubeAlfred `youtube_videos_batch`, ~16:36 AEST. The channel total can lag the per-video counts. |
| Playlists | none public | TubeAlfred `youtube_channel_playlists` |
| Community tab | not public (`has_community_tab`: false) | TubeAlfred `youtube_channel_community` |
| Channel links in About | none | TubeAlfred about |
| Joined | 16 Nov 2023 (pre-existing channel, later rebranded) | TubeAlfred channel |

TikTok `@aimyths.explained` is connected in Buffer (channel id `6aebf309e29c69a171689652`). A public fetch of https://www.tiktok.com/@aimyths.explained timed out, so **follower count is unknown**. Buffer does not expose a follower or subscriber total.

The original YouTube channel named "AI-Myths Explained" is still not in the Buffer org (Social Media brief, 10 Nov). Interest Inc is a separate YouTube channel in the same Buffer org and is excluded from the totals below.

### Buffer aggregates since 6 Nov (window 5 Nov 14:00 to 10 Nov 16:30 AEST)
| Platform | Posts | Views | Reactions (likes) | Comments | Shares | Reach | Avg watch | Eng. rate | Metrics as-of (AEST) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---|
| YouTube `@AIMythsExplained` | 7 | 7,980 | 179 | 8 | n/a | n/a | n/a | 2.34% | 10 Nov 12:04 (Buffer `metricsUpdatedAt` 2026-11-10T02:04:53.108Z) |
| TikTok `@aimyths.explained` | 11 | 6,610 | 424 | 24 | 2 | 818 | 8.85 sec | 6.79% | 10 Nov 8:12 (2026-11-09T22:12:39.016Z) |

Source: Buffer `get_aggregated_post_metrics`, read ~16:35 AEST 10 Nov 2026. YouTube Buffer views are behind the public counts above because Buffer's YouTube metrics last refreshed at 12:04 AEST, and today's 12:00 Short is still sitting at 0 in Buffer. TikTok metrics last refreshed at 8:12 AEST, so today's 10:00 and 13:00 TikTok posts are also still 0 in Buffer.

### YouTube Shorts, public counts (TubeAlfred `youtube_videos_batch`, ~16:36 AEST 10 Nov)
Duration from the public page. Engagement rate here is (likes + comments) / views.
| Posted (AEST) | Short | Video | Views | Likes | Comments | ER | Notes |
|---|---|---|---:|---:|---:|---:|---|
| Fri 6 Nov 19:00 | Do AI Detectors Work? Constitution Flunked One | https://www.youtube.com/shorts/hOFvNdEPYPg | 1,530 | 97 | 6 | 6.73% | Highest YouTube engagement |
| Sat 7 Nov 19:00 | Why Does AI Struggle With Hands? Six Fingers | https://www.youtube.com/shorts/bHImAnRqJ8I | 1,222 | 17 | 0 | 1.39% | |
| Sun 8 Nov 12:00 | What Is a Token in AI? Why Strawberry = 3 | https://www.youtube.com/shorts/0uXLuJxqHaA | 704 | 11 | 0 | 1.56% | |
| Sun 8 Nov 19:00 | What Is Prompt Injection? Invisible Text Hijack | https://www.youtube.com/shorts/jJhBKJPm9ek | 516 | 8 | 0 | 1.55% | Lowest YouTube views so far among day-old posts |
| Mon 9 Nov 12:00 | Why Does ChatGPT Forget? Context Windows | https://www.youtube.com/shorts/uoG2X3e7Ad0 | 887 | 14 | 0 | 1.58% | |
| Mon 9 Nov 19:00 | Mandelbrot Set Code: AI Can Write This Zoom | https://www.youtube.com/shorts/rxZlmtcvztU | 3,742 | 34 | 4 | 1.02% | View leader; only ~21.5 hours old at read time |
| Tue 10 Nov 12:00 | Can an Old Laptop Run Local AI Offline? | https://www.youtube.com/shorts/FoXX46FAdvs | 265 | 8 | 0 | 3.02% | ~4.5 hours old; too early for medians |

Median views of the six Shorts at least a day old: **1,054.5** (sorted 516, 704, 887, 1,222, 1,530, 3,742). Two-times median = **2,109**. Only Mandelbrot (3,742, 3.5× median) clears that bar. Detectors is next at 1,530 (1.5×), with a much higher engagement rate. Today's laptop Short is excluded from the median.

### TikTok posts, Buffer per-post metrics (list_posts `includeMetrics`, read ~16:31 AEST; metrics as-of 10 Nov 8:12 AEST unless noted)
Watch time: `averageTimeWatched` is in seconds, `totalTimeWatched` in minutes (Buffer's own unit labels). Video lengths are from `/workspace/shorts/BATCH-STATUS.md`.
| Sent (AEST) | Type | Post | Views | Likes | Comments | Shares | Reach | AWT (sec) | ER | Buffer post id |
|---|---|---|---:|---:|---:|---:|---:|---:|---:|---|
| 6 Nov 20:02 | Video | AI detectors | 2 | 1 | 1 | 0 | 0 | 11.15 | 100% | 6aec0e343ddb81d22106de12 |
| 7 Nov 20:03 | Video | AI hands | 4,405 | 397 | 21 | 1 | 818 | 11.26 | 9.51% | 6aec1152660b2991f15308e8 |
| 8 Nov 10:02 | Carousel | Tokens | 402 | 7 | 0 | 0 | 0 | 2.46 | 1.74% | 6aef83e0004e4879a778cd62 |
| 8 Nov 10:16 | (empty caption in Buffer) | (untitled) | 154 | 2 | 1 | 0 | 0 | 5.06 | 1.95% | 6af02f6daa2d095c30d7a3ea |
| 8 Nov 13:02 | Video | What is a token | 1,000 | 11 | 0 | 1 | 0 | 12.88 | 1.20% | 6aec127675052a1eb820b30e |
| 8 Nov 17:01 | Carousel | Prompt injection | 1 | 0 | 0 | 0 | 0 | 22.43 | 0% | 6aef83f451492b796ef9c98d |
| 8 Nov 20:03 | Video | Prompt injection | 0 | 1 | 0 | 0 | 0 | 5.80 | 0% | 6aec1365660b2991f1536ccf |
| 9 Nov 10:03 | Carousel | Context windows | 200 | 0 | 0 | 0 | 0 | 5.74 | 0% | 6aef83f9562f2e6de97aa0fd |
| 9 Nov 13:03 | Video | Context windows | 237 | 3 | 0 | 0 | 0 | 10.01 | 1.27% | 6aec1464e22643a987919ea0 |
| 9 Nov 17:02 | Carousel | Mandelbrot | 94 | 0 | 0 | 0 | 0 | 4.58 | 0% | 6aef83fdd6bbae6fa1aa8c11 |
| 9 Nov 20:03 | Video | Mandelbrot | 115 | 2 | 1 | 0 | 0 | 5.94 | 2.61% | 6aec15a1660b2991f153e316 |
| 10 Nov 10:03 | Carousel | Old laptop | 0 | 0 | 0 | 0 | 0 | 0 | 0% | 6aef8407562f2e6de97aa9b3 |
| 10 Nov 13:03 | Video | Old laptop | 0 | 0 | 0 | 0 | 0 | 0 | 0% | 6aec16aae22643a9879215ea |

Today's TikTok rows are stale zeros (metrics timestamp is before they were sent). The 8 Nov 20:03 prompt-injection video showing **0 views and 1 like** looks broken or incomplete; it should be checked in the TikTok app, not boosted. The 6 Nov detectors video at **2 views after four days** is a real miss, not just a lag. Mandelbrot on TikTok had only ~12 hours of data at the last Buffer refresh, so that 115-view figure is not a fair comparison with YouTube's 3,742.

TikTok video-Short median, using the four videos with usable volume (hands 4,405; token 1,000; context 237; Mandelbrot 115): **618.5**. Two-times median = **1,237**. Only **AI hands (4,405, 7.1×, 9.51% ER)** clears it. Token is 1.6×, under the bar. Detectors (2 views) and prompt injection (0 views) were excluded so they would not drag the median down and create a false "winner."

Hands alone accounts for 4,405 of 6,610 TikTok views (67%) and 397 of 424 likes. The 6.79% TikTok account engagement rate is therefore mostly Hands, plus a meaningless 100% rate on a 2-view post, and should not be read as the typical post.

### What Buffer and TubeAlfred do and do not expose
Buffer per-post and aggregate fields actually returned this run: views, reactions (likes), comments, engagement rate; on TikTok only, also shares, reach, total watch time (minutes) and average watch time (seconds). Metrics refresh about daily and can lag up to ~24 hours. Free-plan 31-day aggregate limit is no longer the binding constraint: the Social Media 10 Nov brief says the Buffer plan limit is now 5,000 scheduled posts (you first 73 scheduled, TikTok 146, both through 16 Dec).

**Missing, and not invented:**
- YouTube average view duration, percentage viewed, 3-second retention, traffic sources, and subscribers gained per video. TubeAlfred is public page data only. YouTube Studio was not opened (read-only, and no Studio connection exists).
- TikTok follower count, and reach on every post except Hands (Buffer reported reach 0 on the rest).
- Any Social Media kit scorecard for these channels. `scorecard-2026-W45.md` covers 2–6 Nov and only DEV Community (0 published). `posts/metrics.jsonl` has earlier Buffer snapshots from 5:52 AEST 10 Nov, some of them already stale; the afternoon Buffer pull above is newer.
- Offer, landing URL, conversion event, monthly ceiling and daily cap (`plan/offer.md`, still unresolved; C-006 open).

## Trigger thresholds (met / unmet)
Same evidence rule as the kit: a number has a source and a read date, or it is not used. Thresholds are common-practice suggestions, not figures you have authorised.
| # | Trigger | Status on 10 Nov |
|---|---|---|
| T1 | At least 6 Shorts live per platform, each with 7 or more days of data | **Unmet.** 7 YouTube Shorts are live, but the oldest is 4 days old (6 Nov). TikTok has fewer usable video data points, and several are still in their first day or have broken zeros. |
| T2 | One Short at least 2× the channel median views | **Provisionally met, too early to pay on.** YouTube: Mandelbrot 3,742 vs median 1,054.5. TikTok: Hands 4,405 vs median 618.5. Mandelbrot has only ~21 hours of public data. Hands has almost 3 days, not 7. |
| T3 | Engagement rate at least 4% TikTok or 3% YouTube Shorts, on that Short | **Met on two posts, unmet on the YouTube view leader.** TikTok Hands 9.51%. YouTube Detectors 6.73%. YouTube Mandelbrot is 1.02%, below 3%. |
| T4 | Strong retention (YouTube Studio % viewed, or TikTok average watch clearly above the channel median) | **Unmet / incomplete.** No YouTube retention data. TikTok Hands average watch is 11.26 sec vs a 53.7 sec video (~21% of length) and vs the 8.85 sec TikTok account average. That is above average, not a high completion rate. A 70% average-percent-viewed bar would be unmet if we had the data. |
| T5 | A goal worth paying for, and a place to send people if the goal is not just follows | **Unmet.** Offer, landing page and conversion event unresolved (C-001, C-004). |
| T6 | A monthly ceiling and daily cap you have written | **Unmet.** C-006 still open. Until both are in `plan/offer.md`, this kit plans at zero spend. |

## Organic levers (do these first; they cost $0)
The cheapest growth is already showing up on the winning posts. Spend time here before any Promote click.

1. **Fix the YouTube package.** The public title is still "AI & Technology," Buffer still calls the channel "you first," there are no playlists, no About links, and no public community tab. Rename the channel to match `@AIMythsExplained`, add a Shorts playlist, and link TikTok in About. Pin a comment on Hands, Mandelbrot and Detectors asking which myth to bust next, with a follow prompt.
2. **Make more of what is already winning, with a platform-specific hook.** The same video does not win in both places: Mandelbrot is the YouTube view leader and is still tiny on TikTok (115 views at last refresh). Hands is the TikTok breakout (4,405 views, 397 likes) and only mid-pack on YouTube. Detectors is the YouTube engagement leader (97 likes, 6.73% ER) and a miss on TikTok (2 views). Open the first one to two seconds with a concrete surprise, in the style of those three, and do not assume a YouTube winner can be boosted on TikTok (or the reverse).
3. **Diagnose the TikTok misses before posting more of the same slot.** Check in the TikTok app whether the 8 Nov prompt-injection video actually went public (Buffer: 0 views, 1 like). Treat the 6 Nov detectors video (2 views in four days) as a hook or distribution miss, not a candidate to boost. Photo carousels are weaker than the video Shorts (best carousel 402 views vs Hands 4,405, and several under 200). Keep the twice-daily YouTube 12:00 / 19:00 and TikTok 13:00 / 20:00 Shorts that you already switched to on 7 Nov; do not add more volume. Consider cutting or tightening the 10:00 and 17:00 carousels you approved on 9 Nov, rather than paying to expand them.
4. **Cross-post the winners, not the misses.** There is still no Facebook or Instagram channel in Buffer (Social Media noted your 7 Nov Facebook request; nothing was scheduled). Connecting Instagram Reels and Facebook Reels, then posting Hands, Mandelbrot and Detectors first, is free reach. After about 10 live Shorts, cut a long-form compilation for the YouTube Videos tab, which is currently empty.
5. **Keep the SEO titles that are already live.** The 5 Nov SEO pass is in place. Question-and-payoff titles are doing the work on YouTube (Detectors, Mandelbrot). Do not shred titles for the sake of change. The Buffer 10-scheduled-post limit no longer applies (plan limit 5,000).
6. **Confirm the finance mix on this channel.** After the handle moved to `@AIMythsExplained`, the 7 Nov Social Media audit still described finance Shorts scheduled 25 Nov to 14 Dec on the "you first" YouTube channel and on TikTok. You earlier asked for finance on "you first" only and had it removed from AI-Myths. If finance now lands on the same public AI-Myths channel, that will blur the brand just as the first myths are finding an audience. This plan does not change any of those posts; it needs your call.
7. **Collabs and community posts come after the format is stable.** No public community tab yet. Outreach to other AI-explainer creators is worth a later pass, once Hands-style hooks have a few repeats and the channel name is consistent.

## Paid ladder (draft only; nothing acted on)
Budgets below are **suggestions in AUD**, not caps you have authorised. Published benchmarks are in **USD** as their authors stated them. Do not start any rung until T1/T2/T3 on that specific post are solid, T6 is written by you, and a `RELEASES.md` row exists. Paid subscribers and promoted views do not count toward YouTube Partner Program eligibility (Google Help: https://support.google.com/youtube/answer/16869935).

| Stage | What | First candidate, if still ahead at the re-check | Suggested budget | What it tests | Start / kill / scale |
|---|---|---|---|---|---|
| 0 | Organic only | All live Shorts | A$0 | Which hooks hold after 7 days | Now, until at least 14 Nov (Hands turns 7 days) and a cap is set |
| 1 | TikTok Promote on one proven post (cheapest test) | "Why does AI struggle with hands?" (4,405 views, 9.51% ER) | A$7 to A$10 a day for 5 to 7 days, about **A$35 to A$70** total | Cost per follower and whether paid engagement stays near the organic 9.51% | Start only if Hands is still ≥2× TikTok median and ER ≥ 4% after 14 Nov. Kill if cost per follower is above about A$2, or if paid engagement falls far below organic. Scale only if cost per follower is under about A$1 and engagement holds. Third-party Promote view costs are often quoted around USD 0.50–1.00 per 1,000 views (https://viryze.com/blog/tiktok-ad-costs); follower campaigns are often quoted around USD 0.50–2.00 per follower (same page). TikTok itself does not guarantee results (https://www.tiktok.com/support/faq_detail?id=7581821549309843980). Guides also cite a Promote floor around USD 3–5 a day, varying by region (https://tokconnect.com/guides/does-tiktok-promote-work/). |
| 2 | YouTube Promote (Studio) or a small Google Ads video campaign, one Short, goal: subscribers | First choice for subscriber intent: Detectors (6.73% ER, 97 likes, 1,530 views). First choice for raw reach: Mandelbrot (3,742 views, 1.02% ER) — only if its engagement has improved or you accept a views-led test | One campaign of about **A$100 total** over 7 days (about A$14 a day). Google's playbook says results can start at USD 5 but it generally recommends at least USD 100 (https://services.google.com/fh/files/misc/youtube_promote_creator_playbook_us.pdf; also https://support.google.com/youtube/answer/16869935) | Cost per subscriber and whether retention holds with cold viewers | Start only after the chosen Short is ≥7 days old and still passes T2/T3 (Mandelbrot does not currently pass T3). Kill if cost per subscriber is above about A$3, or if you are paying for views that do not subscribe. Scale if cost per subscriber is under about A$1. Public tests vary widely: one 2026 Promote vs Demand Gen write-up reported about USD 1.00 per subscriber on Promote (cited via https://www.aureliusmedia.co/blog/youtube-ads-for-podcasts); other small creator tests land anywhere from well under USD 1 to about USD 3.40 (https://sprizzy.com/blog/cost-to-promote-youtube-video/). Shorts CPV is sometimes quoted around USD 0.10–0.30 (Store Growers, Feb 2026, via the same Aurelius roundup). Treat these as dated sanity checks, not targets. |
| 3 | TikTok Spark Ads / Ads Manager, only after Stage 1 has a unit cost you would repeat | Top 1–2 posts that already passed Stage 1 | Often a higher daily floor than Promote (third parties often cite about USD 20 a day per ad group; confirm in TikTok's own UI before budgeting). A 7-day two-cell test can run to a few hundred dollars | Which hook wins at scale, with better targeting than Promote | Skip this until Stage 1 is clearly efficient. Kill the loser ad group after 3–4 days if it is at least twice the winner's cost per follower. Do not use Spark to rescue Detectors or prompt injection on TikTok. |

**Suggested monthly ceiling, for you to consider when you fill in C-006:** start with a test envelope of **A$150 a month** (enough for one Stage 1 test and a reserve, or one Google-recommended YouTube Promote, not both plus a Spark campaign). Raise it only after a real cost per follower or subscriber is in your own account. This is a suggestion, not a cap, and it is not written into `plan/offer.md`.

Do not boost: the TikTok detectors video (2 views), the TikTok prompt-injection video (0 views reported), weak carousels, or any post that is merely "new." Promote is for posts that already work organically.

## Decisions you need to make
None of these have been actioned.
- Write a monthly ceiling and a daily cap in `plan/offer.md` (board card C-006). Until you do, paid stays planned at zero.
- Decide the paid goal: followers / subscribers, or a click to a site. If it is a site, name the landing URL and conversion (C-001, C-004).
- Set up, yourself, a TikTok Promote-capable account and a Google Ads account linked to `@AIMythsExplained` (C-002). No one in this kit will open those screens until you release paid.
- If and when you want the Ad Manager to go past advising, write a `RELEASES.md` row. There is no row today.
- Confirm whether finance Shorts should appear on `@AIMythsExplained` / TikTok `@aimyths.explained` from 25 Nov.
- Optional and organic: rename the YouTube channel, add a playlist and About links, and decide whether to connect Instagram and Facebook in Buffer.

## Timeline
| When (AEST) | What |
|---|---|
| 10–13 Nov | Organic only. Channel-name and playlist tidy-up, pinned comments on the three leaders, TikTok visibility check on detectors and prompt injection, finance-mix decision, optional IG/FB connect. Watch today's laptop Short and this evening's Ollama vs LM Studio posts; do not pay for them on day one. |
| 14 Nov | Hands on TikTok turns 7 days. Re-read Buffer (and TikTok Analytics if you can share a screenshot). If T2 and T3 still hold and C-006 plus a release row exist, Stage 1 is eligible. If not, wait. |
| 16 Nov | Mandelbrot on YouTube turns 7 days; Detectors will have 10 days. Re-read public and Studio numbers. Only then consider Stage 2, and only on a Short that still passes the bars. |
| 24 Nov | Broader re-check: more of the batch will have a week of data, so the median is more trustworthy. |
| After a winning Stage 1 or 2 | Review actual cost per follower or subscriber before any scale or Spark Ads. |

## Sources for this brief
- Buffer `list_channels`, `list_posts` (status sent, `includeMetrics`), `get_aggregated_post_metrics` — read 16:30–16:35 AEST 10 Nov 2026, org `6aebe432d3906cc5bde2b5e1`
- TubeAlfred (`user-Tubealfred-youtube--account-2`): `youtube_channel_get`, `youtube_channel_about`, `youtube_channel_shorts`, `youtube_channel_videos`, `youtube_channel_playlists`, `youtube_channel_community`, `youtube_videos_batch` — 16:33–16:36 AEST. The first TubeAlfred account had 0 credits and was not used for the channel or video stats in this brief.
- `/workspace/shorts/BATCH-STATUS.md`, Social Media `briefs/brief-2026-11-10.md` and `scorecard/scorecard-2026-W45.md`, `plan/offer.md`, `board/board.json`, `RELEASES.md` (no rows)
- Benchmarks: TikTok Support Promote FAQ https://www.tiktok.com/support/faq_detail?id=7581821549309843980 ; Viryze TikTok ad costs https://viryze.com/blog/tiktok-ad-costs ; TokConnect Promote guide https://tokconnect.com/guides/does-tiktok-promote-work/ ; Google YouTube Promote playbook https://services.google.com/fh/files/misc/youtube_promote_creator_playbook_us.pdf ; YouTube Help, Create & manage promotions https://support.google.com/youtube/answer/16869935 ; Aurelius Media benchmark roundup https://www.aureliusmedia.co/blog/youtube-ads-for-podcasts ; Sprizzy Promote tests https://sprizzy.com/blog/cost-to-promote-youtube-video/
