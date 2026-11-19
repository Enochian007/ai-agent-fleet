# Editorial calendar

Created by seo-intake-and-map on 2026-10-22 with zero entries. `seo-calendar-refill` is the only writer from now on and appends each block immediately after the last existing entry and before the first trailing section named below. No entry is ever modified, reordered, renumbered, reworded, or deleted. An entry's published state lives in `content/published.jsonl`, never here.

Last updated: 2026-11-04

## Entry format

Every entry is one block in this exact shape, and `seo-draft-run` parses it:

```
### E-NNN | <property-id> | <slug>
- Title: <how it will render>
- Primary keyword: <the single query> | intent: <informational, commercial, comparison, or navigational>
- Secondary keyword: <one, becomes a section or an FAQ question>
- Pillar: <pillar-id> | Cluster: <cluster-id>
- Competitors to beat:
  - <URL> | <one clause on why it is weak>
  - <URL> | <one clause on why it is weak>
- Angle: <the argument the ranking pages do not make>
- Distinct element: <the table, checklist, decision tree, scorecard, or worked example only this article has>
- Outline:
  1. <section heading phrased as a question>
- FAQ:
  1. <question>
- Internal links: <slugs on this property verified to exist at write time>
- Call to action: <the one thing the reader does, and the surface it points at>
- Statistics: <source bank ids used, or none>
- Added: <YYYY-MM-DD> by seo-calendar-refill
```

Numbering: `E-NNN`, three digits, one sequence across the whole file, never reused.

Trailing sections, in this order, always after the last entry block: `## Source bank`, then `## Do not cite`. Entries go before `## Source bank`.

## Entries

#### Block added 2026-11-04 by seo-calendar-refill: E-001 to E-014, 14 entries defended of a 30 entry block per property (4 atlas-game-studio, 5 astrology-pro, 5 iching-oracle). Short because every property is new, has no rank evidence and no published article yet, and its topic map holds only a few clusters with confirmed demand

### E-001 | atlas-game-studio | game-design-document-template
- Title: Game Design Document Template, With a Filled Example You Can Copy
- Primary keyword: game design document template | intent: informational
- Secondary keyword: GDD example
- Pillar: atlas-game-design-docs | Cluster: game-design-document-template
- Competitors to beat:
  - https://documentationserviceslab.com/game-design-document-template/ | a download hub of genre PDFs that never explains which sections a small first game actually needs
  - https://artsybarrels.itch.io/simple-gdd-template | a short download page with almost no guidance on how to fill the template in
- Angle: a design document for a small solo game should be one page that a builder can work from in the same session, and most templates are written for studios pitching to publishers
- Distinct element: a one page template filled in for a tiny physics marble game, with each section marked keep, cut or later for a first project
- Outline:
  1. What is a game design document actually for?
  2. Which sections does a small first game need?
  3. What does a filled one page GDD look like?
  4. How do genre templates change the sections?
  5. When should the document change during the build?
  6. How do you turn the document into the first playable scene?
- FAQ:
  1. How long should a game design document be for an indie game?
  2. Do I need a GDD for a game jam?
  3. What is the difference between a GDD and a pitch document?
  4. Should a GDD include art and sound direction?
- Internal links: / (the studio, Game Design Doc panel)
- Call to action: open the studio and start a design doc from a genre template, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-002 | atlas-game-studio | export-threejs-game-single-html-file
- Title: How to Export a three.js Game as One HTML File That Runs Offline
- Primary keyword: export three.js game as single HTML file | intent: informational
- Secondary keyword: run three.js game from file without a server
- Pillar: atlas-browser-3d-game-maker | Cluster: export-html5-game
- Competitors to beat:
  - https://docs.awaken3d.dev/shipping/export-game | product documentation for one engine's own exporter, useless to anyone not using that engine
  - https://www.circuitry.dev/docs/pictures/outside-circuitry | written for one tool's own scene files, so its steps do not transfer to a hand built three.js project
