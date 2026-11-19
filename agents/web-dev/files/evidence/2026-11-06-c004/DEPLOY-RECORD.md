# C-004 AstrologyPro crawl basics: applied and deployed, 2026-11-06 (Australia/Brisbane)

Approval: Dan, in chat 2026-11-06 ~08:02 Brisbane, answering a card with "Yes — have Web Dev apply the AstrologyPro crawl-fix brief and redeploy". One-off approval for this change only; it is not a standing release, so RELEASES.md was not edited (that file is member-only per CONTRACT.md section 7).

Brief applied: /workspace/seo-employee/drafts/c-004-astrology-crawl-basics/brief.md (sections 1 to 3 only; sections 4 to 6 not applied).
Source: /workspace/astrology/release. Pre-change backup: /workspace/astrology/release-backup-2026-11-06.
Pre-check: live / was byte-identical to local index.html before editing.

Files changed:
- robots.txt (new, exactly as brief)
- sitemap.xml (new, lastmod 2026-11-06)
- index.html: canonical, Open Graph (type, site_name, title, description, url), twitter:card, WebApplication JSON-LD inserted after the meta description; description and title unchanged. og:description checked against README (tropical, Placidus/Whole Sign/Equal, wheel, aspects, offline): matches.

Deploy: Vercel API via Vercel connector (same route as prior deploys: files by SHA, project astrology-pro, target production, no build), team team_M1gUfcoqo1BekOPO93DAQUZg. Only the 3 changed files uploaded; others referenced by SHA. Body: deploy-body.json.
- New deployment: dpl_2FqxMrMCKFrGvMpYDPJs6QHY3H6S, astrology-7wnacz2qd-axiss-projects-b5a335f2.vercel.app
- Previous production (rollback target): dpl_FXVLKN7pg1ZLgD45axmddNAMCCcV (astrology-4hjpayged-axiss-projects-b5a335f2.vercel.app)
- No env vars, domains or project settings changed.

Live verification (2026-11-06 ~08:04 to 08:06 Brisbane): see live-verify-curl.txt, headless.txt and live-home.png.
- /robots.txt 200 text/plain, /sitemap.xml 200 application/xml, contents byte-identical to source
- / 200 text/html, byte-identical to source, new head tags and 1 JSON-LD block present
- js/app.js and css/style.css 200
- headless Chrome: chart page renders (canvas present), 0 script errors; 1 console error = 404 on /favicon.ico, pre-existing (no favicon in source before or after), out of scope
