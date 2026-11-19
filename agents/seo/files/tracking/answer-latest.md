# Answer visibility, 2026-11-05 (2026-W45)

Run sav-2026-W45-f25b8a16 by seo-answer-visibility. Status: partial. File and eligibility work done; no answer sampling possible.

## Scope
- Question set: none. `strategy/answer-map.md` has no buyer questions seeded (read 2026-11-05), so coverage is 0 of 0 approved questions and no answer surface was queried. Nothing was invented to fill the gap.
- Surfaces: Google AI Overviews / AI Mode, ChatGPT search, Bing / Copilot all untested this run (null, not zero). Locale and mode: n/a.
- Properties checked: atlas-game-studio, astrology-pro, iching-oracle. Method: plain HTTPS fetch from the box, 2026-11-05 about 11:25 AEST. Evidence: `tracking/answers/evidence/2026-11-05/`.

## Native Google Search Console Generative AI report
Unavailable for all three properties: no Search Console property is mapped and no read route exists on this harness. Recorded as null with reason in `tracking/generative-ai/observations.jsonl` (3 rows). See `tracking/generative-ai-latest.md`.

## Observations
- Answer samples: 0 attempted, 0 observed, mentions n/a, citations n/a, AI Overview trigger rate n/a. `tracking/answers/observations.jsonl` not created because there is nothing valid to record.

## Eligibility (owned pages)
| Property | Home | robots.txt | sitemap.xml | Canonical | Meta description | Structured data | Visible words |
|---|---|---|---|---|---|---|---|
| atlas-game-studio | 200 | 200, allows all, names sitemap | 200, lists / and /nexus/ (both 200) | yes, self | yes | WebApplication JSON-LD | about 78 |
| astrology-pro | 200 | 404 | 404 | none | yes | none | about 180 |
| iching-oracle | 200 | 404 (JSON body) | 404 (JSON body) | none | none | none | about 620 |

No X-Robots-Tag header and no robots meta on any home page, so nothing blocks indexing; crawler policy stays the owner's default (allow all).

New since 2026-11-03: atlas-game-studio now serves robots.txt, a sitemap, a canonical, a description, Open Graph tags and JSON-LD. That looks like the C-003 brief going live. Card C-007 (owned by seo-index-sweep) can check it against the brief; this routine doesn't tick it.

Already covered by board cards, so no duplicates filed: astrology-pro and iching-oracle sitemap, robots and head tags (C-004, C-005); where articles would live (C-006); thin topic maps (C-008 to C-010). I Ching hexagram texts are still only reachable as JSON at `/api/hexagrams/{n}`, so no hexagram has a crawlable answer page. The topic map already targets this through iching-hexagram-meanings.

## Representation check
Atlas's live JSON-LD says `isAccessibleForFree: true`. The answer map lists pricing as not established. It isn't a confirmed error, but answers would repeat it, so the member should confirm it. Folded into the research card below.

## Work proposed
- Inbox card (id assigned by standup): seed the answer map's buyer-question set v1 and confirm audience, locale, engines and pricing. Owner seo-intake-and-map, member-action. Acceptance: next Thursday's run can sample at least one approved question per property.

## Next owner action
Dan needs to supply or approve real user questions and the target audience for each site, so intake can write question set v1. Optional: add each site to Google Search Console and give this harness a read route, so the native Generative AI report can be read.

## Comparability
First run, so there is no baseline. Search metrics, sampled answers, referrals and conversions are all unmeasured this period and stay separate.
