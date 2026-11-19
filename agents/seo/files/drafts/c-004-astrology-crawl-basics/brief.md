# C-004: crawl basics for AstrologyPro

Property: astrology-pro, live at https://astrology-pro-ten.vercel.app
Prepared by seo-draft-run on 2026-11-05 (Australia/Brisbane). Nothing here has been pushed or deployed. This is a change brief for Dan or the Web Dev Employee to apply to the source in /workspace/astrology/release and redeploy.

## What was read this run

- Live https://astrology-pro-ten.vercel.app/robots.txt and /sitemap.xml both return 404 (read 2026-11-05).
- The live home page returns 200 and is byte identical to /workspace/astrology/release/index.html, so the local copy is the right file to edit.
- The site is one page. index.html and 404.html are the only HTML files; the Chart, Reading, Sky and Saved views are panels on that one page, switched in script.
- The home page head carries a meta description and the bare title "AstrologyPro". It has no canonical, no Open Graph or social tags and no structured data.
- The page has four h1 elements, one per panel. Three of them sit in panels marked hidden at load, so a reader and a crawler see one visible h1, "Natal chart".
- vercel.json sets cleanUrls and trailingSlash false and nothing else. The live response sends no Content-Security-Policy, so an inline JSON-LD block has nothing to clear.

## 1. New file: robots.txt (site root, next to index.html)

```
User-agent: *
Allow: /

Sitemap: https://astrology-pro-ten.vercel.app/sitemap.xml
```

Nothing on the site needs keeping out of search, so there is no Disallow line. See [Google's guide to writing a robots.txt file](https://developers.google.com/crawling/docs/robots-txt/create-robots-txt). The file format itself is defined in [RFC 9309, the Robots Exclusion Protocol](https://www.rfc-editor.org/rfc/rfc9309.html).

## 2. New file: sitemap.xml (site root)

```xml
<?xml version="1.0" encoding="UTF-8"?>
<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">
  <url>
    <loc>https://astrology-pro-ten.vercel.app/</loc>
    <lastmod>2026-11-05</lastmod>
  </url>
</urlset>
```

Only the home page is listed, because it is the only page. Set lastmod to the actual deploy date when it is applied. Format per the [sitemaps.org protocol](https://www.sitemaps.org/protocol.html). When an article route exists (card C-006), its pages are added here, and if the site moves to a custom domain every URL here and the Sitemap line in robots.txt change with it.

## 3. Head tags missing from index.html

Insert after the existing meta description line. The existing description stays as it is.

```html
<link rel="canonical" href="https://astrology-pro-ten.vercel.app/">
<meta property="og:type" content="website">
<meta property="og:site_name" content="AstrologyPro">
<meta property="og:title" content="AstrologyPro: natal chart calculator in your browser">
<meta property="og:description" content="Calculate a tropical natal chart with Placidus, Whole Sign or Equal houses, drawn as a wheel with aspect lines. Runs on your device, works offline.">
<meta property="og:url" content="https://astrology-pro-ten.vercel.app/">
<meta name="twitter:card" content="summary">
<script type="application/ld+json">
{"@context":"https://schema.org","@type":"WebApplication","name":"AstrologyPro","url":"https://astrology-pro-ten.vercel.app/","applicationCategory":"LifestyleApplication","operatingSystem":"Any (runs in a web browser)","isAccessibleForFree":true}
</script>
```

Notes for whoever applies it:

- The canonical matters here because cleanUrls makes /index and /index.html reach the same page. Google explains how it picks between duplicate addresses in its [guide to consolidating duplicate URLs](https://developers.google.com/search/docs/crawling-indexing/consolidate-duplicate-urls).
- The Open Graph tags follow the [Open Graph protocol](https://ogp.me/). The og:description is drawn from what the README says the chart calculates. Check it still matches before shipping.
- The structured data uses the [WebApplication type from Schema.org](https://schema.org/WebApplication). isAccessibleForFree is true because the site has no sign in or payment today. Drop it if that changes.
- No og:image is included because no share image exists yet. Add one later as a real file under the site.

## 4. Optional: a more descriptive title

The title is the brand name alone, which tells a searcher nothing about what the page does. A suggested replacement, to accept or refuse:

```html
<title>AstrologyPro: natal chart calculator in your browser</title>
```

## 5. The h1 elements

No change is needed. One h1 is visible at a time, which is what a single page app with panels should do. If the title in section 4 is adopted, the visible heading could become "Natal chart calculator" so the heading and the title agree, but that is a wording choice, not a fault.

## 6. The not found page, for information

404.html sends every unknown address back to the home page with a script redirect. The status code is still 404, which is correct, so nothing breaks for search. A plain not found page with a link home would be clearer for a person who mistyped an address. This is not part of the card.

## How to confirm after deploy

1. https://astrology-pro-ten.vercel.app/robots.txt and /sitemap.xml return 200 with the contents above.
2. The page source of the home page shows the canonical, the Open Graph tags and the JSON-LD block.
3. The seo-index-sweep routine can then use the sitemap; a verify card is proposed for it.
