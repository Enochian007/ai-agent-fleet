# Organic readiness for a paid test: AI-Myths Explained Shorts
Written 2026-11-05 at 17:05 AEST (Australia/Brisbane) by the Ad Manager. This was a read-only pass. RELEASES.md has no rows, so paid stays HELD. No ad screen was opened, and nothing in Buffer was changed.

## Verdict: NOT YET. There is no organic data to judge.
Not one Short has been published yet, so there is no organic signal to measure.

## What I read (all on 2026-11-05 at about 17:03 AEST)
| Fact | Value | Source |
|---|---|---|
| Buffer channels | 2: YouTube "AI-Myths Explained" and TikTok "aimyths.explained". Both connected. | Buffer list_channels |
| Buffer account created | 2026-11-05 at 12:04 AEST | Buffer get_account |
| Sent posts (sent, sending or error) | **0** | Buffer list_posts with includeMetrics |
| Scheduled posts | 20 (10 per channel). The first goes out 6 Nov at 19:00 AEST on YT and 20:00 AEST on TT, the last on 25 Nov. | Buffer list_posts, status scheduled |
| Shorts in the batch | 18 topics. Topics 1 to 9 plus the 6 Nov AI-detectors post are scheduled. Topics 10 to 18 are drafts because the Buffer free plan allows 10 scheduled posts per channel. | /workspace/shorts/BATCH-STATUS.md |
| Social Media kit metrics | None for these channels. Its scorecard and brief only cover DEV Community. | /workspace/social-media-employee/brief-latest.md, scorecard/ |
| Ad account, offer, landing page, caps | All unresolved. Board cards C-001 to C-004 are blocked and C-005 and C-006 are still todo. | plan/offer.md, board/board.json |

## What Buffer exposes, and its limits
- Per-post metrics (`get_post` / `list_posts` with includeMetrics) cover reactions, comments, impressions and reach where the network supports them. Aggregates (`get_aggregated_post_metrics`) always include post count, reactions and comments. Other fields only appear when every channel in the filter supports them.
- Metrics refresh about once a day and can lag by up to 24 hours. On the free plan, aggregates only reach back 31 days.
- **Buffer does not give average view duration, retention or % viewed, audience demographics, traffic source, or follower or subscriber change for YouTube or TikTok.** Those come from YouTube Studio and TikTok Analytics, and no route to either is connected yet.
- No sent posts exist yet, so I could not check which fields actually fill in for these two channels.

## Trigger thresholds for proposing a paid test
These are suggested thresholds based on common practice for Shorts and TikTok. The kit sets no numeric organic bar. Its evidence rule is that a number has a source and a read date, or it is not used.
| # | Trigger | Status |
|---|---|---|
| T1 | At least 6 Shorts live per platform and at least 7 days of data on each (enough for a median) | UNMET: 0 live |
| T2 | One Short with views at least 2 times the channel median after 7 days | UNMET: no data |
| T3 | Engagement rate ((likes + comments + shares) / views) of at least 4% on TikTok or at least 3% on YouTube Shorts, on that Short | UNMET: no data |
| T4 | Retention: average % viewed at least 70%, or at least 50% of viewers staying past 3 seconds (Studio or TikTok Analytics) | UNMET: Buffer has no field for this |
| T5 | A goal to buy, such as subscribers, a link click or a sign-up, with somewhere to send people | UNMET: offer, landing page and conversion are unresolved (C-001, C-004) |
| T6 | A monthly ceiling and a daily cap written by Dan | UNMET: C-006 |

Earliest realistic re-check: about **24 Nov 2026**. By then about 9 Shorts per platform will have aired, the earliest with 7 or more days of data.

## Paid test options (drafts only, nothing acted on). All budgets are SUGGESTIONS in AUD.
1. **TikTok Promote of the top organic post.** Goal: video views or follower growth. Suggested budget: A$5 to A$10 a day for 5 to 7 days, about A$35 to A$70 in total. Tests whether paid reach keeps the organic engagement rate and what each new follower costs. Prerequisites: a post that meets T2 and T3, C-006 caps, and a TikTok business or creator account with payment set up by Dan.
2. **TikTok Spark Ads in Ads Manager, the top 2 posts as an A/B test.** Suggested budget: about A$20 a day per ad group for 7 days, about A$280 in total. TikTok usually expects at least about A$20 a day per ad group, so check this against TikTok's own docs. Tests which myth angle wins at scale. Prerequisites: T1 to T3, a TikTok Ads Manager account, Spark authorisation codes, C-006, and a goal (C-001/T5).
3. **YouTube Promote (Studio) or Google Ads video campaign for the top Short.** Goal: views or subscribers. Suggested budget: A$5 to A$10 a day for 7 days, about A$35 to A$70 in total. Tests cost per subscriber and whether retention holds with cold audiences. Prerequisites: T2 and T4 met, a Google Ads account linked to the channel (C-002), C-006, and a goal or landing page if the aim is anything beyond subscribers (C-004).

## Missing, and who closes it
- Live posts and 7 or more days of data. Time closes this; the first posts air 6 and 9 Nov.
- Retention, shares and follower data. Dan or a teammate needs a read route to YouTube Studio and TikTok Analytics.
- Offer, goal and landing page (C-001, C-003, C-004) and caps (C-006). Dan needs to set these.
- The Buffer free-plan 10-post limit is holding back topics 10 to 18. This is a Social Media or Dan decision, not paid.