- Angle: a single file build fails from disk for one reason, module and asset requests, and the fix is to inline the library sources and load them from blob URLs, which works for any three.js project
- Distinct element: a checklist of the five requests that break a file opened from disk, with the inline fix for each
- Outline:
  1. Why does a three.js game break when opened from a file?
  2. What has to be inside the HTML file?
  3. How do you inline three.js and a physics library?
  4. How do you embed models and textures?
  5. How big does the file get, and what keeps it small?
  6. How do you test the file before you share it?
- FAQ:
  1. Can a three.js game run without a web server?
  2. Do ES module imports work from file URLs?
  3. Can I put a glTF model inside the HTML file?
  4. Will the single file work on a phone?
- Internal links: / (the studio, Export), game-design-document-template
- Call to action: build a scene in the studio and press Export to download a playable HTML file, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-003 | atlas-game-studio | how-to-design-quests-for-a-game
- Title: How to Design Quests for a Game: A Decision Framework for Small Projects
- Primary keyword: how to design quests for a game | intent: informational
- Secondary keyword: quest structure types
- Pillar: atlas-game-design-docs | Cluster: quest-design
- Competitors to beat:
  - https://gamedesignskills.com/game-design/quest-design/ | long and broken up by newsletter sign up blocks, with the process buried under definitions
  - https://gamedesign.gg/articles/quest-design/ | thorough on theory for large role playing games but offers no way to size quests for a game with one or two levels
- Angle: in a small game every quest has to earn its place, so the right first question is which quests to cut, and a short decision framework answers it
- Distinct element: a decision tree that takes a quest idea and returns keep, merge or cut, applied to a worked list of six quest ideas
- Outline:
  1. What makes a quest different from a task?
  2. Which quest structures suit a small game?
  3. How do you decide which quest ideas to keep?
  4. How do you write the hook, objective and reward?
  5. How do you track quests while you build?
  6. How do you know a quest works in playtesting?
- FAQ:
  1. How many quests should a small game have?
  2. What is the difference between a main quest and a side quest?
  3. How do you avoid fetch quests?
  4. Should quests branch in a first game?
- Internal links: / (the studio, Quest Board), game-design-document-template
- Call to action: plan your quest list on the studio's Quest Board, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-004 | atlas-game-studio | cannon-es-physics-browser-game-tutorial
- Title: cannon-es Physics for a Browser Game: A Worked Marble Example
- Primary keyword: cannon-es physics game tutorial | intent: informational
- Secondary keyword: three.js cannon-es static body mass zero
- Pillar: atlas-browser-3d-game-maker | Cluster: browser-physics-games
- Competitors to beat:
  - https://supagamesai.com/learn/threejs-cannon-es-physics.html | code snippets with no complete playable scene to compare against
  - https://www.anupshinde.com/how-to-create-a-3d-game-in-javascript/ | a general three.js tutorial that gives physics one short section and no table of body settings
- Angle: most physics bugs in a small browser game come from three settings, mass, collider shape and the step loop, and a worked scene shows each one going wrong and being fixed
- Distinct element: a worked marble run scene with a table of each body, its mass, its collider and what breaks if the value is wrong
- Outline:
  1. What does cannon-es do that three.js does not?
  2. How do you set up a world and a step loop?
  3. Why does mass zero make a body static?
  4. How do you match colliders to meshes?
  5. How do you reset a scene when play stops?
  6. Which mistakes make objects fall through the floor?
- FAQ:
  1. Is cannon-es the same as cannon.js?
  2. Should I use cannon-es or Rapier?
  3. Why do my objects jitter?
  4. How fast should the physics step be?
