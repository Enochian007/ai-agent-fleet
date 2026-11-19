# Work board

Tick a box when you have done it. Write anything you like under a card, indented.
Your own text is kept. The lines starting with a dash are rewritten each morning.

## All three sites

- [x] C-001 | Name the site this Employee publishes to: its home page URL, and the repository and branch if its source is on GitHub | due n/a | strategy/properties.md
    Reply with one line, the URL. If the business is not live yet, say so and the Employee waits rather than inventing one. Once a property exists: connect a read only Search Console and Analytics route, or sign in to both in the bot's browser, so the index sweep and rank review can run.
    2026-11-03: Dan chose all three sites in chat ("All"): Atlas Game Design Studio, AstrologyPro, I Ching Oracle. Recorded in strategy/properties.md by an operator session the same day.
- [x] C-002 | Create the eight seo- recurring tasks from schedule-commands.txt | due n/a | schedule-commands.txt
    Tick this once the tasks exist. The first scheduled fire, not this tick, proves they run: look for a runlog.jsonl line at the registered time from a run nobody started by hand.
    2026-11-03: all eight seo- jobs exist as Grok Bot routines on Brisbane time (state/seo-intake-and-map.json schedule_registered, verified 2026-11-02). Ticked by an operator session on Dan's word.
- [x] C-006 | Propose where articles would live on each of the three sites (a /guides or /learn route), as a plan for the member; nothing built or published | due n/a | drafts/c-006-article-routes-plan/plan.md
    The source folders are on the box without git, so any route is a Web Dev change the member approves first.
    2026-11-09: Dan decided in chat (card t104s819): REJECTED all three proposed article routes (Atlas /guides/<slug>.html, AstrologyPro /guides/<slug>, I Ching /learn/<slug>). Do not create Web Dev implementation cards for them and do not propose alternative routes or re-ask. Atlas waits for its rename before its first article. I Ching starts with hexagram pages when work resumes; this is NOT approval to build hexagram pages now.
- [ ] C-012 | Seed the answer map's buyer-question set for the three sites, from real user questions, and confirm the business facts answers would cite | due n/a | strategy/answer-map.md
    Source question id: none (no question set exists). Target URLs: the three home pages. Responsible party: the member supplies or approves the questions and audience; seo-intake-and-map writes the map. Acceptance check: seo-answer-visibility can sample at least one approved question per property next Thursday. Filed by seo-answer-visibility 2026-11-05; no questions invented.

## Atlas Game Design Studio

- [x] C-003 | Prepare a sitemap.xml and robots.txt for atlas-game-studio as a local change brief for Web Dev; nothing deployed | due n/a | drafts/c-003-atlas-crawl-basics/brief.md
    Home page also lacks a meta description and an h1 and carries about 75 words of editor controls.
    2026-11-04: applied and live. Dan approved in chat (t40u) that Web Dev apply this brief and redeploy; deployed as Vercel dpl_2BLqfUXTA3A3Ei4vce59tnjFc2vx and checked live the same day (robots.txt and sitemap.xml 200, sandbox pages send X-Robots-Tag noindex, home head tags and h1 present, /nexus/ head basics added). Record: /workspace/web-dev-employee/evidence/2026-11-04-c003/DEPLOY-RECORD.md. The verify card for seo-index-sweep stays open in board/inbox.jsonl.
- [x] C-007 | Confirm robots.txt, sitemap.xml and home page head tags are live on atlas-game-studio after the C-003 brief is applied | due n/a | drafts/c-003-atlas-crawl-basics/brief.md
    2026-11-06: closed after live curl check; robots and sitemap 200 (index/requests.jsonl has no line; live check, see drafts/c-003-atlas-crawl-basics/brief.md). Prior deploy record from 2026-11-04 stands.
    2026-11-06: live verify, robots.txt and sitemap.xml both 200.
