# C-006: where articles would live on each of the three sites

Prepared by seo-draft-run on 2026-11-09 (Australia/Brisbane). This is a plan for Dan to accept or refuse. Nothing is built, pushed, deployed or published, and publishing stays held in RELEASES.md. Each source folder on this machine has no git repository, so any change below is a Web Dev change that Dan approves first.

Facts here were read on 2026-11-09 from the source folders and the live sites. Live sitemap.xml returns 200 on Atlas and AstrologyPro and 404 on I Ching Oracle, so the C-005 crawl brief is still not applied there.

Rule common to all three: one route prefix, one registry file the sitemap is built from, and one sitemap source, so a published article can never be missing from the sitemap. Sitemap limits are 50,000 URLs or 50 MB uncompressed per file, which is far above anything these sites will reach (Google sitemap documentation, https://developers.google.com/search/docs/crawling-indexing/sitemaps/build-sitemap, fetched 2026-11-09).

## 1. Atlas Game Design Studio (atlas-game-studio)

- Site shape: plain static folder at /workspace/game-studio/release, deployed to Vercel by direct upload, no build step (vercel.json sets buildCommand to empty and outputDirectory to ".").
- Route: /guides/ for the index and /guides/<slug>.html for each article. Static files need no framework.
- Registry file: guides/registry.json in the release folder, one object per article with slug, title, description, date, and lastmod.
- Sitemap source: the existing sitemap.xml at the release root, listing / plus every registry entry. Until a build step exists, Web Dev regenerates it from the registry with a small Node script run before each upload.
- Constraint to carry: the catch all header rule in vercel.json sets a strict Content-Security-Policy with style-src 'self' (no inline styles) and form-action 'none'. Article pages must use an external stylesheet and no inline style attributes, or the rule needs a deliberate exception. The sandbox and code-sandbox pages are noindex and stay out of the sitemap.
- Open item for Dan: the studio is due to be renamed. Article copy and the page title pattern wait for the new name, so the route can be built first and the first article held.

## 2. AstrologyPro (astrology-pro)

- Site shape: static folder at /workspace/astrology/release with a Node test script, deployed by direct upload. vercel.json sets cleanUrls true and trailingSlash false, so /guides/<slug> resolves from guides/<slug>.html.
- Route: /guides for the index and /guides/<slug> for each article, using the existing clean URL setting.
- Registry file: guides/registry.json in the release folder, same fields as Atlas.
- Sitemap source: the existing sitemap.xml at the release root, regenerated from the registry. The package.json already has a test script, so a node test that fails when a registry slug has no file or no sitemap line is a cheap guard.
- Constraint to carry: the site states that its reading is traditional astrology and not a scientific claim. Every article carries that framing and makes no predictive claim, per the forbidden claims in strategy/answer-map.md.

## 3. I Ching Oracle (iching-oracle)

- Site shape: FastAPI app at /workspace/iching/release, entry api/index.py re-exports app.main:app on Vercel. The "/" route returns static/index.html and static/ is mounted at /static. Anything not declared as a route is a JSON 404.
- Route: /learn for the index and /learn/<slug> for each article, and later one page per hexagram at /hexagram/<number>, because today all 64 Legge texts are served only as JSON at /api/hexagrams/{number} and none has a crawlable page. Both are new GET routes in app/main.py, declared before the static mount.
- Registry file: app/data/articles.json beside the existing app/data/legge.json, with the same fields as the other two. Hexagram pages need no registry because app/data/legge.json already lists all 64.
- Sitemap source: the /sitemap.xml route proposed in the C-005 brief, built at request time from app/data/articles.json plus the 64 hexagram numbers, so it cannot drift from the content. This depends on C-005 being applied first. The same /robots.txt route already carries the Sitemap line.
- Constraint to carry: the site does not claim divinatory accuracy. Articles use Legge's public domain 1882 translation as the cited text and make no predictive claim.

## Decisions for Dan

1. Accept or refuse the three routes above. Accepting means a Web Dev card per site, not a publish.
2. For Atlas, confirm the rename can settle before the first article, or say to proceed under the current name.
3. For I Ching Oracle, say whether per hexagram pages come first, since they use text already on the site, or the /learn route does.
4. Apply C-005 for I Ching Oracle first, since its sitemap route is the base for everything in section 3.


## Decision (2026-11-09, Dan)

- All three proposed routes above are REJECTED. No Web Dev implementation, no alternative routes, do not re-ask.
- Atlas: wait for the studio rename before its first article.
- I Ching Oracle: start with hexagram pages when work resumes. Crawl fixes (C-005) remain on hold; this is not approval to build now.
