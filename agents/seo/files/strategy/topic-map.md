# Topic map

Rebuilt 2026-11-03 (Australia/Brisbane) by an operator session running the seo-intake-and-map work on the member's word (Dan chose all three properties in chat on 2026-11-03; see `strategy/properties.md` Corrections). First pillars for each property. Evidence is thin: nothing is published on any property (`content/published.jsonl` empty), there are no scoreboards, and no search console route exists, so every pillar rests on what each site does (read 2026-11-03) and on what the public result sets for each query family show (web search, 2026-11-03). No traffic or ranking figure is claimed anywhere in this file.

One condition sits in front of every pillar below: none of the three sites has a crawlable page per topic yet. Each is a single page app, and the I Ching text lives only behind a JSON API. Until a property has an article or reference route and a sitemap, a pillar here is a plan for pages, not a set of pages that can rank (see the technical cards filed 2026-11-03).

## Pillars

### iching-hexagram-meanings: Hexagram meanings in Legge's translation
property: iching-oracle
intent: someone who has cast or looked up a hexagram wants the judgment, the image and the line statements for that number, and what a changing line turns it into
why_this_business: the site already holds all 64 hexagrams in James Legge's public domain translation, unparaphrased, with judgment, image and six lines each (https://iching-oracle-kappa.vercel.app/api/hexagrams/1, read 2026-11-03)
clusters:
  - hexagram-by-number: one hexagram's meaning | "hexagram 1 meaning", "I Ching hexagram 29", by number and by name (Qian, Kun, Kan)
  - changing-lines: one line of one hexagram | "hexagram 1 line 4 meaning", "hexagram 1 changing to 9"
  - unchanging-readings: a cast with no moving lines | "hexagram N no changing lines", "unchanging hexagram meaning"
created: 2026-11
retired:

### iching-casting-methods: How a cast is made and read
property: iching-oracle
intent: someone wants to cast the I Ching properly and understand why coins and yarrow give different odds and how to read the result
why_this_business: the site casts by three coins and by 49 yarrow stalks, states the line probabilities for coins, and accepts manual entry of lines tossed by hand (https://iching-oracle-kappa.vercel.app/, read 2026-11-03)
clusters:
  - coins-vs-yarrow: the two methods compared | "yarrow stalk method vs coins", "I Ching coin probabilities"
  - how-to-cast: the steps of a cast | "how to cast the I Ching with three coins", "old yin young yang 6 7 8 9"
  - reading-changing-lines: rules for which text applies | "how to read changing lines I Ching", "Zhu Xi rules"
created: 2026-11
retired:

### iching-legge-source: The Legge text and its sources
property: iching-oracle
intent: a reader wants a reliable public domain English I Ching and wants to know where a translation comes from and how it differs from others
why_this_business: the site's Sources and method section cites Legge, The Yî King, Sacred Books of the East volume XVI (1882, second edition 1899) and says what was removed (https://iching-oracle-kappa.vercel.app/, read 2026-11-03)
clusters:
  - legge-translation-online: the text itself | "Legge I Ching translation online", "Yi King Sacred Books of the East"
  - translation-comparison: Legge beside other English versions | "Legge vs Wilhelm I Ching"
created: 2026-11
retired:

### astro-natal-chart: Calculating a natal chart
property: astrology-pro
intent: someone wants a free birth chart from date, time and place and wants to trust how it was calculated
why_this_business: the site calculates tropical natal charts in the browser from a vendored ephemeris, takes an IANA time zone and coordinates, and sends nothing to a server (https://astrology-pro-ten.vercel.app/, meta description and page text, read 2026-11-03)
clusters:
  - free-birth-chart: the calculator query family | "free natal chart calculator", "birth chart no sign up"
  - birth-time-and-time-zone: getting the inputs right | "unknown birth time natal chart", "birth chart time zone daylight saving"
  - private-chart: charts that stay on the device | "birth chart calculator privacy", "astrology app that does not store data"
created: 2026-11
retired:

### astro-house-systems: House systems
property: astrology-pro
intent: someone sees planets move house between apps and wants to know which house system to use and why
why_this_business: the site offers Placidus, Whole Sign and Equal houses as a setting on every chart (https://astrology-pro-ten.vercel.app/, read 2026-11-03)
clusters:
  - placidus-vs-whole-sign: the comparison | "Placidus vs Whole Sign", "why did my planets change houses"
  - equal-houses: the third option | "Equal house system explained"
  - high-latitude-houses: where Placidus breaks | "Placidus above 66 degrees latitude"
created: 2026-11
retired:

### astro-aspects-and-placements: Aspects and traditional placements
property: astrology-pro
intent: someone with a chart wants to know what an aspect or a placement means, labelled honestly as tradition
why_this_business: the site ships traditional interpretations for ten planets, the nodes and the ascendant, and for five aspects with adjustable orbs, labelled as tradition and not science (https://astrology-pro-ten.vercel.app/data/interpretations.json, read 2026-11-03)
clusters:
  - aspect-orbs: how wide an aspect is | "aspect orbs astrology", "trine square sextile orb"
  - planet-in-sign: one placement | "Moon in Scorpio natal meaning", by planet and sign
created: 2026-11
retired:

### atlas-browser-3d-game-maker: Making 3D games in the browser
property: atlas-game-studio
intent: someone wants to build a small 3D game without installing an engine and share or download it as a playable file
why_this_business: the studio edits three.js scenes in the browser, runs cannon-es physics in Play, and exports one HTML5 file that runs from disk, plus a glTF download (/workspace/game-studio/release/README.md and https://atlas-game-studio-lake.vercel.app/, read 2026-11-03)
clusters:
  - no-install-3d-game-maker: the tool query family | "make a 3D game in the browser free", "online 3D game maker no download"
  - export-html5-game: shipping the result | "export game as single HTML file", "three.js game export"
  - browser-physics-games: physics in play mode | "cannon-es physics game tutorial", "browser physics sandbox"
created: 2026-11
retired:

### atlas-game-design-docs: Game design documents and templates
property: atlas-game-studio
intent: a new designer wants a structure for a game idea before building it: a design doc, a quest list, a genre template
why_this_business: the studio carries a Game Design Doc with genre templates, a Quest Board and a World Seed tool (/workspace/game-studio/release/README.md, read 2026-11-03)
clusters:
  - game-design-document-template: the doc itself | "game design document template", "GDD example"
  - quest-design: planning quests | "how to design quests for a game"
created: 2026-11
retired:

## Internal link map

iching-oracle
  n/a (no article published; content/published.jsonl empty, 2026-11-03)

astrology-pro
  n/a (no article published; content/published.jsonl empty, 2026-11-03)

atlas-game-studio
  n/a (no article published; content/published.jsonl empty, 2026-11-03)

## Retired

## Corrections
