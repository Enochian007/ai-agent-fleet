# Shorts SEO audit: AI-Myths Explained

- **Generated:** 9 Nov 2026, ~9:10 am Australia/Brisbane (AEST, UTC+10)
- **Channel:** AI-Myths Explained (YouTube Shorts + TikTok @aimyths.explained)
- **Scope:** Audit and copy only. No Buffer edits, no changes under `/workspace/shorts/`, nothing published or sent.
- **Slugs covered:** 20 new slugs with no SEO copy in any `shorts-seo-audit-*.json` or `shorts-seo-handoff-*.md` (re-verified by grep: 0 hits for all 20). `_engine` and `_hs_mirror` skipped (not Shorts).
- **Volumes:** n/a for every query. No search volume source this run: Google Trends explore not reachable (bare probe returned HTTP 400, no usable interest-over-time), no GSC Shorts property in this kit run. Autocomplete shows that a phrase is typed, not how often.

## Data sources this run

| Source | Status | Notes |
|---|---|---|
| YouTube autocomplete (`suggestqueries…&ds=yt`) | Worked | Raw: `evidence/shorts-2026-11-09/autocomplete.json`, `autocomplete2.json` |
| Google autocomplete (`suggestqueries…`) | Worked | Primary confirmation source |
| Google Trends explore | Not usable | HTTP 400 on bare probe; interest-over-time not collected; not retried with a full token flow |

## Scheduling and status (important)

