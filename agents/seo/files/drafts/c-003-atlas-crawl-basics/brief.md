# C-003: crawl basics for Atlas Game Design Studio

Property: atlas-game-studio, live at https://atlas-game-studio-lake.vercel.app
Prepared by seo-draft-run on 2026-11-04 (Australia/Brisbane). Nothing here has been pushed or deployed. This is a change brief for Dan or the Web Dev Employee to apply to the source in /workspace/game-studio/release and redeploy.

## What was read this run

- Live https://atlas-game-studio-lake.vercel.app/robots.txt and /sitemap.xml both return 404 (read 2026-11-04).
- Live / , /nexus/ , /sandbox.html and /nexus/code-sandbox.html all return 200 (read 2026-11-04).
- The live home page is byte identical to /workspace/game-studio/release/index.html, so the local copy is the right file to edit.
- The home page head has a title and nothing else that search engines use: no meta description, no canonical, no Open Graph or social tags, no structured data, and the body has no h1.
- /sandbox.html and /nexus/code-sandbox.html are blank script runners used inside iframes. They carry no content worth indexing.

## 1. New file: robots.txt (site root, next to index.html)

```
User-agent: *
Allow: /

Sitemap: https://atlas-game-studio-lake.vercel.app/sitemap.xml
```

The sandbox pages are kept out of search with a noindex header (section 3), not with a Disallow line. A crawler has to be able to fetch a page to see its noindex, and a disallowed URL can still be listed from links pointing at it. See [Google's guide to blocking indexing](https://developers.google.com/search/docs/crawling-indexing/block-indexing) and [Google's robots.txt guide](https://developers.google.com/search/docs/crawling-indexing/robots/create-robots-txt). The file format itself is defined in [RFC 9309, the Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html).

## 2. New file: sitemap.xml (site root)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://atlas-game-studio-lake.vercel.app/</loc>
    <lastmod>2026-11-04</lastmod>
  </url>
  <url>
    <loc>https://atlas-game-studio-lake.vercel.app/nexus/</loc>
    <lastmod>2026-11-04</lastmod>
  </url>
</urlset>
```

Only the two real pages are listed. Set lastmod to the actual deploy date when it is applied. Format per the [sitemaps.org protocol](https://www.sitemaps.org/protocol.html). If the site moves to a custom domain or the studio is renamed onto a new address, every URL here and the Sitemap line in robots.txt change with it.

## 3. vercel.json: noindex on the two sandbox pages

Add one header to each of the two existing sandbox entries in the headers array (the ones whose source is /sandbox.html and /nexus/code-sandbox.html), keeping the existing Content-Security-Policy and X-Content-Type-Options headers as they are:

```json
{ "key": "X-Robots-Tag", "value": "noindex" }
```

## 4. Head tags missing from index.html

Insert after the existing title line. The studio rename is still pending, so the wording uses the current name; swap the name in the title, og:title, og:site_name and the JSON-LD name when the new one is settled.

```html
<meta name="description" content="Build 3D game scenes in your browser: place objects, tune physics and lighting, script behaviours, preview play, and export a playable HTML5 build. No install.">
<link rel="canonical" href="https://atlas-game-studio-lake.vercel.app/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Atlas Game Design Studio">
<meta property="og:title" content="Atlas Game Design Studio: browser 3D game editor">
<meta property="og:description" content="Build 3D game scenes in your browser and export a playable HTML5 build.">
<meta property="og:url" content="https://atlas-game-studio-lake.vercel.app/">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebApplication","name":"Atlas Game Design Studio","url":"https://atlas-game-studio-lake.vercel.app/","applicationCategory":"DesignApplication","operatingSystem":"Any (runs in a web browser)","browserRequirements":"Requires a modern browser with WebGL","isAccessibleForFree":true}
</script>
```

Notes for whoever applies it:

- The description is drawn from what the README says the studio does. Check it still matches before shipping.
- isAccessibleForFree is set to true because the site has no sign in or payment today. Drop it if that changes with the planned backend.
- The page CSP has script-src 'self', which blocks running inline script. A JSON-LD block is data rather than executed script, so it is not affected, but confirm it appears in a rich results test after deploy.
- No og:image is included because no share image exists yet. Add one later as a real file under the site.

## 5. A visible h1 on the home page

The page has no h1. The lowest risk change is to turn the existing ATLAS mark in the header into the heading, keeping its class so the styling does not move:

```html
<h1 class="mark">ATLAS <span class="visually-hidden">Game Design Studio</span></h1>
```

This needs a .visually-hidden rule in css/studio.css if one does not already exist (the standard clip pattern), and a quick check that .mark styles still apply to an h1.

## 6. /nexus/ head

/nexus/ is the second indexable page. Give it the same three basics: a meta description, a canonical of https://atlas-game-studio-lake.vercel.app/nexus/ , and og:title plus og:description. Its body copy should be read before writing the description, which this brief does not do.

## How to confirm after deploy

1. https://atlas-game-studio-lake.vercel.app/robots.txt and /sitemap.xml return 200 with the contents above.
2. curl -I on /sandbox.html shows X-Robots-Tag: noindex.
3. The page source of the home page shows the description, canonical, Open Graph tags, JSON-LD and an h1.
4. The seo-index-sweep routine can then use the sitemap; a verify card is proposed for it.

## Applied, 2026-11-04 (Australia/Brisbane)

Applied in full (sections 1 to 6) to /workspace/game-studio/release on Dan's chat approval (t40u) and deployed to production as Vercel dpl_2BLqfUXTA3A3Ei4vce59tnjFc2vx. Live checks passed the same morning; record at /workspace/web-dev-employee/evidence/2026-11-04-c003/DEPLOY-RECORD.md. Not yet done: a rich results test for the JSON-LD, Search Console sitemap submission, and the seo-index-sweep verify card.