- Internal links: / (the studio, Play mode), export-threejs-game-single-html-file
- Call to action: open the marble template in the studio and press Play, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-005 | astrology-pro | placidus-vs-whole-sign-houses
- Title: Placidus vs Whole Sign Houses: Why Your Planets Changed House
- Primary keyword: placidus vs whole sign | intent: comparison
- Secondary keyword: why did my planets change houses
- Pillar: astro-house-systems | Cluster: placidus-vs-whole-sign
- Competitors to beat:
  - https://bonniesorsby.com/whole-sign-vs-placidus/ | long and framed around which system you resonate with rather than showing how the boundaries are calculated
  - https://celestio.ai/blog/whole-sign-vs-placidus-houses | spreads across Koch and Porphyry before it answers the comparison the reader searched for
- Angle: the planets never move, only the house boundaries do, and a reader can predict exactly which planets will switch by looking at how far each sits from the start of its sign
- Distinct element: a worked chart shown in both systems side by side, with a table of each planet, its degree and its house under each system
- Outline:
  1. Why did my planets change houses when I switched apps?
  2. How does Whole Sign draw the houses?
  3. How does Placidus draw the houses?
  4. Which planets are most likely to switch?
  5. Where does Equal house fit between them?
  6. How do you choose one and stick with it?
- FAQ:
  1. Does the Ascendant change between house systems?
  2. Which house system do most modern astrologers use?
  3. Can I read both systems at once?
  4. Do house systems matter without a birth time?
- Internal links: / (the chart calculator, house system setting)
- Call to action: calculate your chart and switch the house setting between Placidus, Whole Sign and Equal, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-006 | astrology-pro | unknown-birth-time-natal-chart
- Title: Unknown Birth Time? What Your Natal Chart Can Still Tell You
- Primary keyword: unknown birth time natal chart | intent: informational
- Secondary keyword: noon chart
- Pillar: astro-natal-chart | Cluster: birth-time-and-time-zone
- Competitors to beat:
  - https://asternym.com/blog/what-if-you-dont-know-your-birth-time | short and turns into a pitch for its own product halfway through
  - https://tracyquinlan.com/do-you-need-a-birth-time-for-an-astrology-reading/ | written for booking a reading with one astrologer, with record finding advice for one country only
- Angle: a missing birth time removes the houses and the Ascendant but leaves most placements intact, and the Moon is the one body a reader has to check rather than assume
- Distinct element: a three column table of chart parts sorted into safe without a time, check the Moon, and lost without a time
- Outline:
  1. What does a birth time change in a chart?
  2. Which placements are safe without a time?
  3. How do you check whether your Moon sign is certain?
  4. What is a noon chart and when is it useful?
  5. What do you lose entirely?
  6. How can you find your birth time?
- FAQ:
  1. Can I know my rising sign without a birth time?
  2. Does a birth time ten minutes out matter?
  3. Is a noon chart accurate?
  4. Can I do compatibility without birth times?
- Internal links: / (the chart calculator), placidus-vs-whole-sign-houses
- Call to action: calculate a chart at noon and again at midnight to see which placements hold, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-007 | astrology-pro | birth-chart-time-zone-daylight-saving
- Title: Birth Chart Time Zones and Daylight Saving: A Pre Chart Checklist
- Primary keyword: birth chart time zone daylight saving | intent: informational
- Secondary keyword: born during daylight saving change hour
- Pillar: astro-natal-chart | Cluster: birth-time-and-time-zone
- Competitors to beat:
  - https://astrojelly.com/birth-chart-time-zone-daylight-saving/ | its instructions are written around its own calculator's fields
  - https://astrologist.com/learn/birth-charts/birth-time-time-zones-and-daylight-saving | short on the two clock change cases and gives no checklist a reader can run
- Angle: the birth certificate time is always the right input, and the errors come from software or people converting it before it is entered
- Distinct element: a pre chart checklist covering the clock time, the birthplace, the time zone database name, the repeated hour and the skipped hour
- Outline:
  1. Which time should you enter for a birth chart?
  2. Why does the birthplace matter more than your current location?
  3. What happens if you were born in the repeated hour?
  4. What happens if your birth time fell in the skipped hour?
  5. Why do older births need extra care?
  6. How do you check a chart came out right?
