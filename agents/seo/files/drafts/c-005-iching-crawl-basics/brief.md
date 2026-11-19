# C-005: crawl basics for I Ching Oracle

Property: iching-oracle, live at https://iching-oracle-kappa.vercel.app
Prepared by seo-draft-run on 2026-11-06 (Australia/Brisbane). Nothing here has been pushed or deployed. This is a change brief for Dan or the Web Dev Employee to apply to the source in /workspace/iching/release and redeploy.

## What was read this run

- Live https://iching-oracle-kappa.vercel.app/robots.txt and /sitemap.xml both return 404 with the FastAPI JSON body {"detail":"Not Found"} (read 2026-11-06).
- The live home page returns 200 and is byte identical to /workspace/iching/release/static/index.html, so the local copy is the right file to edit.
- This site is a FastAPI app, not a static folder. app/main.py serves the page from the "/" route, mounts static/ under /static, and answers everything else under /api. A robots.txt or sitemap.xml dropped into static/ would appear at /static/robots.txt, which crawlers never look at. Both files need their own routes.
- The home page head has the bare title "I Ching Oracle", no meta description, no canonical, no Open Graph tags and no structured data. It has one h1 and h2 sections for the sixty-four, the Journal, and Sources and method.
- The live response sends no Content-Security-Policy, so an inline JSON-LD block has nothing to clear.
- A HEAD request to the home page returns 405, because FastAPI GET routes do not answer HEAD by default. Search engines fetch with GET, so this does not block indexing, but some link checkers and uptime tools use HEAD. Noted for information, not part of the card.

## 1. New routes in app/main.py: robots.txt and sitemap.xml

Add these next to the existing "/" route, before the static mount. Response and PlainTextResponse come from fastapi.responses; Response is already imported, and PlainTextResponse needs adding to that import line.

```python
SITE_URL = "https://iching-oracle-kappa.vercel.app"

ROBOTS_TXT = f"""User-agent: *
Allow: /
Disallow: /api/journal
Disallow: /api/castings

Sitemap: {SITE_URL}/sitemap.xml
"""

SITEMAP_XML = f"""<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>{SITE_URL}/</loc>
    <lastmod>2026-11-06</lastmod>
  </url>
</urlset>
"""


@app.get("/robots.txt", include_in_schema=False)
def robots_txt() -> PlainTextResponse:
    return PlainTextResponse(ROBOTS_TXT)


@app.get("/sitemap.xml", include_in_schema=False)
def sitemap_xml() -> Response:
    return Response(SITEMAP_XML, media_type="application/xml")
```

Why these lines:

- The two Disallow lines keep a person's own journal entries and individual castings out of search. Nothing else on the site needs hiding. The hexagram data under /api/hexagrams stays crawlable on purpose, because the page reads it.
- Only the home page goes in the sitemap, because it is the only page today. Set lastmod to the actual deploy date when it is applied.
- FastAPI's own [guide to custom responses](https://fastapi.tiangolo.com/advanced/custom-response/) covers PlainTextResponse and setting a media type. The robots.txt format is defined in [RFC 9309, the Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html), and [Google's guide to writing a robots.txt file](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt) explains how it reads the rules. The sitemap follows the [sitemaps.org protocol](https://www.sitemaps.org/protocol.html).

## 2. Head tags missing from static/index.html

Insert after the title line.

```html
<meta name="description" content="Cast an I Ching hexagram with three coins or yarrow stalks and read the matching passages from James Legge's 1882 translation of all 64 hexagrams. Keep a journal of your readings.">
<link rel="canonical" href="https://iching-oracle-kappa.vercel.app/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="I Ching Oracle">
<meta property="og:title" content="I Ching Oracle: cast a hexagram and read Legge's translation">
<meta property="og:description" content="Three coin and yarrow stalk casting, the full Legge text of the 64 hexagrams, and a reading journal.">
<meta property="og:url" content="https://iching-oracle-kappa.vercel.app/">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebApplication","name":"I Ching Oracle","url":"https://iching-oracle-kappa.vercel.app/","applicationCategory":"ReferenceApplication","operatingSystem":"Any (runs in a web browser)","isAccessibleForFree":true}
</script>
```

Notes for whoever applies it:

- The description and Open Graph text are drawn from what the README and the page say the site does. They say a cast arranges the text and make no claim about predicting anything, which matches the README's own line that the program does not claim divinatory accuracy. Check they still match before shipping.
- The canonical gives search one address for the home page. Google explains how it picks between duplicate addresses in its [guide to consolidating duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
- The Open Graph tags follow the [Open Graph protocol](https://ogp.me/). No og:image is included because no share image exists yet.
- The structured data uses the [WebApplication type from Schema.org](https://schema.org/WebApplication). isAccessibleForFree is true because the site has no sign in or payment today. Drop it if that changes.

## 3. Optional: a more descriptive title

The title is the brand name alone. A suggested replacement, to accept or refuse:

```html
<title>I Ching Oracle: cast a hexagram, read the Legge translation</title>
```

## 4. The larger opening, for a later card

All 64 hexagram texts are public domain and already on the server, but they are reachable only as JSON from /api/hexagrams/{number}. None has its own page, so none can be found in search. A server rendered page per hexagram (for example /hexagram/1 through /hexagram/64), each with its own title, description and sitemap entry, is the biggest single gain on this property. That is a new route and template, so it belongs with the article route decision on card C-006 rather than in this change. When those pages exist, each one is added to the sitemap route above.

## How to confirm after deploy

1. https://iching-oracle-kappa.vercel.app/robots.txt and /sitemap.xml return 200 with the contents above, as text/plain and application/xml.
2. The page source of the home page shows the meta description, the canonical, the Open Graph tags and the JSON-LD block.
3. The seo-index-sweep routine can then use the sitemap; a verify card is proposed for it.
