# Properties

Operator session, 2026-11-03 (Australia/Brisbane), on the member's word: Dan answered "All" in chat on 2026-11-03 when asked which of the three candidate sites this Employee should grow (see `## Corrections`). Three property blocks are now established below, each read this day: home page fetched with status 200, `robots.txt` and `/sitemap.xml` fetched with status 404, and the source folder on this machine read. Publishing stays held: `RELEASES.md` carries no release row, and none of the three properties has an article route yet (see `publish_route` in each block).

History kept from earlier passes:

Written by seo-intake-and-map on its first run, 2026-10-22 (Australia/Sydney). Properties established this run: none. The member has not named a site, and no home page, blog, or business site was found on the member's own public surfaces (GitHub profile `https://api.github.com/users/Enochian007` has an empty blog field, the DEV Community profile `https://dev.to/api/users/by_username?url=enochian007` has an empty website field, both read 2026-10-22). The one project named during install, `https://github.com/Enochian007/QuantumApp`, is a repository with no commits (GitHub API, read 2026-10-22). A property block is added here the day the member names a site. Until then this file carries no property block, which every routine reads as "no property yet" rather than as a broken file.

Candidate surfaces read and not adopted as properties, with the reason:
- DEV Community profile `https://dev.to/enochian007`: the member's own posts, each a CodePen embed with a one line caption (DEV API `https://dev.to/api/articles?username=enochian007`, read 2026-10-22). Not adopted: it is a third party platform, publishing there is a surface route that needs the member's own signed in session, and nothing on it names a business to grow.
- CodePen profile `https://codepen.io/Enochian007`: refused a plain fetch with status 403 on 2026-10-22. Not adopted for the same reason.

Monthly pass, 2026-11-02 (Australia/Brisbane): three live web apps of the member's were found and read, each returning its home page with status 200. None is adopted, because the member has not named which one, if any, this Employee should grow, and none is a business or blog site with articles. None serves a `robots.txt` or a `/sitemap.xml` (both status 404, read 2026-11-02), so whichever is chosen needs a sitemap before indexing work can start.
- `https://atlas-game-studio-lake.vercel.app`, title Atlas Game Design Studio.
- `https://astrology-pro-ten.vercel.app`, title AstrologyPro.
- `https://iching-oracle-kappa.vercel.app`, title I Ching Oracle.
The GitHub profile `https://api.github.com/users/Enochian007` still has an empty blog field and the DEV Community profile still names no website (both read 2026-11-02).

## Working days and hours
Monday to Friday, three cards a day. Pushes only between 09:00 and 18:00 local time. Assumption, not read from the member. Correct it with one line in `## Corrections` below.

## Thresholds
runway_threshold: 15
judgement_window: 14
stall_window: 21
sitemap_staleness_window: 14
archive_window_days: 90
refresh_share: 2
request_allowance: 12
per_property_request_cap: 10
second_request_cap: 5
data_lag_days: 3
min_compare_days: 7
win_position: 5.0
distance_position: 20.0
impression_floor: 50
rate_floor: 100
path_match_floor: 0.66
scoreboard_max_lines: 80
rank_latest_max_lines: 30
refill_block: 30