- FAQ:
  1. Should I convert my birth time to UTC first?
  2. Does daylight saving change my rising sign?
  3. What if my birth record gives no time zone?
  4. Why do two chart sites give different Ascendants?
- Internal links: / (the chart calculator, time zone field), unknown-birth-time-natal-chart
- Call to action: enter your recorded birth time with its IANA time zone and read the calculator's clock change warning, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-008 | astrology-pro | aspect-orbs-astrology
- Title: Aspect Orbs in Astrology: How Wide Is Too Wide, Aspect by Aspect
- Primary keyword: aspect orbs astrology | intent: informational
- Secondary keyword: trine square sextile orb
- Pillar: astro-aspects-and-placements | Cluster: aspect-orbs
- Competitors to beat:
  - https://www.astrology42.com/aspects/ | a long glossary of every aspect with orbs stated in passing rather than compared
  - https://kerykeion.net/content/learn-astrology/foundation-orbs | gives ranges without showing what a chart gains or loses when the orb is widened or narrowed
- Angle: orbs are a convention, not a measurement, so the useful question is how many aspects appear or disappear as the orb changes, and a reader can see that on their own chart
- Distinct element: a scorecard of one chart's aspects at tight, middle and wide orb settings, showing which aspects appear at each
- Outline:
  1. What is an orb in astrology?
  2. Why do traditions disagree on orb size?
  3. How wide are the usual orbs for each major aspect?
  4. What changes when the Sun or Moon is involved?
  5. How do tight and wide orbs change one chart?
  6. How do you pick orbs and stay consistent?
- FAQ:
  1. Is a wider orb a weaker aspect?
  2. Do orbs differ for transits and natal charts?
  3. What is an exact aspect?
  4. Can an aspect cross a sign boundary?
- Internal links: / (the chart calculator, orb settings), placidus-vs-whole-sign-houses
- Call to action: adjust the orb settings on your chart and watch the aspect lines change, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-009 | astrology-pro | placidus-high-latitude-houses
- Title: Why Placidus Houses Break Near the Poles, and What to Use Instead
- Primary keyword: placidus high latitude | intent: informational
- Secondary keyword: house system for births above the Arctic Circle
- Pillar: astro-house-systems | Cluster: high-latitude-houses
- Competitors to beat:
  - https://exactastrology.com/calculator/placidus/ | a calculator page that names the failure in one short section without showing which places are affected
  - https://hoshidou.com/en/docs/settings/house-system/ | an app settings page that lists every house system and gives the polar case only a few lines
- Angle: Placidus fails at high latitudes because part of the ecliptic never rises or sets, and an honest calculator should say so and show its fallback rather than print a cusp it could not compute
- Distinct element: a teardown of what three kinds of software do with a polar birth, with a decision table of which fallback system to choose
- Outline:
  1. Why does Placidus need every degree to rise and set?
  2. Where on Earth does it stop working?
  3. What do calculators do when it fails?
  4. Which fallback house systems work everywhere?
  5. How should a chart tell you a fallback was used?
  6. Which system should a polar birth use by choice?
- FAQ:
  1. Is Koch better than Placidus at high latitude?
  2. Does Whole Sign work at the poles?
  3. Why does my chart show strange house sizes in Scandinavia?
  4. Are intercepted signs the same problem?