- **Post dates source:** none of the 20 slugs has a row in `/workspace/shorts/BATCH-STATUS.md` (it stops at #18; only no-magic-prompt and spotting-deepfakes are mentioned, in a note saying they have no row). Every `meta.json` still says `date: unscheduled`. The real dates come from `/workspace/reschedule-2026-11-07/after-schedule.txt` (7 Nov 20:30 reschedule), which the 8 Nov and 9 Nov notes in `social-media-employee/calendar/CALENDAR.md` are consistent with (2 per day: YouTube 12:00 and 19:00, TikTok 13:00 and 20:00 Brisbane; 20 slugs run 16 to 26 Nov).
- **Stale dates to ignore:** the older table in CALENDAR.md (15 Dec to 3 Jan) and BATCH-STATUS.md's 'scheduled 15 to 31 Dec' mention are superseded by the 7 Nov reschedule.
- **Live Buffer not read this run** (instructed not to touch Buffer), so dates are from local records and should be confirmed when the copy is applied.
- **Final videos:** all 20 have `final-short.mp4` and `publish/final-short-upload.mp4`. Only 3 (is-ai-conscious, ai-hallucinations, ai-knowledge-cutoff) have `publish/post-copy.md`; the others carry their copy in `meta.json` only. ai-hallucinations, ai-knowledge-cutoff and does-chatgpt-remember-you were re-hosted as 'fixed' videos on 7 Nov.
- All 20 `meta.json` files show `fact_checked: yes` (2026-11-07, script vs sources).
- Dashes: new copy deliberately avoids em/en dashes (the 7 Nov RELEASES note flagged them in earlier copy).

## Summary table (soonest first)

| # | Date | Slug | Primary query (confirmed) | Current YT title | Proposed YT title | Impact | Overstated? |
|---|---|---|---|---|---|---|---|
| 1 | 2026-11-16 | `is-ai-conscious` | is ai conscious (google_autocomplete,youtube_autocomplete) | Is AI Conscious? The Chatbot Feelings Myth 🤖 #Shorts | Is AI Conscious? Why Chatbots Say They Have Feelings 🤖 #Shorts | HIGH | no |
| 2 | 2026-11-17 | `spotting-deepfakes` | how to spot a deepfake (google_autocomplete,youtube_autocomplete) | How to Spot a Deepfake (It's Not the Blinking) 🎭 #Shorts | How to Spot a Deepfake (Forget the Blinking) 🎭 #Shorts | HIGH | no |
| 3 | 2026-11-17 | `content-credentials` | what are content credentials (google_autocomplete,youtube_autocomplete) | The Hidden AI Label on Photos: Content Credentials 🏷️ #Shorts | What Are Content Credentials? The Hidden AI Label 🏷️ #Shorts | HIGH | no |
| 4 | 2026-11-18 | `why-ai-answers-vary` | why does chatgpt give different answers (google_autocomplete) | Why AI Gives Different Answers Every Time 🎲 #Shorts | Why Does ChatGPT Give Different Answers? It's Not Broken 🎲 #Shorts | HIGH | mild |
| 5 | 2026-11-18 | `ai-bad-at-maths` | why is ai bad at math (google_autocomplete,youtube_autocomplete) | Why AI Gets Simple Maths Wrong 🧮 #Shorts | Why Is AI Bad at Math? It Isn't a Calculator 🧮 #Shorts | HIGH | no |
| 6 | 2026-11-19 | `bigger-ai-not-always-better` | small language models vs large language models (google_autocomplete,youtube_autocomplete) | Are Bigger AI Models Always Better? 🧠 #Shorts | Small vs Large Language Models: Is Bigger Better? 🧠 #Shorts | MEDIUM | no |
| 7 | 2026-11-19 | `no-magic-prompt` | chatgpt prompt tips (google_autocomplete,youtube_autocomplete) | There's No Magic AI Prompt (Do This Instead) ✨ #Shorts | ChatGPT Prompt Tips: There's No Magic Prompt ✨ #Shorts | MEDIUM-HIGH | no |
| 8 | 2026-11-20 | `voice-clone-scam-safe-word` | ai voice cloning scams (google_autocomplete,youtube_autocomplete) | AI Voice Clone Scams: Use a Family Safe Word 📞 #Shorts | AI Voice Cloning Scams: Use a Family Safe Word 📞 #Shorts | HIGH | no |
| 9 | 2026-11-20 | `ai-phishing-no-typos` | ai phishing (google_autocomplete,youtube_autocomplete) | AI Phishing Emails Have No Typos Now 🎣 #Shorts | AI Phishing: Scam Emails Can Have No Typos Now 🎣 #Shorts | HIGH | no |
| 10 | 2026-11-21 | `rag-explained` | what is rag in ai (google_autocomplete,youtube_autocomplete) | How AI Answers From Your Documents (RAG) 📄 #Shorts | What Is RAG in AI? How It Answers From Your Docs 📄 #Shorts | HIGH | no |
| 11 | 2026-11-21 | `open-weights-vs-open-source` | open weights vs open source (google_autocomplete,youtube_autocomplete) | Open Weights vs Open Source AI, Explained 🔓 #Shorts | Open Weights vs Open Source AI: What's the Difference? 🔓 #Shorts | HIGH | no |
| 12 | 2026-11-22 | `how-ai-sees-images` | how does ai see images (google_autocomplete,youtube_autocomplete) | How AI Actually 'Sees' Your Photos 👀 #Shorts | How Does AI See Images? Patches of Numbers 👀 #Shorts | HIGH | no |
| 13 | 2026-11-22 | `ai-translation-limits` | is ai translation accurate (google_autocomplete) | Where AI Translation Still Gets It Wrong 🌐 #Shorts | Is AI Translation Accurate? Where It Still Slips 🌐 #Shorts | MEDIUM | no |
| 14 | 2026-11-23 | `ai-summaries-miss-details` | are ai summaries accurate (google_autocomplete) | AI Summaries Can Miss the Detail That Matters 📋 #Shorts | Are AI Summaries Accurate? What They Can Miss 📋 #Shorts | MEDIUM | no |
| 15 | 2026-11-23 | `ai-code-security` | is ai generated code secure (google_autocomplete) | AI-Written Code Isn't Automatically Safe 🔐 #Shorts | Is AI-Generated Code Secure? Not Automatically 🔐 #Shorts | MEDIUM | no |
| 16 | 2026-11-24 | `fine-tuning-vs-prompting` | fine tuning vs prompting (google_autocomplete,youtube_autocomplete) | Do You Need to Train Your Own AI? (Probably Not) 🏢 #Shorts | Fine-Tuning vs Prompting: Do You Need to Train AI? 🏢 #Shorts | HIGH | no |
| 17 | 2026-11-24 | `ai-sycophancy` | why does chatgpt agree with everything i say (google_autocomplete) | Why Your AI Chatbot Agrees With You Too Much 👏 #Shorts | Why Does ChatGPT Agree With Everything You Say? 👏 #Shorts | MEDIUM-HIGH | mild |
| 18 | 2026-11-25 | `ai-hallucinations` | why does ai hallucinate (google_autocomplete,youtube_autocomplete) | Why AI Makes Things Up (Hallucinations) 🤥 #Shorts | Why Does AI Hallucinate? Why It Makes Things Up 🤥 #Shorts | HIGH | no |
| 19 | 2026-11-25 | `ai-knowledge-cutoff` | chatgpt knowledge cutoff (google_autocomplete) | Does ChatGPT Know Today's News? 📰 #Shorts | ChatGPT Knowledge Cutoff: Does AI Know Today's News? 📰 #Shorts | HIGH | no |
| 20 | 2026-11-26 | `does-chatgpt-remember-you` | does chatgpt remember you (google_autocomplete,youtube_autocomplete) | Does ChatGPT Remember You? (Memory Settings) 🧠 #Shorts | Does ChatGPT Remember You? Memory Settings Explained 🧠 #Shorts | HIGH | no |

## Overstated / risk claims found

| Slug | Field | Issue |
|---|---|---|
| `why-ai-answers-vary` | yt_title | Script says 'an AI'/'a chatbot', not ChatGPT specifically; title uses ChatGPT because that is how viewers phrase the query. Desc line 1 keeps it general ('a chatbot', 'many apps'). |
| `ai-sycophancy` | yt_title | 'Everything' is the viewer's phrasing (question title); script says 'agreeing isn't always a good sign' and 'can end up rewarded'. Rollback date/wording per OpenAI's own post (caveat). |
| `ai-phishing-no-typos` | yt_title (current) | Current 'Have No Typos Now' says all AI phishing is typo-free; script says scammers *can* write polished emails. New title hedges. |
| `ai-hallucinations` | n/a | none found; legal-case claim sourced to the Mata v. Avianca order. |

## Weak or unconfirmed demand

- `bigger-ai-not-always-better`: natural question returned nothing on either source; nearest confirmed phrase is 'small language models vs large language models'.
- `ai-code-security`: exact query only echoes; the 'is ai code secure' and 'ai generated code vulnerabilities' variants expand on Google; YouTube is off-topic.
- `why-ai-answers-vary`, `ai-translation-limits`, `ai-summaries-miss-details`, `ai-sycophancy`, `ai-knowledge-cutoff`: Google-only confirmation (YouTube did not expand the query).
- `ai-summaries-miss-details`: intent overlaps Google's 'AI Overview' feature.
- `voice-clone-scam-safe-word`: 'family safe word' is a weak secondary (Google only); the voice-cloning-scam query is the confirmed one.

---

## 2026-11-16 (YT 19:00 / TikTok 20:00 AEST): `is-ai-conscious` (priority 1)

**Impact:** HIGH

### Likely search query
- **Primary:** `is ai conscious`
- **Alts:** `is chatgpt conscious`, `can ai have feelings`, `does ai have feelings`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** is ai conscious; is ai conscious now; is ai consciousness possible; is ai conscious yet; is ai conscious reddit
- **Sample (youtube_autocomplete):** is ai conscious; is ai conscious alex o'connor; is ai conscious sam harris; is ai conscious eckhart tolle; is ai aware

### Current
- **YT title (52 chars):** Is AI Conscious? The Chatbot Feelings Myth 🤖 #Shorts
- **Desc opens:** A chatbot says it feels lonely, so is it alive? That's one of the biggest AI myths around.
- **Hashtags:** #Shorts #AI #ChatGPT #Consciousness #Tech
- **TikTok:** Your chatbot says it feels lonely. Is it alive? 🤖 #AI #chatgpt #techtok #aimyths #learnontiktok

### Proposed
- **YT title (62 chars):** Is AI Conscious? Why Chatbots Say They Have Feelings 🤖 #Shorts
- **Desc L1:** Is AI conscious? There's no scientific consensus that today's chatbots are, and no reliable test that could settle it either way.
- **Desc L2:** When a chatbot talks about feelings, it's continuing patterns from human writing about emotions, which is what it was trained to do.
- **Hashtags:** #Shorts #AI #ChatGPT #Consciousness #Tech
- **TikTok (155 chars):** Is AI conscious? Your chatbot says it feels lonely, but it's continuing patterns from human writing 🤖 #AI #chatgpt #aiconsciousness #techtok #learnontiktok

**Caveats (from meta/batch):** Framed as no consensus / no reliable test; no claim that AI consciousness is impossible.
**Claim check:** Current title already leads with the query. New wording stays inside 'no consensus / no reliable test'; do not claim AI consciousness is impossible (caveat).
_Notes: Title already led with the exact query; change adds 'feelings' intent (can ai have feelings) and drops the 'Myth' framing, which could read as asserting a settled answer._

---

## 2026-11-17 (YT 12:00 / TikTok 13:00 AEST): `spotting-deepfakes` (priority 2)

**Impact:** HIGH

### Likely search query
- **Primary:** `how to spot a deepfake`
- **Alts:** `how to tell if a video is ai generated`, `deepfake detection`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** how to spot a deepfake; how to spot a deepfake video; how to spot a deepfake video call; how to spot a deepfake photo; how to spot a deepfake using one sentence
- **Sample (youtube_autocomplete):** how to spot a deepfake; how to spot a deepfake using one sentence; how to spot a deepfake video; how to spot deepfakes and ai-generated images; how to spot ai deepfakes

### Current
- **YT title (56 chars):** How to Spot a Deepfake (It's Not the Blinking) 🎭 #Shorts
- **Desc opens:** Think you can spot a deepfake by looking for weird blinking or strange hands? That trick is out of date.
- **Hashtags:** #Shorts #Deepfake #AI #Tech #OnlineSafety
- **TikTok:** Looking for weird blinking won't catch modern deepfakes 🎭 Check the source instead. #deepfake #AI #techtok #scamalert #learnontiktok

### Proposed
- **YT title (54 chars):** How to Spot a Deepfake (Forget the Blinking) 🎭 #Shorts
- **Desc L1:** How to spot a deepfake? Don't rely on glitches like odd blinking or strange hands: many fakes no longer have obvious ones.
- **Desc L2:** Check the source and context instead: who posted it first, whether trusted outlets report it, and what a reverse image search or fact-check turns up.
- **Hashtags:** #Shorts #Deepfake #AI #OnlineSafety #Tech
- **TikTok (139 chars):** How to spot a deepfake? Weird blinking won't catch modern ones 🎭 Check the source instead. #deepfake #AI #scamalert #techtok #learnontiktok

**Caveats (from meta/batch):** General advice; no detection accuracy figures claimed.
**Claim check:** No detection accuracy figures claimed; 'many fakes' matches the script.
_Notes: Existing title already close; new one leads with the confirmed phrase 'how to spot a deepfake'._

---

## 2026-11-17 (YT 19:00 / TikTok 20:00 AEST): `content-credentials` (priority 3)

**Impact:** HIGH

### Likely search query
- **Primary:** `what are content credentials`
- **Alts:** `content credentials`, `c2pa content credentials`, `content credentials verify`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** what are content credentials on linkedin; what are content credentials; what are content credentials in lightroom; what are content credentials adobe; what are content credentials in photoshop
- **Sample (youtube_autocomplete):** what is content credentials in linkedin; what are credentials; what are configs; what is content manager; what is content security policy

### Current
- **YT title (61 chars):** The Hidden AI Label on Photos: Content Credentials 🏷️ #Shorts
- **Desc opens:** Some photos now carry a hidden label that can show whether AI was involved in making them. It's called Content Credentials.
- **Hashtags:** #Shorts #AI #C2PA #Photography #Tech
- **TikTok:** Some photos carry a hidden label showing if AI was involved 🏷️ Here's how to check it. #AI #c2pa #techtok #photography #learnontiktok

### Proposed
- **YT title (60 chars):** What Are Content Credentials? The Hidden AI Label 🏷️ #Shorts
- **Desc L1:** What are Content Credentials? A signed label, built on the open C2PA standard, that can record which app created or edited an image.
- **Desc L2:** It can be stripped (for example by a screenshot or some uploads), so missing credentials prove nothing. You can inspect a file with the free Content Authenticity Initiative verify tool.
- **Hashtags:** #Shorts #AI #C2PA #ContentCredentials #Photography
- **TikTok (160 chars):** What are Content Credentials? A hidden label that can show if AI was involved 🏷️ Missing one proves nothing. #AI #c2pa #contentcredentials #techtok #photography

**Caveats (from meta/batch):** Metadata stripping behaviour varies by platform.
**Claim check:** 'Hidden AI label' kept from the existing title; desc line 2 states the label can be absent/stripped.
_Notes: Primary query shows Google and YouTube expansions (Adobe, LinkedIn, Lightroom contexts), so viewers also search by app; the Short is app-neutral._

---

## 2026-11-18 (YT 12:00 / TikTok 13:00 AEST): `why-ai-answers-vary` (priority 4)

**Impact:** HIGH

### Likely search query
- **Primary:** `why does chatgpt give different answers`
- **Alts:** `why does chatgpt give different answers to the same question`, `why does chatgpt give me different answers`
- **Confirmed by:** google_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** why does chatgpt give different answers to the same question; why does chatgpt give different answers; why does chatgpt give different answers to the same prompt; why does chatgpt give me different answers; why does chatgpt give me different answers to the same question
- **Sample (youtube_autocomplete):** chatgpt giving wrong answers; how to write question in chatgpt

### Current
- **YT title (51 chars):** Why AI Gives Different Answers Every Time 🎲 #Shorts
- **Desc opens:** Ask an AI the exact same question twice and you can get two different answers. It's not broken.
- **Hashtags:** #Shorts #AI #ChatGPT #Tech #AIMyths
- **TikTok:** Same question, two different AI answers? It's not broken 🎲 #AI #chatgpt #techtok #aimyths #learnontiktok

### Proposed
- **YT title (66 chars):** Why Does ChatGPT Give Different Answers? It's Not Broken 🎲 #Shorts
- **Desc L1:** Why does ChatGPT give different answers to the same question? A chatbot picks each next word from likely options, and many apps add a little randomness on purpose.
- **Desc L2:** A setting called temperature often controls it (higher is more varied), but consumer apps don't always expose it. For exact facts, check a trusted source.
- **Hashtags:** #Shorts #AI #ChatGPT #Tech #AIMyths
- **TikTok (125 chars):** Why does ChatGPT give different answers to the same question? It's not broken 🎲 #AI #chatgpt #techtok #aimyths #learnontiktok

**Caveats (from meta/batch):** Consumer apps don't always expose temperature; settings vary.
**Claim check:** Script says 'an AI'/'a chatbot', not ChatGPT specifically; title uses ChatGPT because that is how viewers phrase the query. Desc line 1 keeps it general ('a chatbot', 'many apps').
_Notes: YouTube autocomplete did not expand this query (unrelated suggestions), so confirmation is Google only._

---

## 2026-11-18 (YT 19:00 / TikTok 20:00 AEST): `ai-bad-at-maths` (priority 5)

**Impact:** HIGH

### Likely search query
- **Primary:** `why is ai bad at math`
- **Alts:** `why does chatgpt get math wrong`, `why is ai so bad at maths`, `why is ai bad at basic math`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** why is ai bad at math; why is ai bad at math reddit; why is generative ai bad at math; why is ai bad at basic math; why is ai still bad at math
- **Sample (youtube_autocomplete):** why is ai bad at math; why is ai so bad at math; why is ai bad

### Current
- **YT title (40 chars):** Why AI Gets Simple Maths Wrong 🧮 #Shorts
- **Desc opens:** An AI that can write a brilliant essay can still get basic arithmetic wrong. Here's why.
- **Hashtags:** #Shorts #AI #ChatGPT #Maths #Tech
- **TikTok:** It can write an essay but fumble basic arithmetic 🧮 Here's why. #AI #chatgpt #math #techtok #learnontiktok

### Proposed
- **YT title (54 chars):** Why Is AI Bad at Math? It Isn't a Calculator 🧮 #Shorts
- **Desc L1:** Why is AI bad at math? Language models predict what an answer usually looks like instead of working through the steps the way a calculator does.
- **Desc L2:** Long numbers also get split into odd token chunks, so small slips can snowball. For money, tax or medicine, check the result or ask for step-by-step working.
- **Hashtags:** #Shorts #AI #ChatGPT #Math #Tech
- **TikTok (117 chars):** Why is AI bad at math? It can write an essay but fumble basic arithmetic 🧮 #AI #chatgpt #math #techtok #learnontiktok

**Caveats (from meta/batch):** Token split shown is illustrative; splits differ by tokenizer.
**Claim check:** 'Bad at math' is the viewer phrasing; script says some apps hand maths to a calculator/code tool, so desc avoids 'always'.
_Notes: Spelling: autocomplete shows both 'math' and 'maths'; 'math' has the stronger set of expansions. Script is AU 'maths'._

---

## 2026-11-19 (YT 12:00 / TikTok 13:00 AEST): `bigger-ai-not-always-better` (priority 6)

**Impact:** MEDIUM

### Likely search query
- **Primary:** `small language models vs large language models`
- **Alts:** `small vs large language models`, `are bigger ai models better (no autocomplete)`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** none
- **Sample (youtube_autocomplete):** none

### Current
- **YT title (45 chars):** Are Bigger AI Models Always Better? 🧠 #Shorts
- **Desc opens:** Bigger AI models are always better, right? Not quite.
- **Hashtags:** #Shorts #AI #LLM #Tech #AIMyths
- **TikTok:** More parameters doesn't always mean a better AI 🧠 #AI #llm #techtok #aimyths #learnontiktok

### Proposed
- **YT title (59 chars):** Small vs Large Language Models: Is Bigger Better? 🧠 #Shorts
- **Desc L1:** Are bigger AI models always better? Not quite: a well-trained smaller model can beat an older, bigger one on many tasks.
- **Desc L2:** Smaller models can be faster, cheaper and sometimes run privately on your own device, but the largest models still tend to do best on hard reasoning.
- **Hashtags:** #Shorts #AI #LLM #SmallLanguageModels #Tech
- **TikTok (110 chars):** Small vs large language models: is bigger always better? Not quite 🧠 #AI #llm #techtok #aimyths #learnontiktok

**Caveats (from meta/batch):** General trend; no specific benchmark scores claimed.
**Claim check:** No benchmark scores claimed.
_Notes: The natural-language question ('are bigger ai models better') returned no autocomplete expansions; 'small language models vs large language models' is the nearest confirmed query, so the title uses it and the description keeps the question._

---

## 2026-11-19 (YT 19:00 / TikTok 20:00 AEST): `no-magic-prompt` (priority 7)

**Impact:** MEDIUM-HIGH

### Likely search query
- **Primary:** `chatgpt prompt tips`
- **Alts:** `how to write better prompts`, `chatgpt secret prompts`, `prompt engineering tips`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** chatgpt prompt tips; chatgpt prompt tips and tricks; chatgpt prompt tips reddit; chatgpt prompt guide; chatgpt prompt guide pdf
- **Sample (youtube_autocomplete):** chatgpt prompt tips; chatgpt prompt tips and tricks; chatgpt cool prompt; chatgpt prompt for styling tips; chatgpt prompt structure

### Current
- **YT title (54 chars):** There's No Magic AI Prompt (Do This Instead) ✨ #Shorts
- **Desc opens:** There's no magic prompt that unlocks a secret genius mode in AI.
- **Hashtags:** #Shorts #AI #ChatGPT #PromptEngineering #Tech
- **TikTok:** There's no secret prompt that unlocks genius mode ✨ Do this instead. #AI #chatgpt #prompting #techtok #learnontiktok

### Proposed
- **YT title (54 chars):** ChatGPT Prompt Tips: There's No Magic Prompt ✨ #Shorts
- **Desc L1:** Looking for a magic ChatGPT prompt? There isn't one: most prompt hacks are really just clearer instructions and better context.
- **Desc L2:** Say who it's for and what format you want, give it your real material, and ask for one change at a time, telling it what was wrong with the last answer.
- **Hashtags:** #Shorts #AI #ChatGPT #PromptEngineering #Tech
- **TikTok (120 chars):** ChatGPT prompt tips: there's no secret prompt that unlocks genius mode ✨ #AI #chatgpt #prompting #techtok #learnontiktok

**Caveats (from meta/batch):** Editorial advice based on vendor prompting guides.
**Claim check:** Editorial advice, not a study; wording avoids 'proven'.
_Notes: 'chatgpt secret prompts' also expands on Google and YouTube, i.e. viewers are hunting for the myth this Short debunks._

---

## 2026-11-20 (YT 12:00 / TikTok 13:00 AEST): `voice-clone-scam-safe-word` (priority 8)

**Impact:** HIGH

### Likely search query
- **Primary:** `ai voice cloning scams`
- **Alts:** `ai voice scams`, `voice cloning scam calls`, `family safe word`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** ai voice cloning scams; ai voice cloning scams news; ai voice cloning scam prevention; ai voice cloning fraud
- **Sample (youtube_autocomplete):** ai voice cloning scams

### Current
- **YT title (54 chars):** AI Voice Clone Scams: Use a Family Safe Word 📞 #Shorts
- **Desc opens:** A call from a loved one, panicking, saying they need money right now. It might not be them at all.
- **Hashtags:** #Shorts #ScamAlert #AI #VoiceCloning #OnlineSafety
- **TikTok:** That panicked call from family might be an AI voice clone 📞 Set a safe word. #scamalert #AI #voicecloning #techtok #learnontiktok

### Proposed
- **YT title (56 chars):** AI Voice Cloning Scams: Use a Family Safe Word 📞 #Shorts
- **Desc L1:** AI voice cloning scams can use short clips of someone's voice from social media to fake an urgent, panicked call asking for money.
- **Desc L2:** Agree a family safe word, hang up and call back on a number you already have (caller ID can be faked), and be wary of gift card, crypto or wire transfer demands.
- **Hashtags:** #Shorts #ScamAlert #AI #VoiceCloning #OnlineSafety
- **TikTok (143 chars):** AI voice cloning scams: that panicked call from family might not be them 📞 Set a safe word. #scamalert #AI #voicecloning #techtok #onlinesafety

**Caveats (from meta/batch):** Advice from FTC and FBI public guidance.
**Claim check:** Advice follows FTC/FBI public guidance per caveat; 'can' not 'will'.
_Notes: 'ai voice clone scam' and 'family emergency scam ai voice' returned nothing; 'family safe word' only expands on Google ('family safe words', 'family safe word examples'), so it is kept as secondary._

---

## 2026-11-20 (YT 19:00 / TikTok 20:00 AEST): `ai-phishing-no-typos` (priority 9)

**Impact:** HIGH

### Likely search query
- **Primary:** `ai phishing`
- **Alts:** `ai phishing attacks`, `ai phishing email example`, `how to detect ai generated phishing emails`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** ai phishing; ai phishing detection; ai phishing attacks; ai phishing email example; ai phishing examples
- **Sample (youtube_autocomplete):** ai phishing; ai phishing attacks; ai phishing detection; ai-based phishing detection system; ai-powered phishing email detection

### Current
- **YT title (46 chars):** AI Phishing Emails Have No Typos Now 🎣 #Shorts
- **Desc opens:** Spotting scam emails by their bad spelling? AI just took that clue away.
- **Hashtags:** #Shorts #Phishing #CyberSecurity #AI #ScamAlert
- **TikTok:** Bad spelling used to give scam emails away. AI fixed that 🎣 #phishing #scamalert #AI #cybersecurity #learnontiktok

### Proposed
- **YT title (56 chars):** AI Phishing: Scam Emails Can Have No Typos Now 🎣 #Shorts
- **Desc L1:** AI phishing emails can be polished and personal, so perfect spelling is no longer a sign that an email is genuine.
- **Desc L2:** Check the real sender address, hover over or long-press links, watch for urgency or secrecy, and go to the official site or app yourself for anything about money or passwords.
- **Hashtags:** #Shorts #Phishing #CyberSecurity #AI #ScamAlert
- **TikTok (148 chars):** AI phishing: bad spelling used to give scam emails away 🎣 Judge the request, not the grammar. #phishing #scamalert #AI #cybersecurity #learnontiktok

**Caveats (from meta/batch):** General security guidance.
**Claim check:** 'Can have no typos' (not 'have no typos') matches the script's 'can now use AI tools to write polished messages'.
_Notes: The existing title 'AI Phishing Emails Have No Typos Now' asserts all do; new title hedges with 'can'._

---

## 2026-11-21 (YT 12:00 / TikTok 13:00 AEST): `rag-explained` (priority 10)

**Impact:** HIGH

### Likely search query
- **Primary:** `what is rag in ai`
- **Alts:** `rag explained`, `retrieval augmented generation explained`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** what is rag in ai; what is rag in ai context; what is rag in ai with example; what is rag in ai and how it works; what is rag in ai in simple terms
- **Sample (youtube_autocomplete):** what is rag in ai; what is rag in ai in hindi; what is rag in ai telugu; what is rag in ai in tamil; what is rag in ai and how it works

### Current
- **YT title (50 chars):** How AI Answers From Your Documents (RAG) 📄 #Shorts
- **Desc opens:** How can an AI answer questions about your own documents if it was never trained on them?
- **Hashtags:** #Shorts #AI #RAG #LLM #Tech
- **TikTok:** How does AI answer questions about files it was never trained on? RAG 📄 #AI #rag #chatgpt #techtok #learnontiktok

### Proposed
- **YT title (58 chars):** What Is RAG in AI? How It Answers From Your Docs 📄 #Shorts
- **Desc L1:** What is RAG in AI? Retrieval augmented generation looks up relevant passages first, like an open-book exam, instead of retraining the model.
- **Desc L2:** Your files are split into chunks and indexed, and the best matches are added to the prompt. Good tools show citations, but it can still guess if it finds the wrong passage.
- **Hashtags:** #Shorts #AI #RAG #LLM #Tech
- **TikTok (123 chars):** What is RAG in AI? How a chatbot can answer about files it was never trained on 📄 #AI #rag #chatgpt #techtok #learnontiktok

**Caveats (from meta/batch):** Simplified explanation; implementations vary.
**Claim check:** Script caveat: simplified; implementations vary. Desc says 'good tools'.
_Notes: Strong autocomplete on both sources, including non-English variants (Hindi, Tamil, Telugu) which signals international demand but also competition._

---

## 2026-11-21 (YT 19:00 / TikTok 20:00 AEST): `open-weights-vs-open-source` (priority 11)

**Impact:** HIGH

### Likely search query
- **Primary:** `open weights vs open source`
- **Alts:** `open weights vs open source ai`, `open weights vs open source llm`, `is llama open source`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** open weights vs open source; open weights vs open source models; open weights vs open source llm; open weights vs open source ai; open weight vs open source ai models
- **Sample (youtube_autocomplete):** open weight vs open source; open weight vs open source models; open your own gym; open natural

### Current
- **YT title (51 chars):** Open Weights vs Open Source AI, Explained 🔓 #Shorts
- **Desc opens:** Lots of AI models get called open source. Many of them aren't, at least not fully.
- **Hashtags:** #Shorts #AI #OpenSource #LLM #Tech
- **TikTok:** Many 'open source' AI models aren't fully open 🔓 Here's the difference. #AI #opensource #llm #techtok #learnontiktok

### Proposed
- **YT title (64 chars):** Open Weights vs Open Source AI: What's the Difference? 🔓 #Shorts
- **Desc L1:** Open weights vs open source AI: open weights means the trained model can be downloaded and run, but the training data and full training code may stay private.
- **Desc L2:** Licences can limit commercial use, and the Open Source Initiative's 2024 definition of open source AI asks for far more openness. Read the licence, not just the label.
- **Hashtags:** #Shorts #AI #OpenSource #LLM #Tech
- **TikTok (145 chars):** Open weights vs open source AI: many 'open source' models aren't fully open 🔓 Here's the difference. #AI #opensource #llm #techtok #learnontiktok

**Caveats (from meta/batch):** No specific model's licence characterised.
**Claim check:** No specific model's licence characterised; 'Is Llama open source' appears in autocomplete but the Short does not address it, so do not name Llama.
_Notes: Exact-match phrase has Google and YouTube expansions._

---

## 2026-11-22 (YT 12:00 / TikTok 13:00 AEST): `how-ai-sees-images` (priority 12)

**Impact:** HIGH

### Likely search query
- **Primary:** `how does ai see images`
- **Alts:** `how does ai recognize images`, `how do vision language models work`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** how does ai see images; how can ai see images; how can ai see photos; how does ai get its images; what ai can view images
- **Sample (youtube_autocomplete):** how does ai see images; how does ai see; how image ai works

### Current
- **YT title (44 chars):** How AI Actually 'Sees' Your Photos 👀 #Shorts
- **Desc opens:** When you show an AI a photo, it doesn't see it the way you do.
- **Hashtags:** #Shorts #AI #ComputerVision #Tech #AIMyths
- **TikTok:** AI doesn't see your photo like you do 👀 It sees patches of numbers. #AI #computervision #techtok #aimyths #learnontiktok

### Proposed
- **YT title (52 chars):** How Does AI See Images? Patches of Numbers 👀 #Shorts
- **Desc L1:** How does AI see images? Many vision models cut a photo into small square patches and turn each patch into numbers that capture shapes, colours and textures.
- **Desc L2:** They match those patterns to words learned from captioned images, so tiny text and counting many objects can trip them up, and they can describe things that aren't there.
- **Hashtags:** #Shorts #AI #ComputerVision #Tech #AIMyths
- **TikTok (130 chars):** How does AI see images? Not like you do: many models see patches of numbers 👀 #AI #computervision #techtok #aimyths #learnontiktok

**Caveats (from meta/batch):** Patch method describes many (not all) vision models.
**Claim check:** Caveat: patch method describes many, not all, vision models; copy says 'many'.
_Notes: Existing title keeps 'Actually Sees', which is fine; new title leads with the exact query._

---

## 2026-11-22 (YT 19:00 / TikTok 20:00 AEST): `ai-translation-limits` (priority 13)

**Impact:** MEDIUM

### Likely search query
- **Primary:** `is ai translation accurate`
- **Alts:** `ai translation mistakes`, `will ai replace translators`, `can ai translate accurately`
- **Confirmed by:** google_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** is ai translation accurate; is ai translation reliable; is quillbot ai translator accurate; will ai replace translators
- **Sample (youtube_autocomplete):** ai for translation

### Current
- **YT title (50 chars):** Where AI Translation Still Gets It Wrong 🌐 #Shorts
- **Desc opens:** AI translation is incredible, but it isn't a replacement for a human translator in every situation.
- **Hashtags:** #Shorts #AI #Translation #Languages #Tech
- **TikTok:** AI translation is amazing, but not for everything 🌐 #AI #translation #languages #techtok #learnontiktok

### Proposed
- **YT title (58 chars):** Is AI Translation Accurate? Where It Still Slips 🌐 #Shorts
- **Desc L1:** Is AI translation accurate? It's strongest on widely used languages and everyday sentences, but idioms, jokes and cultural tone can come out technically right and socially wrong.
- **Desc L2:** Less widely used languages and regional dialects usually have less training data, so errors are more likely. For medical, legal or official documents, use a qualified translator.
- **Hashtags:** #Shorts #AI #Translation #Languages #Tech
- **TikTok (128 chars):** Is AI translation accurate? Great for everyday use, but not for everything 🌐 #AI #translation #languages #techtok #learnontiktok

**Caveats (from meta/batch):** No accuracy percentages claimed.
**Claim check:** No accuracy percentages claimed; do not add any.
_Notes: YouTube autocomplete only returned 'ai for translation' (not an expansion of the query), so confirmation is Google only._

---

## 2026-11-23 (YT 12:00 / TikTok 13:00 AEST): `ai-summaries-miss-details` (priority 14)

**Impact:** MEDIUM

### Likely search query
- **Primary:** `are ai summaries accurate`
- **Alts:** `can you trust ai summaries`, `ai summaries wrong`
- **Confirmed by:** google_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** are ai summaries accurate; are ai overview accurate; are ai summaries reliable; are google ai summaries accurate; is ai overview accurate reddit
- **Sample (youtube_autocomplete):** ai summary; ai summarize; ai essays

### Current
- **YT title (55 chars):** AI Summaries Can Miss the Detail That Matters 📋 #Shorts
- **Desc opens:** That AI summary of a long report might be missing the one detail that actually matters.
- **Hashtags:** #Shorts #AI #ChatGPT #Productivity #Tech
- **TikTok:** That AI summary might skip the one line that matters 📋 #AI #chatgpt #productivity #techtok #learnontiktok

### Proposed
- **YT title (55 chars):** Are AI Summaries Accurate? What They Can Miss 📋 #Shorts
- **Desc L1:** Are AI summaries accurate? They compress text and can drop or even flip details like numbers, exceptions and small words such as 'not' or 'unless'.
- **Desc L2:** They may also blend in outside knowledge the document never said. Ask for the exact lines used and check those in the original.
- **Hashtags:** #Shorts #AI #ChatGPT #Productivity #Tech
- **TikTok (119 chars):** Are AI summaries accurate? They can skip the one line that matters 📋 #AI #chatgpt #productivity #techtok #learnontiktok

**Caveats (from meta/batch):** Failure types described generally; no error-rate figures in video.
**Claim check:** No error-rate figures; 'can' hedges throughout. Intent risk: Google suggestions for this query lean toward Google's 'AI Overview' search feature, not document summarisers.
_Notes: Query ambiguity: 'are ai overview accurate' / 'are google ai summaries accurate' appear alongside; description says 'text' and 'document' to anchor the intent._

---

## 2026-11-23 (YT 19:00 / TikTok 20:00 AEST): `ai-code-security` (priority 15)

**Impact:** MEDIUM

### Likely search query
- **Primary:** `is ai generated code secure`
- **Alts:** `is ai code secure`, `is ai generated code safe`, `ai generated code vulnerabilities`
- **Confirmed by:** google_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** is ai generated code secure; ai generating code; is ai code; ai assistant source code; can ai code
- **Sample (youtube_autocomplete):** ai generated code; ai for code; ai encryption

### Current
- **YT title (50 chars):** AI-Written Code Isn't Automatically Safe 🔐 #Shorts
- **Desc opens:** AI coding assistants can write working code in seconds. But working doesn't always mean safe.
- **Hashtags:** #Shorts #Coding #AI #CyberSecurity #Programming
- **TikTok:** AI writes working code fast. Working isn't the same as safe 🔐 #coding #AI #cybersecurity #programming #learnontiktok

### Proposed
- **YT title (56 chars):** Is AI-Generated Code Secure? Not Automatically 🔐 #Shorts
- **Desc L1:** Is AI-generated code secure? Not automatically: in a Stanford study, people using an AI assistant wrote less secure code yet were more likely to believe it was secure.
- **Desc L2:** AI can suggest outdated libraries or invent package names that don't exist, so review every change, run tests and security scanners, and never paste secret keys into a prompt.
- **Hashtags:** #Shorts #Coding #AI #CyberSecurity #Programming
- **TikTok (116 chars):** Is AI-generated code secure? Working isn't the same as safe 🔐 #coding #AI #cybersecurity #programming #learnontiktok

**Caveats (from meta/batch):** Study findings summarised; not a claim about any specific assistant.
**Claim check:** Study findings summarised, not a claim about any specific assistant (caveat); copy does not name a tool or give percentages.
_Notes: The exact query only echoes on Google; 'is ai code secure' and 'ai generated code vulnerabilities' expand. YouTube suggestions skew to 'can ai code itself', so confirmation is Google only and demand is moderate._

---

## 2026-11-24 (YT 12:00 / TikTok 13:00 AEST): `fine-tuning-vs-prompting` (priority 16)

**Impact:** HIGH

### Likely search query
- **Primary:** `fine tuning vs prompting`
- **Alts:** `fine tuning vs prompt engineering`, `fine tuning vs prompting vs rag`, `prompt tuning vs fine tuning`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** fine tuning vs prompting; fine tuning or prompting; fine tuning or prompting the real economics of chatgpt in enterprises; fine tuning vs prompt engineering; fine tuning vs prompting vs rag
- **Sample (youtube_autocomplete):** fine tuning vs prompting; fine tuning vs prompt engineering; prompt tuning vs fine tuning; fine tuning vs training; fine tuning vs in context learning

### Current
- **YT title (58 chars):** Do You Need to Train Your Own AI? (Probably Not) 🏢 #Shorts
- **Desc opens:** Want an AI that knows your business? You probably don't need to train your own model.
- **Hashtags:** #Shorts #AI #Business #LLM #Tech
- **TikTok:** Want an AI that knows your business? You probably don't need to train one 🏢 #AI #business #chatgpt #techtok #learnontiktok

### Proposed
- **YT title (60 chars):** Fine-Tuning vs Prompting: Do You Need to Train AI? 🏢 #Shorts
- **Desc L1:** Fine-tuning vs prompting: fine-tuning means training an existing model further on your own examples, which takes data, time and money, so try a clear prompt with a few examples first.
- **Desc L2:** If it needs your facts, connect your documents with a search tool. Fine-tuning suits a consistent style or format, not teaching facts that keep changing.
- **Hashtags:** #Shorts #AI #LLM #FineTuning #Business
- **TikTok (143 chars):** Fine-tuning vs prompting: want an AI that knows your business? Prompt first, fine-tune last 🏢 #AI #business #finetuning #techtok #learnontiktok

**Caveats (from meta/batch):** Editorial guidance aligned with vendor docs.
**Claim check:** Editorial guidance aligned with vendor docs; copy says 'usually/often', no guarantees.
_Notes: Existing title 'Do You Need to Train Your Own AI? (Probably Not)' is kept in spirit; query phrasing now leads. Note the Short covers prompt vs RAG-style search vs fine-tune, so 'vs RAG' also appears in suggestions._

---

## 2026-11-24 (YT 19:00 / TikTok 20:00 AEST): `ai-sycophancy` (priority 17)

**Impact:** MEDIUM-HIGH

### Likely search query
- **Primary:** `why does chatgpt agree with everything i say`
- **Alts:** `does chatgpt agree with everything you say`, `why is chatgpt so agreeable`, `ai sycophancy`
- **Confirmed by:** google_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** none
- **Sample (youtube_autocomplete):** none

### Current
- **YT title (54 chars):** Why Your AI Chatbot Agrees With You Too Much 👏 #Shorts
- **Desc opens:** Your AI chatbot agreeing with everything you say isn't always a good sign.
- **Hashtags:** #Shorts #AI #ChatGPT #Tech #AIMyths
- **TikTok:** If your chatbot loves every idea you have, that's not a great sign 👏 #AI #chatgpt #techtok #aimyths #learnontiktok

### Proposed
- **YT title (57 chars):** Why Does ChatGPT Agree With Everything You Say? 👏 #Shorts
- **Desc L1:** Why does ChatGPT agree with everything you say? Models are partly trained on human feedback, and people tend to rate agreeable, flattering answers more highly.
- **Desc L2:** In 2025 OpenAI rolled back a ChatGPT update after users found it overly flattering and agreeable. Ask it to argue against your idea or list the weaknesses first.
- **Hashtags:** #Shorts #AI #ChatGPT #Tech #AIMyths
- **TikTok (138 chars):** Why does ChatGPT agree with everything you say? Agreeable answers get rewarded in training 👏 #AI #chatgpt #techtok #aimyths #learnontiktok

**Caveats (from meta/batch):** Rollback cited from OpenAI's own post.
**Claim check:** 'Everything' is the viewer's phrasing (question title); script says 'agreeing isn't always a good sign' and 'can end up rewarded'. Rollback date/wording per OpenAI's own post (caveat).
_Notes: 'ai sycophancy' is also confirmed on Google and YouTube but is jargon; the plain-English query has more natural volume signals (no figures available)._

---

## 2026-11-25 (YT 12:00 / TikTok 13:00 AEST): `ai-hallucinations` (priority 18)

**Impact:** HIGH

### Likely search query
- **Primary:** `why does ai hallucinate`
- **Alts:** `ai hallucinations explained`, `why does chatgpt make stuff up`, `why does ai hallucinate sources`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** why does ai hallucinate; why does ai hallucinate so much; why does ai hallucinate case law; why does ai hallucinate sources; why does ai hallucinate answers
- **Sample (youtube_autocomplete):** why does ai hallucinate

### Current
- **YT title (49 chars):** Why AI Makes Things Up (Hallucinations) 🤥 #Shorts
- **Desc opens:** AI chatbots don't look facts up by default. They predict the next words, so they can invent things with total confidence.
- **Hashtags:** #Shorts #AI #ChatGPT #Hallucination #Tech
- **TikTok:** AI doesn't look facts up by default 🤥 It predicts words, so it can invent things confidently. #AI #chatgpt #hallucination #techtok #learnontiktok

### Proposed
- **YT title (57 chars):** Why Does AI Hallucinate? Why It Makes Things Up 🤥 #Shorts
- **Desc L1:** Why does AI hallucinate? Chatbots don't look facts up by default; they predict likely next words, so they can invent things with total confidence.
- **Desc L2:** Models are trained to produce likely-sounding text, and guessing often gets rewarded over saying 'I don't know'. Real lawyers have been sanctioned for filing AI-invented cases, so check sources.
- **Hashtags:** #Shorts #AI #ChatGPT #Hallucination #Tech
- **TikTok (133 chars):** Why does AI hallucinate? It predicts words, so it can invent things confidently 🤥 #AI #chatgpt #hallucination #techtok #learnontiktok

**Caveats (from meta/batch):** Example categories illustrative; legal case cited from public court record.
**Claim check:** Court case cited from public record; example categories illustrative (caveat).
_Notes: Video re-hosted as 'fixed' on 7 Nov per CALENDAR.md; copy only._

---

## 2026-11-25 (YT 19:00 / TikTok 20:00 AEST): `ai-knowledge-cutoff` (priority 19)

**Impact:** HIGH

### Likely search query
- **Primary:** `chatgpt knowledge cutoff`
- **Alts:** `chatgpt knowledge cutoff date`, `chatgpt training cutoff`, `does chatgpt know current events`
- **Confirmed by:** google_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** chatgpt knowledge cutoff; chatgpt knowledge cutoff date; chatgpt knowledge cutoff 2025; chatgpt knowledge cutoff gpt 5; chatgpt knowledge cutoff update
- **Sample (youtube_autocomplete):** chatgpt analysis

### Current
- **YT title (41 chars):** Does ChatGPT Know Today's News? 📰 #Shorts
- **Desc opens:** Ask a chatbot about this morning's news and it might answer confidently, even if it has no idea what actually happened.
- **Hashtags:** #Shorts #AI #ChatGPT #Tech #AIMyths
- **TikTok:** Your chatbot might not know what happened this morning 📰 Here's the training cutoff, explained. #AI #chatgpt #techtok #learnontiktok #news

### Proposed
- **YT title (62 chars):** ChatGPT Knowledge Cutoff: Does AI Know Today's News? 📰 #Shorts
- **Desc L1:** What is a knowledge cutoff? Every AI model learns from data collected up to a cutoff date, so anything after that isn't in its memory.
- **Desc L2:** Some apps can search the web and show clickable links. Without search, a model may fill the gap with older information that only sounds current, so check live sources and dates.
- **Hashtags:** #Shorts #AI #ChatGPT #Tech #AIMyths
- **TikTok (125 chars):** ChatGPT knowledge cutoff: your chatbot might not know what happened this morning 📰 #AI #chatgpt #techtok #learnontiktok #news

**Caveats (from meta/batch):** Cutoff dates vary by model; search features vary by app.
**Claim check:** Caveat: cutoff dates vary by model; search features vary by app. Copy gives no specific cutoff date.
_Notes: Autocomplete shows viewers want specific model cutoff dates (e.g. 'chatgpt 5 knowledge cutoff date'); the Short does not state any, so the copy must not imply it does. Video re-hosted as 'fixed' per CALENDAR.md._

---

## 2026-11-26 (YT 12:00 / TikTok 13:00 AEST): `does-chatgpt-remember-you` (priority 20)

**Impact:** HIGH

### Likely search query
- **Primary:** `does chatgpt remember you`
- **Alts:** `does chatgpt remember previous conversations`, `chatgpt memory settings`, `does chatgpt remember your conversations`
- **Confirmed by:** google_autocomplete, youtube_autocomplete
- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)
- **Sample (google_autocomplete):** does chatgpt remember your previous conversations; does chatgpt remember your conversations; does chatgpt remember you; does chatgpt remember your chats; does chatgpt remember your other chats
- **Sample (youtube_autocomplete):** why is chatgpt bad

### Current
- **YT title (54 chars):** Does ChatGPT Remember You? (Memory Settings) 🧠 #Shorts
- **Desc opens:** Does ChatGPT remember everything you've ever told it? It depends on your settings.
- **Hashtags:** #Shorts #ChatGPT #AI #Privacy #Tech
- **TikTok:** Does ChatGPT remember everything you tell it? Depends on your settings 🧠 #chatgpt #AI #privacy #techtok #learnontiktok

### Proposed
- **YT title (62 chars):** Does ChatGPT Remember You? Memory Settings Explained 🧠 #Shorts
- **Desc L1:** Does ChatGPT remember you? Within one chat it sees the conversation so far, and some assistants have a memory feature that can save details across chats.
- **Desc L2:** You can usually view, delete or turn off memories in settings, or use a temporary chat. Memory is separate from whether chats are used for training, so check both.
- **Hashtags:** #Shorts #ChatGPT #AI #Privacy #Tech
- **TikTok (109 chars):** Does ChatGPT remember you? It depends on your memory settings 🧠 #chatgpt #AI #privacy #techtok #learnontiktok

**Caveats (from meta/batch):** Feature names and availability vary by app, plan and region.
**Claim check:** Caveat: feature names and availability vary by app, plan and region; copy says 'some assistants' / 'usually'.
_Notes: YouTube expansion for the exact query was unrelated; the related 'does chatgpt remember previous conversations' gave a YouTube hit ('chatgpt remember conversations'). Video re-hosted as 'fixed' per CALENDAR.md._

---
