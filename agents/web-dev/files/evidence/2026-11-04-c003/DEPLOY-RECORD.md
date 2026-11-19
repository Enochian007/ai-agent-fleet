# C-003 Atlas crawl basics: applied and deployed, 2026-11-04 (Australia/Brisbane)

Approval: Dan, in chat 2026-11-04 (message t40u), answering "How should the Atlas search fixes get applied?" with "Have Web Dev apply and redeploy". One-off approval for this change only; it is not a standing release, so RELEASES.md was not edited (that file is member-only per CONTRACT.md section 7).

Brief applied: /workspace/seo-employee/drafts/c-003-atlas-crawl-basics/brief.md (sections 1 to 6).
Source: /workspace/game-studio/release. Pre-change backup: /workspace/game-studio/release-backup-2026-11-04.

Files changed:
- robots.txt (new), sitemap.xml (new, lastmod 2026-11-04)
- vercel.json: X-Robots-Tag noindex added to /sandbox.html and /nexus/code-sandbox.html, existing CSP and nosniff kept
- index.html: meta description, canonical, Open Graph, twitter:card, WebApplication JSON-LD; header mark is now h1.mark with a visually hidden "Game Design Studio"
- css/studio.css: .mark gets font-size: inherit (keeps the 14px look as an h1), .visually-hidden rule added
- nexus/index.html: meta description, canonical, og:title, og:description

Deploy: Vercel API (same route as prior deploys: files by SHA, project atlas-game-studio, target production, no build), team team_M1gUfcoqo1BekOPO93DAQUZg.
- New deployment: dpl_2BLqfUXTA3A3Ei4vce59tnjFc2vx, atlas-game-studio-4acj1f8yq-axiss-projects-b5a335f2.vercel.app
- Previous production (rollback target): dpl_BBuP4XJ1pgymXQZf5MDkgY1jJgiQ
- No env vars, domains or project settings changed.

Live verification (2026-11-04 ~09:53 to 09:56 Brisbane): see live-verify-curl.txt and the screenshots here.
- /robots.txt 200 text/plain, /sitemap.xml 200 application/xml, contents byte-identical to source
- / and /nexus/ 200, byte-identical to source, new head tags and h1 present
- /sandbox.html and /nexus/code-sandbox.html send X-Robots-Tag: noindex
- js/main.js 200; headless Chrome: studio canvas renders, 0 console errors, 0 failed requests on / and /nexus/