- Internal links: / (the chart calculator, house system setting), placidus-vs-whole-sign-houses
- Call to action: calculate a chart for a far northern birthplace and read the calculator's fallback note, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-010 | iching-oracle | yarrow-stalks-vs-coins-i-ching
- Title: Yarrow Stalks vs Coins in the I Ching: What Actually Differs
- Primary keyword: yarrow stalk method vs coins | intent: comparison
- Secondary keyword: I Ching coin probabilities
- Pillar: iching-casting-methods | Cluster: coins-vs-yarrow
- Competitors to beat:
  - https://www.onlineclarity.co.uk/learn/ways-to-consult-the-i-ching/yarrow-or-coin/ | gives the odds as a bare table with no derivation and drifts into ritual preference
  - https://www.yarrow.life/guides/i-ching-coins-vs-yarrow-stalks | states the odds without deriving them and ends as a pitch for its own app
- Angle: the two methods change lines equally often and differ only in which lines change, and a reader can derive both odds tables in a few steps rather than take them on trust
- Distinct element: a side by side derivation of the coin and the yarrow odds, worked from the coin faces and from the counted stalks
- Outline:
  1. What do coins and yarrow stalks both produce?
  2. How are the coin odds worked out?
  3. How are the yarrow odds worked out?
  4. What is the same in both methods?
  5. What is different, and does it change a reading?
  6. Which method should you use?
- FAQ:
  1. Are yarrow stalks more accurate than coins?
  2. Is there a coin method with yarrow odds?
  3. Which method is older?
  4. Does an online cast use coin or yarrow odds?
- Internal links: / (the oracle, casting method choice)
- Call to action: cast once by coins and once by yarrow on the oracle and compare the line values, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-011 | iching-oracle | how-to-cast-i-ching-three-coins
- Title: How to Cast the I Ching With Three Coins, Step by Step
- Primary keyword: how to cast the I Ching with three coins | intent: informational
- Secondary keyword: old yin young yang 6 7 8 9
- Pillar: iching-casting-methods | Cluster: how-to-cast
- Competitors to beat:
  - https://castiching.com/articles/i-ching-coins | short, and the steps stop before showing how to find the hexagram number from the six lines
  - https://www.onlineclarity.co.uk/learn/beginners/casting-a-hexagram-with-3-coins/ | the steps are spread over a beginners course module, so the method cannot be followed from one page
- Angle: a cast is six tosses and one lookup, and most beginner mistakes come from building the hexagram top down or misreading which lines move
- Distinct element: a printable cast sheet with the toss table, the bottom up line order and the trigram lookup on one page
- Outline:
  1. What do you need to cast with three coins?
  2. How do you score each toss?
  3. Which way up do you build the hexagram?
  4. How do you find the hexagram number?
  5. What do you do with lines that move?
  6. How do you record a cast for later?
- FAQ:
  1. Does it matter which side is heads?
  2. Can I use any coins?
  3. What if a coin lands on its edge?
  4. Can I enter coins I tossed by hand into an online oracle?
- Internal links: / (the oracle, manual coin entry), yarrow-stalks-vs-coins-i-ching
- Call to action: toss three coins by hand and enter the six lines with the oracle's manual entry, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-012 | iching-oracle | how-to-read-changing-lines-i-ching
- Title: How to Read Changing Lines in the I Ching: Zhu Xi's Rules as a Decision Tree
- Primary keyword: how to read changing lines I Ching | intent: informational
- Secondary keyword: Zhu Xi rules
- Pillar: iching-casting-methods | Cluster: reading-changing-lines
- Competitors to beat:
  - https://www.hexagramguide.com/en/articles/how-to-read-changing-lines/ | very long and gives general reflection steps instead of a rule for which text to read
  - https://sixthrows.com/en/guides/changing-lines | short, with no FAQ and only two worked casts for seven cases
- Angle: the classical rule is a count, not an intuition, and laid out as a decision tree it tells the reader exactly which passage of Legge to read for any cast
- Distinct element: a decision tree from the number of moving lines to the exact text to read, with one worked cast for every branch
- Outline:
  1. What is a changing line?
  2. How do you form the second hexagram?
  3. Which text do you read for zero, one or two moving lines?
  4. How does the three line case work?
  5. Which text do you read for four, five or six?
  6. What do the extra texts of the first two hexagrams mean?