## Search endpoint
n/a (the member has named no search endpoint. `web.search` takes the harness route, which on this harness is the bot's built in web search)

Native Generative AI report: n/a (no property, and no Search Console route on this harness yet. Read route to record once a property exists: Search Console, Performance, Generative AI, through a signed in browser or a read only connector)

## atlas-game-studio: Atlas Game Design Studio
publish_route: n/a (not established: the site is a single page browser app with no blog or article route; read https://atlas-game-studio-lake.vercel.app/ 2026-11-03)
repository: /workspace/game-studio/release (source copy on this machine, read only to this Employee; no git repository, deployed to Vercel project atlas-game-studio by direct upload, read 2026-11-03)
branch: n/a (no git repository in the source folder, read 2026-11-03)
post_registry: n/a (no post route exists)
post_prefix: n/a (no published article URL exists)
sitemaps:
  - n/a (none declared: https://atlas-game-studio-lake.vercel.app/robots.txt and /sitemap.xml both 404, home page head names no sitemap, read 2026-11-03)
editorial_conventions: not established (no articles published)
hero_spec: not established (no articles published)
country: not established (English page, html lang en; no market named on the site. The member is in Australia, which is not a statement about the audience)
search_screen: n/a (no Search Console property confirmed; no read route on this harness)
analytics_screen: n/a (no analytics property confirmed; no read route on this harness)
operator_notes:
  - 2026-11-03: home page has a title only, no meta description, no h1, no canonical, no Open Graph tags, no structured data, about 75 words of visible text, all of it editor controls. Crawlable pages read: / , /nexus/ (title "ATLAS NEXUS Ω · Creative Dev Workspace"), /sandbox.html, all status 200.
  - 2026-11-03: the studio is due to be renamed (member decision pending in chat). Brand queries are not targeted until the new name is settled; the topic map targets non-brand query families only.

## astrology-pro: AstrologyPro
publish_route: n/a (not established: the site is a single page browser app with no blog or article route; read https://astrology-pro-ten.vercel.app/ 2026-11-03)
repository: /workspace/astrology/release (source copy on this machine, read only to this Employee; no git repository, deployed to Vercel project astrology-pro by direct upload, read 2026-11-03)
branch: n/a (no git repository in the source folder, read 2026-11-03)
post_registry: n/a (no post route exists)
post_prefix: n/a (no published article URL exists)
sitemaps:
  - n/a (none declared: https://astrology-pro-ten.vercel.app/robots.txt and /sitemap.xml both 404, home page head names no sitemap, read 2026-11-03)
editorial_conventions: not established (no articles published)
hero_spec: not established (no articles published)
country: not established (English page, html lang en; the built in example chart is Sydney 1990, which is a demo input and not a market statement)
search_screen: n/a (no Search Console property confirmed; no read route on this harness)
analytics_screen: n/a (no analytics property confirmed; no read route on this harness)
operator_notes:
  - 2026-11-03: home page carries a meta description, four h1 elements (one per tab) and about 180 words; no canonical, no Open Graph tags, no structured data. The site states that longitudes are astronomy, the reading is traditional astrology and not a scientific claim, and nothing is sent to a server. Interpretations live in /data/interpretations.json (bodies, aspects, ascendant), read 2026-11-03.

## iching-oracle: I Ching Oracle
publish_route: n/a (not established: the site is a FastAPI app serving one page and a JSON API, with no blog or article route; read https://iching-oracle-kappa.vercel.app/ 2026-11-03)
repository: /workspace/iching/release (source copy on this machine, read only to this Employee; no git repository, deployed to Vercel project iching-oracle by direct upload, read 2026-11-03)
branch: n/a (no git repository in the source folder, read 2026-11-03)
post_registry: n/a (no post route exists)
post_prefix: n/a (no published article URL exists)
sitemaps:
  - n/a (none declared: https://iching-oracle-kappa.vercel.app/robots.txt and /sitemap.xml both 404 with a JSON body, home page head names no sitemap, read 2026-11-03)
editorial_conventions: not established (no articles published)
hero_spec: not established (no articles published)
country: not established (English page, html lang en; no market named on the site)
search_screen: n/a (no Search Console property confirmed; no read route on this harness)
analytics_screen: n/a (no analytics property confirmed; no read route on this harness)
operator_notes:
  - 2026-11-03: home page has one h1, h2 sections for the sixty-four, Journal, and Sources and method, and about 620 words; no meta description, no canonical, no Open Graph tags, no structured data. All 64 hexagrams in Legge's public domain translation are served only as JSON from /api/hexagrams/{number} (status 200, read 2026-11-03), so none has its own crawlable page. The site says a cast selects passages and does not claim divinatory accuracy.

## Native Generative AI integration
n/a (no Search Console property mapped for any of the three properties and no Search Console read route on this harness, checked 2026-11-03. Read route to record once one exists: Search Console, Performance, Generative AI, through a signed in browser or a read only connector)

## Corrections
2026-11-03: Dan (member), in chat on 2026-11-03, answered "All" to which site this Employee should grow: Atlas Game Design Studio (https://atlas-game-studio-lake.vercel.app), AstrologyPro (https://astrology-pro-ten.vercel.app) and I Ching Oracle (https://iching-oracle-kappa.vercel.app). Recorded by an operator session. Publishing stays held per RELEASES.md.