- [ ] C-008 | Deepen the topic map for atlas-game-studio: the 2026-W45 refill could defend only 4 of a 30 entry block | due n/a | strategy/topic-map.md
    No rank evidence exists yet and no article route exists on the property, so a longer queue would age before it could be published.

## AstrologyPro

- [x] C-004 | Prepare a sitemap.xml and robots.txt for astrology-pro as a local change brief for Web Dev; nothing deployed | due n/a | drafts/c-004-astrology-crawl-basics/brief.md
    Home page has a meta description but no canonical or Open Graph tags.
    2026-11-06: applied and live. Dan approved in chat that Web Dev apply this brief and redeploy; deployed as Vercel dpl_2FqxMrMCKFrGvMpYDPJs6QHY3H6S and checked live the same day (robots.txt and sitemap.xml 200, home head carries canonical, Open Graph and JSON-LD). Record: /workspace/web-dev-employee/evidence/2026-11-06-c004/DEPLOY-RECORD.md. Re-verified by proactive pass 2026-11-06 ~11:30 Brisbane.
    2026-11-06: applied and live. Dan approved Web Dev apply + redeploy; dpl_2FqxMrMCKFrGvMpYDPJs6QHY3H6S. Record: /workspace/web-dev-employee/evidence/2026-11-06-c004/DEPLOY-RECORD.md.
- [ ] C-009 | Deepen the topic map for astrology-pro: the 2026-W45 refill could defend only 5 of a 30 entry block | due n/a | strategy/topic-map.md
    No rank evidence exists yet and no article route exists on the property, so a longer queue would age before it could be published.
- [x] C-011 | Confirm robots.txt, sitemap.xml and home page head tags are live on astrology-pro after the C-004 brief is applied | due n/a | drafts/c-004-astrology-crawl-basics/brief.md
    2026-11-06: closed after live curl/HTML check; robots and sitemap 200 with brief contents; head tags present.
    2026-11-06: live verify, robots.txt and sitemap.xml 200; home head has canonical, Open Graph and JSON-LD.

## I Ching Oracle

- [x] C-005 | Prepare a sitemap.xml and robots.txt for iching-oracle as a local change brief for Web Dev; nothing deployed | due n/a | drafts/c-005-iching-crawl-basics/brief.md
    The 64 hexagram texts are served only as JSON from /api/hexagrams/{number}; a crawlable page per hexagram is the largest single opening on this property. Home page lacks a meta description.
    2026-11-06: brief ready at drafts/c-005-iching-crawl-basics/brief.md. Live robots.txt and sitemap.xml still 404. Waiting on Dan to approve Web Dev apply + redeploy (same path as C-003 and C-004).
    2026-11-09: Dan HOLD on I Ching crawl fixes (answer to t103s810: 'Not yet, hold the I Ching crawl fixes'). C-005 brief is NOT applied; live robots.txt and sitemap.xml still 404. Do not re-ask for apply approval or assume the fixes are live until Dan lifts the hold.
    2026-11-06: brief ready at drafts/c-005-iching-crawl-basics/brief.md. Live robots.txt and sitemap.xml still 404. Waiting on apply approval (same path as Atlas and AstrologyPro).
- [ ] C-010 | Deepen the topic map for iching-oracle: the 2026-W45 refill could defend only 5 of a 30 entry block | due n/a | strategy/topic-map.md
    No rank evidence exists yet and no article route exists on the property, so a longer queue would age before it could be published.
- [ ] C-013 | Confirm robots.txt, sitemap.xml and home page head tags are live on iching-oracle after the C-005 brief is applied | due n/a | drafts/c-005-iching-crawl-basics/brief.md
    2026-11-09: Dan HOLD on I Ching crawl fixes (answer to t103s810: 'Not yet, hold the I Ching crawl fixes'). C-005 brief is NOT applied; live robots.txt and sitemap.xml still 404. Do not re-ask for apply approval or assume the fixes are live until Dan lifts the hold.

## Notes