- FAQ:
  1. Do I read all the changing lines?
  2. Which line governs when two lines change?
  3. Are Zhu Xi's rules the only way to read a cast?
  4. What is the relating hexagram?
- Internal links: / (the oracle), how-to-cast-i-ching-three-coins, yarrow-stalks-vs-coins-i-ching
- Call to action: cast a hexagram and follow the decision tree to the passage the oracle shows, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-013 | iching-oracle | i-ching-hexagram-no-changing-lines
- Title: An I Ching Hexagram With No Changing Lines: How to Read It
- Primary keyword: I Ching hexagram no changing lines | intent: informational
- Secondary keyword: unchanging hexagram meaning
- Pillar: iching-hexagram-meanings | Cluster: unchanging-readings
- Competitors to beat:
  - https://www.yarrow.life/guides/no-changing-lines-meaning | misstates how often a cast with no moving lines occurs
  - https://uaya.org/learn/iching/using-the-oracle/recording-reading/decoding-the-structure/stable-hexagrams/ | buries the reading rule under general lists about what stability signifies
- Angle: a cast with no moving lines is ordinary rather than a failed cast, and the rule is simple: the judgment and the image of the one hexagram are the whole answer
- Distinct element: a worked reading of one unchanging cast in Legge's text, showing what to read, what to leave aside and why
- Outline:
  1. What does it mean when no lines change?
  2. How often does a cast have no moving lines?
  3. Which text do you read?
  4. Should you read the individual lines at all?
  5. What does a worked unchanging reading look like?
  6. Should you cast again?
- FAQ:
  1. Is a hexagram with no changing lines a bad sign?
  2. Is there a second hexagram when no lines change?
  3. Does the method of casting change how often this happens?
  4. Can I ask the same question again?
- Internal links: / (the oracle), how-to-read-changing-lines-i-ching, yarrow-stalks-vs-coins-i-ching
- Call to action: cast a hexagram and, if no lines move, read its judgment and image in Legge's text on the oracle, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

### E-014 | iching-oracle | legge-vs-wilhelm-i-ching
- Title: Legge vs Wilhelm: Which English I Ching Should You Read?
- Primary keyword: Legge vs Wilhelm I Ching | intent: comparison
- Secondary keyword: Legge I Ching translation online
- Pillar: iching-legge-source | Cluster: translation-comparison
- Competitors to beat:
  - https://www.biroco.com/yijing/survey.htm | a very long book survey where Legge gets one short dismissive paragraph and no side by side text
  - https://www.theosophical.org/publications/quest-magazine/what-is-the-i-ching | a general introduction that mentions the two translations only in passing
- Angle: Legge shows where the text is obscure and where meaning comes from commentary, Wilhelm resolves it for the reader, and seeing one hexagram in both makes the choice obvious for each kind of reader
- Distinct element: one hexagram's judgment and image set side by side in both translations, with notes on what each translator added or left out
- Outline:
  1. Who were Legge and Wilhelm?
  2. How did each one approach the text?
  3. What does one hexagram look like in both?
  4. Which is closer to the Chinese?
  5. Which is easier to use for a reading?
  6. Where can you read Legge's text free?
- FAQ:
  1. Is Legge's I Ching in the public domain?
  2. Why do Legge's translations use brackets?
  3. Which translation did Jung introduce?
  4. Are there newer translations worth reading?
- Internal links: / (the oracle, Sources and method), how-to-read-changing-lines-i-ching
- Call to action: read any hexagram in Legge's text on the oracle, on the home page
- Statistics: none
- Added: 2026-11-04 by seo-calendar-refill

## Source bank

Verified statistics only, one per line: `S-NNN | <figure> | <named source> | <URL> | read <YYYY-MM-DD>`. A figure enters only after its primary source was fetched in the same run.

## Do not cite

Sources never to be cited, one per line with the reason. Never removed by a routine.
