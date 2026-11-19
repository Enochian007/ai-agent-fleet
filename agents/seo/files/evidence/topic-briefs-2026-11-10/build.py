import json, re
D="2026-11-10"
AC="evidence/topic-briefs-2026-11-10/autocomplete-2026-11-10.json"
def q(query, src, note=""):
    return {"query":query,"confirmed_by":src,"note":note}
def f(claim,url,src_name):
    return {"claim":claim,"source":src_name,"url":url,"checked":D}

briefs=[
{
"rank":1,"slug":"chatgpt-temporary-chat-private","idea_no":1,
"working_title_9nov":"Does ChatGPT Use My Data? What Temporary Chat Does",
"myth":"Temporary Chat means nothing is kept and nobody can ever see it.",
"reality":"Temporary Chat stays out of your history, does not create memories and is not used for training, but OpenAI may keep a copy for up to 30 days for safety.",
"dup_check":"Distinct from does-chatgpt-remember-you (Memory feature, mentions temporary chat in one line) and hidden-cost-free-ai-tools (generic 'free apps use your data'). This one is only about what Temporary Chat does and does not do. Do not re-explain Memory.",
"target_query":q("chatgpt temporary chat","Google + YouTube","YouTube expansions: problem, settings, not working; Google: privacy, history"),
"related_queries":[
 q("is chatgpt temporary chat private","Google","Google also suggests 'really private', 'actually private'; YouTube returned nothing"),
 q("does chatgpt temporary chat save data","Google","Google expansion of 'does chatgpt temporary chat save'; YouTube only 'how to save chats in chatgpt'"),
 q("does chatgpt use my data for training","Google","YouTube returned nothing for 'does chatgpt use my data'"),
],
"query_strength":"strong (Google + YouTube on target; related are Google only)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "You turned on Temporary Chat, so it's gone forever, right? Not quite.",
 "ChatGPT's Temporary Chat isn't a shredder. Here's what it actually does.",
 "Temporary Chat hides your chat. It doesn't make it vanish instantly."
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"You turned on Temporary Chat, so it's gone forever, right? Not quite.","facts":[0,3]},
 {"beat":"Setup (4 to 10s)","line":"A temporary chat stays out of your chat history and won't create or update memories.","facts":[0]},
 {"beat":"First (10 to 18s)","line":"It isn't used to train OpenAI's models while it stays temporary.","facts":[1]},
 {"beat":"Second (18 to 26s)","line":"But OpenAI says it may keep a copy for up to 30 days for safety purposes.","facts":[3]},
 {"beat":"Third (26 to 35s)","line":"And if you use a GPT with actions, data sent to that third party follows their policy, which can mean longer. Save the chat, and it becomes a normal chat with your normal settings.","facts":[2,4]},
 {"beat":"Payoff/CTA (35 to 42s)","line":"Temporary means off the record for you, not instantly erased. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("A temporary chat stays out of chat history and does not create or update memories while it remains temporary.","https://help.openai.com/en/articles/8914046-temporary-chat-faq","OpenAI Help Center, Temporary chat in ChatGPT"),
 f("A temporary chat is not used to improve OpenAI models while it remains temporary, whether or not personalization is chosen.","https://help.openai.com/en/articles/8914046-temporary-chat-faq","OpenAI Help Center, Temporary chat in ChatGPT"),
 f("If you save a temporary chat it becomes a regular chat and follows your account's personalization and model-improvement settings.","https://help.openai.com/en/articles/8914046-temporary-chat-faq","OpenAI Help Center, Temporary chat in ChatGPT"),
 f("OpenAI may keep a copy of a temporary chat for up to 30 days for safety purposes.","https://help.openai.com/en/articles/8914046-temporary-chat-faq","OpenAI Help Center, Temporary chat in ChatGPT"),
 f("With GPTs that use actions, data sent to a third party is governed by the recipient's privacy policy and may be retained longer than 30 days.","https://help.openai.com/en/articles/8914046-temporary-chat-faq","OpenAI Help Center, Temporary chat in ChatGPT"),
 f("Personalized temporary chats can use existing memories and custom instructions; Unpersonalized ones do not. The choice is made before the first message.","https://help.openai.com/en/articles/8914046-temporary-chat-faq","OpenAI Help Center, Temporary chat in ChatGPT"),
 f("Free, Plus and Pro users can opt out of training via Settings > Data controls > Improve the model for everyone; thumbs up/down feedback can still let the whole associated conversation be used for training.","https://help.openai.com/en/articles/5722486-how-your-data-is-used-to-improve-model-performance","OpenAI Help Center, How your data is used to improve model performance"),
],
"avoid":[
 "Do not say 'deleted after 30 days'. The page says a copy 'may' be kept 'up to 30 days'. Use those words.",
 "Do not say Temporary Chat ignores your memories. Personalized mode can use existing memories.",
 "Do not claim humans read temporary chats; the source does not say that.",
 "Help page shows 'Updated: 9 days ago' on 10 Nov 2026. Re-read it on lock day; policy wording changes.",
 "Business, Enterprise and Edu have different rules; say 'on personal ChatGPT accounts' if scope is needed."
],
"yt_title":"Is ChatGPT Temporary Chat Private? Not Quite 🔒 #Shorts",
"yt_desc_line1":"Is ChatGPT Temporary Chat private? It stays out of your history, won't create memories and isn't used for training while temporary.",
"yt_desc_line2":"But OpenAI says it may keep a copy for up to 30 days for safety, and saving the chat makes it a regular chat under your normal settings.",
"yt_hashtags":["#Shorts","#ChatGPT","#AI","#Privacy","#Tech"],
"tt_caption":"Temporary Chat isn't a shredder 🔒 What ChatGPT keeps, and for how long #chatgpt #AI #privacy #techtok #learnontiktok",
"visuals":[
 "Generic chat window mock-up (no OpenAI logo) with a 'temporary' toggle; chat history sidebar that stays empty.",
 "Calendar counting up to 30 days with a padlocked file icon, labelled 'up to 30 days, safety'.",
 "Arrow from chat to a third-party box for the GPT actions beat.",
 "'Save' button turning the chat into a normal history entry.",
 "Text overlays quote the help page wording, not paraphrased absolutes."
],
"readiness":"ready","blocker":"none (re-read help page on lock day)"
},
{
"rank":2,"slug":"ai-fake-citations","idea_no":3,
"working_title_9nov":"ChatGPT Fake Citations: Why AI Invents Sources",
"myth":"If the AI gives a citation or a link, it looked it up and the source backs the claim.",
"reality":"Chatbots can invent references that look real, and even real cited links can be incomplete, outdated or not actually support the answer.",
"dup_check":"Distinct from ai-hallucinations (general made-up facts; already uses the Mata v. Avianca lawyer case). This brief is about citations as evidence: fabricated references vs real links that don't support the claim, and how to check one. Do not reuse the lawyers/court case example.",
"target_query":q("chatgpt fake citations","Google","Google expansions: reddit, fake references, fake quotes, gives fake citations; YouTube only 'chatgpt citation', 'chatgpt references'"),
"related_queries":[
 q("does chatgpt make up sources","Google","also 'still make up sources', 'make up fake sources'; YouTube nothing"),
 q("chatgpt fake references","Google","also 'giving fake references', 'generates fake references'; YouTube nothing"),
 q("are chatgpt citations accurate","Google","from 'chatgpt citations' expansions; YouTube nothing"),
 q("chatgpt citation","YouTube","YouTube echo for 'chatgpt citations' / 'chatgpt fake citations'"),
],
"query_strength":"medium (strong on Google, weak on YouTube)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "That citation ChatGPT gave you? It might not exist.",
 "A link at the end of an AI answer is not proof.",
 "AI can cite a real website that never said what it claims."
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"A citation at the end of an AI answer is not proof.","facts":[]},
 {"beat":"Setup (4 to 12s)","line":"Chatbots generate text, including text that looks exactly like a reference: real-sounding authors, journal, year.","facts":[0]},
 {"beat":"First (12 to 20s)","line":"In a 2023 study, many references from GPT-3.5 and GPT-4 were fabricated. Newer was better, but not perfect.","facts":[0]},
 {"beat":"Second (20 to 28s)","line":"With web search on, the link is usually real, but OpenAI itself says citations can be incomplete, outdated or incorrect.","facts":[1]},
 {"beat":"Third (28 to 36s)","line":"So open it, find the exact sentence, and check the date. If you can't find the claim on the page, it isn't sourced.","facts":[1,2]},
 {"beat":"Payoff/CTA (36 to 42s)","line":"A citation is a lead, not a verdict. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("Walters and Wilder (Scientific Reports, 7 Sep 2023): of citations in ChatGPT-generated literature reviews (texts generated April 2023), 55% of GPT-3.5 citations and 18% of GPT-4 citations were fabricated; GPT-4 was 'a major improvement' but 'problems remain'.","https://www.nature.com/articles/s41598-023-41032-5","Walters & Wilder 2023, Scientific Reports 13"),
 f("OpenAI: 'Search results and citations can be incomplete, outdated, or incorrect. Open a cited source to check that it supports the answer, review when it was published or updated, and use an authoritative source when accuracy matters.'","https://help.openai.com/en/articles/9237897-chatgpt-search","OpenAI Help Center, Searching the web with ChatGPT"),
 f("Perplexity: source labels describe a website, 'not the accuracy of any single article or claim', and reviewing original sources yourself 'remains the best way to build confidence in an answer'.","https://www.perplexity.ai/help-center/en/articles/20260806-understanding-source-labels","Perplexity Help Center, Understanding source labels (read via headless browser; plain fetch returned 403)"),
],
"avoid":[
 "If you quote 55% / 18%, say it was a 2023 study of GPT-3.5 and GPT-4 on literature-review prompts. Do not present it as today's rate or any current model's rate. Safer for VO: 'many' plus on-screen footnote.",
 "Do not reuse the lawyer/court sanctions example (already in ai-hallucinations).",
 "Do not say search-enabled chatbots 'never' invent sources or 'always' have real links. Say links are 'usually real' only as framing; the verified fact is OpenAI's own warning.",
 "No current per-model fabrication percentages; none verified this run."
],
"yt_title":"ChatGPT Fake Citations: Why a Link Isn't Proof 🔗 #Shorts",
"yt_desc_line1":"Does ChatGPT make up sources? It can: a 2023 study found many fabricated references from GPT-3.5 and GPT-4, though GPT-4 did better.",
"yt_desc_line2":"Even with web search, OpenAI says citations can be incomplete, outdated or incorrect, so open the source and find the exact claim.",
"yt_hashtags":["#Shorts","#ChatGPT","#AI","#FactCheck","#Tech"],
"tt_caption":"That citation ChatGPT gave you might not exist 🔗 Here's how to check #chatgpt #AI #factcheck #studytok #learnontiktok",
"visuals":[
 "Mock bibliography entry assembling itself word by word (fictional names, clearly marked 'example').",
 "Magnifier over a fictional journal page with a 'not found' stamp.",
 "Split screen: AI answer with a numbered citation vs the source page, highlighter finding (or not finding) the sentence.",
 "Checklist overlay: open it, find the sentence, check the date.",
 "No real author or journal names in fake-citation mock-ups."
],
"readiness":"ready","blocker":"none (keep the study numbers dated if used)"
},
{
"rank":3,"slug":"ai-water-use","idea_no":2,
"working_title_9nov":"Does AI Use a Lot of Water? What the Data Says",
"myth":"Every single chat drains a bottle of water (or, the opposite myth, AI uses basically no water).",
"reality":"Per-prompt company estimates are tiny (drops), but totals add up at scale, and estimates differ a lot depending on what they count and where the data centre is.",
"dup_check":"No existing slug on energy or water. Nearest is hidden-cost-free-ai-tools (money/data, not environment).",
"target_query":q("does ai use a lot of water","Google + YouTube","Google expansions: compared to other things, and energy, reddit; YouTube echo"),
"related_queries":[
 q("ai water usage","Google + YouTube","Google: compared to other industries, statistics, australia; YouTube: explained, meme, video"),
 q("how much water does chatgpt use","Google + YouTube","Google: per day, per question; YouTube echo"),
 q("does chatgpt use water","Google + YouTube","YouTube: 'is chatgpt using water', 'does chatgpt actually use water'"),
 q("ai data center water usage","Google + YouTube","YouTube: cooling, pollution"),
],
"query_strength":"strong (Google + YouTube on target and related)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "Does one AI chat really drink a whole bottle of water?",
 "AI and water: both sides of this myth are wrong.",
 "Your AI prompt uses water. How much depends on who's counting."
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"Does one AI chat really drink a whole bottle of water? Both sides of this myth get it wrong.","facts":[]},
 {"beat":"Setup (4 to 11s)","line":"Data centres can use water to keep cool, and more indirectly through the power stations that supply them.","facts":[0,3]},
 {"beat":"First (11 to 20s)","line":"Google estimates a typical Gemini text prompt uses about five drops. OpenAI's CEO says a fifteenth of a teaspoon.","facts":[0,1]},
 {"beat":"Second (20 to 28s)","line":"Researchers who also count power-station water got more: a 500 ml bottle per 10 to 50 GPT-3 responses.","facts":[2]},
 {"beat":"Third (28 to 36s)","line":"And scale matters: training GPT-3 alone was estimated at 700,000 litres evaporated on site.","facts":[2]},
 {"beat":"Payoff/CTA (36 to 43s)","line":"One prompt is tiny. Billions of them aren't. Ask what's being counted. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("Google (21 Aug 2025): median Gemini Apps text prompt estimated at 0.24 Wh, 0.03 gCO2e and 0.26 mL of water ('about five drops'), based on May 2025 data and 2024 fleetwide water usage effectiveness; Google notes the claims 'have not been verified by an independent third-party'.","https://cloud.google.com/blog/products/infrastructure/measuring-the-environmental-impact-of-ai-inference","Google Cloud Blog, Vahdat & Dean, Measuring the environmental impact of AI inference"),
 f("Sam Altman (OpenAI CEO), blog post 10 Jun 2025: the average ChatGPT query 'uses about 0.000085 gallons of water; roughly one fifteenth of a teaspoon' (and about 0.34 Wh).","https://blog.samaltman.com/the-gentle-singularity","Sam Altman, The Gentle Singularity"),
 f("Li et al., 'Making AI Less Thirsty' (arXiv 2304.03271 v5, Mar 2025, accepted by Communications of the ACM): training GPT-3 in Microsoft's US data centres can consume 5.4 million litres including 700,000 litres of scope-1 on-site water; GPT-3 needs a 500 ml bottle for roughly 10 to 50 medium-length responses depending on when and where deployed; global AI demand projected at 4.2 to 6.6 billion cubic metres of water withdrawal in 2027.","https://arxiv.org/abs/2304.03271","Li, Yang, Islam, Ren (arXiv / CACM)"),
 f("Google lists data centre water consumption for cooling as part of the footprint; Li et al. distinguish on-site (scope-1) from total water including electricity generation.","https://arxiv.org/pdf/2304.03271v5","Li et al. PDF v5, p.1"),
],
"avoid":[
 "Always attribute each figure to who made it and its date; never merge them into one 'AI uses X' number. They measure different things (Google: on-site, median Gemini text prompt, May 2025; Li et al.: GPT-3 era, includes off-site; Altman: no method stated in the post).",
 "Do not call Altman's figure an audited or official OpenAI disclosure; it is a CEO blog post.",
 "Do not say a 'bottle per chat'; Li et al. say a bottle per roughly 10 to 50 responses (GPT-3).",
 "No comparisons to other industries (golf, beef, Nestle etc.): none verified this run, even though autocomplete asks for them.",
 "The 2027 withdrawal figure is a projection; say 'projected' if used.",
 "Do not claim Australian data-centre figures (autocomplete 'ai water usage australia') without a separate source."
],
"yt_title":"Does AI Use a Lot of Water? Per Prompt vs at Scale 💧 #Shorts",
"yt_desc_line1":"Does AI use a lot of water? Per prompt, company estimates are tiny: Google says about 0.26 mL, roughly five drops, for a median Gemini text prompt.",
"yt_desc_line2":"But studies that count power-plant water find far more, and at billions of prompts plus training, the totals add up. Ask what each number counts.",
"yt_hashtags":["#Shorts","#AI","#ChatGPT","#Environment","#Tech"],
"tt_caption":"Does one AI chat drink a bottle of water? 💧 Both sides of this myth are wrong #AI #chatgpt #climate #techtok #learnontiktok",
"visuals":[
 "Eye-dropper releasing five drops next to a glass (per-prompt estimate), then a 500 ml bottle split across a stack of 10 to 50 chat bubbles.",
 "Stylised data-centre with cooling tower vapour; second layer showing a power station feeding it (off-site water).",
 "Counter ticking from one prompt to billions.",
 "Source cards on screen for each figure (Google 2025, Li et al., Altman blog 2025).",
 "No invented charts; any bar must use only the verified figures above."
],
"readiness":"ready","blocker":"none (attribute every figure; no industry comparisons)"
},
{
"rank":4,"slug":"perplexity-vs-google","idea_no":4,
"working_title_9nov":"Perplexity vs Google: Is AI Search Really Better?",
"myth":"AI answer engines like Perplexity have replaced search, so you can trust the answer without clicking.",
"reality":"Perplexity and Google AI Mode both search the web and show links; both say answers can be wrong and point you back to the sources.",
"dup_check":"No existing slug on AI search engines. rag-explained covers retrieval in general; keep this a consumer comparison, no RAG theory.",
"target_query":q("perplexity vs google","Google + YouTube","Google: ai, search, ai mode, gemini; YouTube: search, ai mode, gemini"),
"related_queries":[
 q("perplexity vs google ai mode","Google + YouTube","Google: reddit, comet; YouTube echo"),
 q("is perplexity better than google","Google","Google: search, gemini, ai mode; YouTube returned related only ('what is perplexity ai')"),
 q("google ai mode","Google + YouTube","YouTube: 'google ai mode vs gemini'"),
],
"query_strength":"strong (Google + YouTube)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "Perplexity or Google AI Mode: which one should you trust? Trick question.",
 "AI search didn't kill the blue link. It just hid it.",
 "Perplexity vs Google: the real difference isn't who's smarter."
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"Perplexity or Google's AI Mode: which one can you trust without clicking? Trick question.","facts":[]},
 {"beat":"Setup (4 to 11s)","line":"Both search the live web, then an AI writes a summary with links.","facts":[0,2]},
 {"beat":"First (11 to 19s)","line":"Perplexity puts numbered citations in every answer, so you can check each claim.","facts":[0]},
 {"beat":"Second (19 to 27s)","line":"Google's AI Mode splits your question into sub-searches and blends the results, and Google says it can misinterpret web content or miss context.","facts":[2,3]},
 {"beat":"Third (27 to 35s)","line":"Perplexity says its trusted-source labels rate a website, not a single claim. Both point you back to the source.","facts":[1]},
 {"beat":"Payoff/CTA (35 to 41s)","line":"Use the summary to find the page, then read the page. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("Perplexity: it searches the internet in real time and 'each answer includes numbered citations linking to the original sources'.","https://www.perplexity.ai/help-center/en/articles/10352895-how-does-perplexity-work","Perplexity Help Center, How does Perplexity work? (read via headless browser; plain fetch 403)"),
 f("Perplexity: source labels (Government, Academic, Trusted) rate the whole website, 'not the accuracy of any single article or claim'; reviewing original sources remains the best way to build confidence.","https://www.perplexity.ai/help-center/en/articles/20260806-understanding-source-labels","Perplexity Help Center, Understanding source labels"),
 f("Google: AI Mode uses a 'query fan-out' technique, dividing your question into subtopics and searching each simultaneously, then combining results with links.","https://support.google.com/websearch/answer/16011537","Google Search Help, AI Mode"),
 f("Google: 'AI Mode may misinterpret web content or miss context'; advice to check important info in more than one place and click the links.","https://support.google.com/websearch/answer/16011537","Google Search Help, AI Mode"),
],
"avoid":[
 "No accuracy, benchmark or 'X% better' claims (brief rule). No verdict on which is better.",
 "Do not name the underlying models (GPT-5, Claude, Gemini 4 Argon); they change and vary by plan.",
 "Don't claim Google AI Mode is available everywhere or free for all features; availability varies by country, language and plan.",
 "No logos; describe as 'Perplexity' and 'Google AI Mode' in text only."
],
"yt_title":"Perplexity vs Google AI Mode: Who Do You Trust? 🔍 #Shorts",
"yt_desc_line1":"Perplexity vs Google: both search the web and write an AI summary with links, so neither is a reason to stop clicking.",
"yt_desc_line2":"Perplexity adds numbered citations; Google's AI Mode fans your question out into sub-searches, and Google says it can misread pages.",
"yt_hashtags":["#Shorts","#AI","#Perplexity","#Google","#Tech"],
"tt_caption":"Perplexity or Google AI Mode: who do you trust? 🔍 Trick question #AI #perplexity #google #techtok #learnontiktok",
"visuals":[
 "Two generic answer cards side by side (no logos), each with small numbered link chips.",
 "Fan-out animation: one question splitting into several mini searches and merging back.",
 "Shield label hovering over a whole website vs a single highlighted sentence (label != claim).",
 "Final shot: cursor clicking through to a source page and highlighting the sentence."
],
"readiness":"ready","blocker":"none"
},
{
"rank":5,"slug":"gemini-vs-chatgpt","idea_no":8,
"working_title_9nov":"Gemini vs ChatGPT: Which AI Is Smarter?",
"myth":"One of them is simply the smarter AI, for everything.",
"reality":"Both offer overlapping features on free tiers (chat, image generation, Deep Research with limits); which is better depends on the task, your plan and which apps you already use.",
"dup_check":"Nearest is bigger-ai-not-always-better (model size) and ollama-vs-lm-studio (local tools). No existing chatbot-vs-chatbot slug.",
"target_query":q("gemini vs chatgpt","Google + YouTube","Google: vs claude, vs copilot, for image generation; YouTube: vs claude, vs grok, video"),
"related_queries":[
 q("gemini vs chatgpt which is better","Google + YouTube","Google: for image generation, studying, research, coding"),
 q("is gemini better than chatgpt","Google + YouTube","Google: reddit, for studying, for coding"),
 q("gemini vs chatgpt for studying","Google + YouTube","YouTube: 'chatgpt vs claude vs gemini for studying'"),
],
"query_strength":"strong (Google + YouTube), but highly saturated",
"volume":"n/a (Google Trends explore returned HTTP 429 this run; probe used this query)",
"hooks":[
 "Gemini or ChatGPT: which AI is smarter? Wrong question.",
 "Stop asking which AI is smartest. Ask this instead.",
 "Gemini vs ChatGPT: the answer depends on what you're doing."
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"Gemini or ChatGPT: which AI is smarter? Wrong question.","facts":[]},
 {"beat":"Setup (4 to 11s)","line":"Both have free plans that cover chat, image generation and a limited deep research mode.","facts":[0,1]},
 {"beat":"First (11 to 19s)","line":"The models change constantly, so a winner from a few months ago can already be out of date.","facts":[]},
 {"beat":"Second (19 to 27s)","line":"Your setup matters: Gemini plans bundle Google storage across Gmail, Drive and Photos; ChatGPT's plans scale up access to things like deep research and Codex.","facts":[1,0]},
 {"beat":"Third (27 to 36s)","line":"So test them on your real task: the same prompt, side by side, and judge the answer you'd actually use.","facts":[]},
 {"beat":"Payoff/CTA (36 to 41s)","line":"There's no smartest AI, just the best one for this job. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("ChatGPT pricing page (Australia view): Free plan lists text chats, limited image creation, limited deep research, limited memory and context, limited Codex access; paid tiers Go, Plus, Pro add more access.","https://chatgpt.com/pricing","OpenAI, ChatGPT Plans and Pricing (read via headless browser)"),
 f("Gemini subscriptions page (Australia view): free-of-charge plan lists image generation and editing, Deep Research, Gemini Live, Canvas, Gems and 15 GB storage across Gmail, Drive and Photos; paid tiers include Google AI Plus, Pro and Ultra.","https://gemini.google/subscriptions/","Google, Gemini subscriptions (read via headless browser)"),
],
"avoid":[
 "No benchmark scores, leaderboard ranks or accuracy percentages (brief rule).",
 "Do not name current model versions in VO (GPT-6, Gemini 4 Argon, Flash-Lite etc.); they will date the Short within weeks.",
 "Avoid prices in VO; they vary by region and change. If shown, label 'AUD, checked 10 Nov 2026'.",
 "Beat 'models change constantly' is framing, not a sourced claim; keep it general.",
 "No logos or brand UI screenshots."
],
"yt_title":"Gemini vs ChatGPT: Which Is Better? Wrong Question 🤔 #Shorts",
"yt_desc_line1":"Gemini vs ChatGPT: which is better? It depends on the task. Both free plans include chat, image generation and limited deep research.",
"yt_desc_line2":"Test both on your real task with the same prompt, and pick the answer you would actually use, not a leaderboard winner.",
"yt_hashtags":["#Shorts","#AI","#ChatGPT","#Gemini","#Tech"],
"tt_caption":"Gemini or ChatGPT: which is smarter? Wrong question 🤔 #AI #chatgpt #gemini #techtok #learnontiktok",
"visuals":[
 "Two neutral robot avatars (no logos) in a boxing ring; the referee holds up a task card instead of a winner.",
 "Feature checklist animation: chat, images, deep research ticked for both.",
 "Same prompt typed into two blank chat windows, answers sliding in side by side.",
 "Calendar pages flipping to show 'yesterday's winner' going stale."
],
"readiness":"ready","blocker":"none (feature facts only; re-check plan pages on lock day)"
},
{
"rank":6,"slug":"ai-notetaker-privacy","idea_no":6,
"working_title_9nov":"AI Notetaker Privacy: Who Hears Your Meeting?",
"myth":"An AI notetaker just writes notes; your meeting audio goes nowhere.",
"reality":"Notetakers process your meeting audio or transcript, may send it to third-party AI models, and policies on training differ: Zoom says it doesn't train on your audio, while Otter says it trains on de-identified recordings and transcripts.",
"dup_check":"Nearest are ai-summaries-miss-details (accuracy of summaries) and pdf-to-podcast-ai. No privacy-of-meetings slug.",
"target_query":q("ai notetaker","Google + YouTube","Google: app, for teams, free; YouTube: review, in teams, zoom, google meet"),
"related_queries":[
 q("ai note taker privacy","Google","Google: privacy concerns, zoom ai notetaker privacy, fireflies; YouTube only generic 'ai meeting notes'"),
 q("zoom ai companion privacy","Google","Google: concerns, policy, data privacy; YouTube 'zoom ai meeting summary'"),
 q("is otter ai safe","Google","Google: safe and secure, reddit; YouTube 'how does otter.ai work'"),
 q("are ai notetakers safe","Google","YouTube nothing relevant"),
],
"query_strength":"medium (head term strong on both; privacy angle Google only)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "That AI notetaker in your meeting isn't just taking notes.",
 "Who else hears your meeting when the AI notetaker joins?",
 "AI notetakers: where does your meeting actually go?"
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"That AI notetaker in your meeting isn't just taking notes.","facts":[]},
 {"beat":"Setup (4 to 11s)","line":"To summarise a call it turns the audio into a transcript, and that transcript can be sent to an AI model to write the summary.","facts":[0]},
 {"beat":"First (11 to 19s)","line":"Zoom, for example, says it uses third-party models like OpenAI and Anthropic, but doesn't use your audio, video or chat to train them.","facts":[0,1]},
 {"beat":"Second (19 to 27s)","line":"Otter says it trains its own AI on de-identified recordings and transcripts.","facts":[2,3]},
 {"beat":"Third (27 to 36s)","line":"Same job, different rules. So before you let one join, check three things: is it trained on, where does it go, and can you delete it.","facts":[]},
 {"beat":"Payoff/CTA (36 to 42s)","line":"And tell everyone it's there, because it's their voice too. Follow for more AI myths, explained.","facts":[4]}
],
"facts":[
 f("Zoom: AI meeting features 'generate speech-to-text data that will be sent to the relevant model'; Zoom uses its own LLMs plus third-party models 'such as OpenAI and Anthropic'.","https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0057861","Zoom Support, How Zoom AI features handle your data"),
 f("Zoom: 'does not use any of your audio, video, chat, screen sharing, attachments, or other communications-like customer content ... to train Zoom's or its third-party artificial intelligence models'; third-party providers have zero data retention with limited trust-and-safety exceptions.","https://support.zoom.com/hc/en/article?id=zm_kb&sysparm_article=KB0057861","Zoom Support, How Zoom AI features handle your data"),
 f("Otter privacy policy lists 'training our proprietary AI technology on de-identified audio recordings and on transcriptions (which may contain Personal Information)' as a purpose.","https://otter.ai/privacy-policy","Otter.ai Privacy Policy"),
 f("Otter: uses 'a proprietary method to de-identify user data before training our models'; training is automatic, recordings and transcripts not manually reviewed; human review requires explicit consent.","https://otter.ai/privacy-security","Otter.ai Privacy & Security FAQ"),
 f("Otter privacy policy: audio recordings may contain third parties' personal information; users should have necessary permissions before sharing.","https://otter.ai/privacy-policy","Otter.ai Privacy Policy"),
],
"avoid":[
 "Do not imply Otter does anything improper; state its policy in its own words. Do not mention any litigation (legal sensitivity; not verified at a court source this run).",
 "Do not say 'Zoom never shares your meeting'; it does send transcript data to model providers to provide the service.",
 "Do not state recording-consent law (Australian or otherwise); not verified. 'Tell everyone' is advice, not a legal claim.",
 "Microsoft Teams/Copilot policy NOT verified this run; do not mention Teams beyond the search query.",
 "Feature and policy pages change; re-read Zoom and Otter pages on lock day."
],
"yt_title":"AI Notetaker Privacy: Where Does Your Meeting Go? 🎤 #Shorts",
"yt_desc_line1":"Are AI notetakers private? They turn your meeting into a transcript, which can be sent to an AI model to write the summary.",
"yt_desc_line2":"Rules differ: Zoom says it doesn't train on your audio, video or chat, while Otter says it trains on de-identified recordings and transcripts.",
"yt_hashtags":["#Shorts","#AI","#Privacy","#Meetings","#Tech"],
"tt_caption":"That AI notetaker isn't just taking notes 🎤 Where your meeting goes #AI #privacy #worktok #techtok #learnontiktok",
"visuals":[
 "Generic video-call grid with a small robot tile labelled 'Notetaker'.",
 "Audio waveform becoming transcript text, then flowing to a cloud box marked 'AI model'.",
 "Two policy cards side by side quoting Zoom and Otter wording (text only, no logos).",
 "Three-item checklist overlay: trained on? where does it go? can you delete it?"
],
"readiness":"ready","blocker":"none (re-read Zoom/Otter pages on lock day; Teams not covered)"
},
{
"rank":7,"slug":"ai-image-text-spelling","idea_no":7,
"working_title_9nov":"ChatGPT Images 2.6: Can AI Spell Now?",
"myth":"AI image generators always garble text.",
"reality":"Newer generators render short text much better (OpenAI claimed accurate text rendering for 4o image generation in 2025), but OpenAI still says to keep text short and review every word in dense layouts.",
"dup_check":"ai-hands-wrong ends with 'zoom in on the hands, the text'; this Short goes deeper on text only and how to prompt for it. Do not re-explain diffusion noise (already in ai-hands-wrong).",
"target_query":q("ai image generator with text","Google + YouTube","YouTube: 'best ai image generator with text'; Google: with text prompt, free"),
"related_queries":[
 q("why do ai images spell words wrong","Google","exact echo only, no YouTube: weak"),
 q("why can't ai spell in images","Google","Google: 'in pictures', 'correctly in images'; YouTube nothing"),
 q("chatgpt images 2.5","Google + YouTube","from 'chatgpt images'; note '2.6' is only an exact echo on Google, not yet a YouTube suggestion"),
 q("ai image text","YouTube","YouTube echo plus editor variants; Google suggestions are about text editors/removers (different intent)"),
],
"query_strength":"weak to medium (head term fine; the 'spelling' question is Google echo only; news-led)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "AI image generators can't spell. Or can they, now?",
 "Remember AI signs that said 'OPNE'? Here's what changed.",
 "Can AI finally put the right words in a picture?"
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"AI image generators can't spell. Or can they, now?","facts":[]},
 {"beat":"Setup (4 to 11s)","line":"Older image models were known for garbled signs and labels. Even OpenAI said generators struggled with logos and diagrams.","facts":[0]},
 {"beat":"First (11 to 19s)","line":"OpenAI says newer models render text far better. Its latest update, Images 2.6, launched on 4 November, focused on speed, GIFs and poster layouts.","facts":[0,1]},
 {"beat":"Second (19 to 27s)","line":"The trick: put the exact words in quotes, keep them short, and spell out unusual names letter by letter.","facts":[2]},
 {"beat":"Third (27 to 35s)","line":"For dense text like menus or infographics, OpenAI's own advice is to review every word and finish it in a design tool.","facts":[2]},
 {"beat":"Payoff/CTA (35 to 41s)","line":"Short words, usually fine. Small print, check it. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("OpenAI (25 Mar 2025): earlier generative models 'struggle with the workhorse imagery' like logos and diagrams; 'GPT-4o image generation excels at accurately rendering text'. (Page now notes the current experience is ChatGPT Images 2.5.)","https://openai.com/index/introducing-4o-image-generation/","OpenAI, Introducing 4o Image Generation"),
 f("OpenAI (4 Nov 2026): Images 2.6 is in ChatGPT, Codex and the API; 50% faster generation; GIF creation; GPT-Image-2.6 Flare and Sunburst in the API; 'Flare also improves layout quality for posters, product imagery, and other professional visuals'; available globally across all ChatGPT subscription tiers.","https://openai.com/index/introducing-images-2-6/","OpenAI, Introducing Images 2.6"),
 f("OpenAI guide: keep in-image text short, put exact text in quotation marks, spell out uncommon names when accuracy matters; 'For dense copy or production-critical typography, review every word and finish the asset in a design tool when needed.'","https://learn.chatgpt.com/docs/image-generation","ChatGPT Learn, Image generation (read via headless browser)"),
 f("OpenAI Images 2.6 System Card published 4 Nov 2026; safety stack based on Images 2.5 with added GIF safeguards.","https://deploymentsafety.openai.com/chatgpt-images-2-6/introduction","OpenAI Deployment Safety Hub, ChatGPT Images 2.6 System Card"),
],
"avoid":[
 "Images 2.6 is VERIFIED on OpenAI's own page (4 Nov 2026), but OpenAI does NOT claim improved text or typography for 2.6. The 9 Nov idea's 'denser typography' is not supported: drop it. Do not say '2.6 can spell now'.",
 "Do not quote the '50% faster' or '4 billion images per week' as spelling evidence; unrelated.",
 "Any demo of text quality must be our own generations, labelled as our test; no claimed accuracy rates.",
 "GIF creation was described as still rolling out by third-party reports; if mentioned, say 'rolling out'. OpenAI's page says Images 2.6 is available globally today.",
 "Do not reuse diffusion-noise explanation from ai-hands-wrong."
],
"yt_title":"Can AI Image Generators Spell Now? Check Every Word 🔤 #Shorts",
"yt_desc_line1":"Can AI image generators spell now? Short text is much better than it was, but OpenAI still says to keep it short and quote the exact words.",
"yt_desc_line2":"For dense text like menus or infographics, OpenAI's own advice is to review every word and finish it in a design tool.",
"yt_hashtags":["#Shorts","#AI","#AIArt","#ChatGPT","#Tech"],
"tt_caption":"AI images can't spell? They've improved, but check every word 🔤 #AI #aiart #chatgpt #techtok #learnontiktok",
"visuals":[
 "Our own generated examples (made for this Short, labelled 'our test'): a shop sign with a short word, then a dense menu showing errors.",
 "Prompt text on screen with the exact words in quotation marks, letters spelled out.",
 "Magnifier sweeping small print on a generated poster.",
 "Hand-off shot: image moving into a generic design tool to fix text.",
 "No real brand names or logos in generated images."
],
"readiness":"ready","blocker":"none for the generic framing; own test images must be generated before lock"
},
{
"rank":8,"slug":"is-ai-art-stealing","idea_no":5,
"working_title_9nov":"Is AI Art Stealing? What Training Data Really Means",
"myth":"AI image generators store your art and copy-paste pieces of it.",
"reality":"Diffusion models learn statistical patterns by learning to remove noise; a UK court found Stable Diffusion's weights do not store the copyright works, though research shows models can sometimes memorise and reproduce specific training images.",
"dup_check":"Nearest: ai-hands-wrong (diffusion noise mechanism), content-credentials (provenance), local-ai-voice-cloning. None covers training data or copyright.",
"target_query":q("is ai art stealing from artists","Google","Google: 'does ai art steal from artists', reddit; YouTube returned nothing for 'is ai art stealing'"),
"related_queries":[
 q("ai art lawsuit","Google + YouTube","Google: update, 2025, 2026, copyright; YouTube echo"),
 q("ai art copyright","Google + YouTube","Google: law, lawsuit, ruling; YouTube: 'can you copyright ai art'"),
 q("how does ai art work","Google + YouTube","Google: in simple terms, generator; YouTube: 'how does ai artwork work'"),
 q("is ai art theft","Google","from 'is ai art stealing' expansions"),
],
"query_strength":"medium (Google strong; YouTube only on lawsuit/copyright/how-it-works variants)",
"volume":"n/a (Google Trends explore returned HTTP 429 this run)",
"hooks":[
 "Does AI art copy and paste from real artists? Here's what's actually inside the model.",
 "Is there a copy of your art inside an AI model? A court looked.",
 "AI art isn't a collage. But it isn't that simple either."
],
"beats":[
 {"beat":"Hook (0 to 4s)","line":"Does AI art copy and paste from real artists? Here's what's actually inside the model.","facts":[]},
 {"beat":"Setup (4 to 11s)","line":"Diffusion models are trained on huge sets of images by learning to remove noise, step by step.","facts":[0]},
 {"beat":"First (11 to 19s)","line":"In a UK case, Getty Images v Stability AI, the High Court said Stable Diffusion's model weights don't store the copyright works. Getty is appealing.","facts":[1,2]},
 {"beat":"Second (19 to 27s)","line":"But researchers have shown these models can sometimes memorise specific training images and reproduce them.","facts":[3]},
 {"beat":"Third (27 to 36s)","line":"And whether training on art without permission is legal is a separate question that courts and regulators are still working through.","facts":[2,4]},
 {"beat":"Payoff/CTA (36 to 42s)","line":"Not a collage, not nothing. The training question is still open. Follow for more AI myths, explained.","facts":[]}
],
"facts":[
 f("Ho, Jain, Abbeel (arXiv 2006.11239, 19 Jun 2020): Denoising Diffusion Probabilistic Models, trained via a denoising objective; image generation by progressive denoising.","https://arxiv.org/abs/2006.11239","Ho et al. 2020, DDPM"),
 f("Getty Images v Stability AI [2025] EWHC 2863 (Ch), High Court of England and Wales, 4 Nov 2025: secondary copyright claim dismissed; 'an AI model such as Stable Diffusion which does not store or reproduce any Copyright Works (and has never done so) is not an \"infringing copy\"'; limited, historic trade mark infringement found; primary infringement claim abandoned at trial because training occurred outside the UK.","https://caselaw.nationalarchives.gov.uk/ewhc/ch/2025/2863/data.pdf","National Archives Find Case Law (official), also https://www.judiciary.uk/judgments/getty-images-v-stability-ai/"),
 f("Getty has appealed to the Court of Appeal (ref CA-2026-000007) on the secondary infringement point; permission was granted by the judge; appellants' replacement skeleton filed 21 Oct 2026. No appeal judgment as of 10 Nov 2026.","https://www.judiciary.uk/wp-content/uploads/2026/11/Appellants-Replacement-Appeal-Skeleton--CA-2026-000007-144861071_1.pdf","Courts and Tribunals Judiciary, appellants' replacement skeleton argument"),
 f("Carlini et al. (arXiv 2301.13188, 30 Jan 2023): diffusion models 'memorize individual images from their training data and emit them at generation time'; over a thousand training examples extracted from state-of-the-art models.","https://arxiv.org/abs/2301.13188","Carlini et al. 2023, Extracting Training Data from Diffusion Models"),
 f("US Copyright Office: Part 3 of its AI report (Generative AI Training) released as a pre-publication version on 9 May 2025; final version to be published in the future.","https://www.copyright.gov/ai/","US Copyright Office, Copyright and Artificial Intelligence"),
],
"avoid":[
 "LEGAL SENSITIVITY: mechanism-focused. Do not say 'AI art is legal' or 'AI art is stealing'. The Getty ruling is UK only, on secondary infringement, and is under appeal.",
 "Court of Appeal hearing date: a law-firm article (Pinsent Masons) says Wed 11 Nov 2026; n/a (unverified at an official court source this run). Do not state the date. Re-check judiciary.uk after the hearing; if an appeal judgment issues, re-brief beat First.",
 "Do not name or characterise US cases (Andersen v Stability etc.); status not verified at a court source this run.",
 "Do not summarise the Copyright Office report's conclusions; only its existence and status were verified.",
 "Memorisation is real but the abstract does not say how common it is; do not say 'often' or give a rate.",
 "Do not show any real artist's work or style imitation; no named artists."
],
"yt_title":"Is AI Art Stealing? What's Inside the Model 🎨 #Shorts",
"yt_desc_line1":"Is AI art stealing from artists? Image models learn patterns by learning to remove noise, and a UK court found Stable Diffusion's weights don't store the works.",
"yt_desc_line2":"But research shows models can sometimes memorise specific images, and whether training without permission is legal is still being decided.",
"yt_hashtags":["#Shorts","#AI","#AIArt","#Copyright","#Tech"],
"tt_caption":"Does AI art copy and paste from artists? 🎨 What's actually inside the model #AI #aiart #artist #techtok #learnontiktok",
"visuals":[
 "Abstract procedural images (our own) dissolving to noise and reforming: no real artworks.",
 "Locked vault labelled 'model weights' opened to reveal a grid of numbers, not pictures.",
 "Gavel and a UK court silhouette with on-screen citation '[2025] EWHC 2863 (Ch), under appeal'.",
 "Near-duplicate warning: two identical abstract tiles side by side for the memorisation beat (illustrative).",
 "Question mark over a scale for 'still being decided'."
],
"readiness":"needs-check","blocker":"Getty v Stability appeal pending (hearing reportedly 11 Nov 2026, unverified officially); re-check judiciary.uk and Find Case Law on lock day"
},
]

# derived
for b in briefs:
    b["yt_title_chars"]=len(b["yt_title"])
    b["script_target"]="6 sentences (house format: hook, setup, First, Second, Third, payoff ending 'Follow for more AI myths, explained.'), about 85 to 115 words for 30 to 45 s at en-AU-WilliamNeural +0%"
    b["volume_source_note"]="autocomplete shows presence only, not volume"
    assert b["yt_title_chars"]<=70, b["slug"]
    assert "<" not in b["yt_title"] and ">" not in b["yt_title"]

out={
 "schema":1,"generated_at":"2026-11-10T16:42:00+10:00","timezone":"Australia/Brisbane",
 "channel":{"name":"AI-Myths Explained","youtube":"@AIMythsExplained","tiktok":"@aimyths.explained"},
 "source_ideas":"content/shorts-topic-ideas-2026-11-09.md",
 "data_sources":{
  "google_autocomplete":{"endpoint":"https://suggestqueries.google.com/complete/search?client=firefox&hl=en&q=","status":"worked","raw":AC},
  "youtube_autocomplete":{"endpoint":"https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&hl=en&q=","status":"worked","raw":AC},
  "google_trends":{"status":"blocked","note":"One probe to trends.google.com/trends/api/explore returned HTTP 429 at about 16:34 AEST 10 Nov 2026. All volumes n/a."}
 },
 "house_format":"Per /workspace/shorts/<slug>/script.json: 6 sentences, voice en-AU-WilliamNeural +0%; meta.json fields topic, yt_title, yt_desc, sources, yt_tags, tt_caption, caveat, fact_checked. No per-slug brief files exist in /workspace/shorts, so no slug folders were created.",
 "files_not_modified":["/workspace/shorts/**","Buffer"],
 "briefs":briefs
}
json.dump(out,open("/workspace/seo-employee/content/shorts-topic-briefs-2026-11-10.json","w"),indent=1,ensure_ascii=False)

# markdown
L=[]
L.append("# Shorts topic briefs, 2026-11-10 (Brisbane)")
L.append("")
L.append("Source: `content/shorts-topic-ideas-2026-11-09.md` (8 ideas, Dan: 'Brief all topics'). Channel: AI-Myths Explained, YouTube @AIMythsExplained, TikTok @aimyths.explained.")
L.append("Validation: Google and YouTube autocomplete fetched 10 Nov 2026 (raw: `"+AC+"`). Google Trends: one probe returned HTTP 429, so every volume is n/a. Autocomplete shows presence, not volume.")
L.append("Every fact below was fetched at its primary source on 10 Nov 2026. Perplexity, ChatGPT pricing, Gemini subscriptions and ChatGPT Learn pages refused plain fetch or were JS-rendered and were read with a headless browser.")
L.append("House format (from existing `script.json`/`meta.json`): 6 sentences, hook / setup / First / Second / Third / payoff ending 'Follow for more AI myths, explained.' Existing Shorts run 115 to 155 words (45 to 58 s); for 30 to 45 s aim for about 85 to 115 words. No per-slug brief files exist under `/workspace/shorts/`, so no slug folders were created.")
L.append("")
L.append("## Summary (best first)")
L.append("")
L.append("| # | slug | proposed YouTube title | chars | query strength | readiness | blocker |")
L.append("|---|---|---|---|---|---|---|")
for b in briefs:
    L.append(f"| {b['rank']} | {b['slug']} | {b['yt_title']} | {b['yt_title_chars']} | {b['query_strength']} | {b['readiness']} | {b['blocker']} |")
L.append("")
L.append("Changes from the 9 Nov ideas: #7 kept the Images 2.6 news peg (verified on OpenAI's page) but reframed generically as 'Can AI image generators spell now?' because OpenAI does not claim text or typography gains for 2.6; the 'denser typography' line is dropped. #1 narrowed to Temporary Chat only (training opt-out is already in hidden-cost-free-ai-tools, Memory in does-chatgpt-remember-you). #3 reframed from 'why AI invents sources' to 'a link isn't proof' and drops the lawyer case already used in ai-hallucinations. #2 now 'per prompt vs at scale'. #4 compares Perplexity with Google AI Mode specifically. #6 uses Zoom and Otter as the named policy examples (Teams not verified).")
L.append("")
for b in briefs:
    L.append(f"## {b['rank']}. {b['slug']}")
    L.append("")
    L.append(f"- 9 Nov working title: {b['working_title_9nov']} (idea #{b['idea_no']})")
    L.append(f"- Myth: {b['myth']}")
    L.append(f"- Reality: {b['reality']}")
    L.append(f"- Duplicate check: {b['dup_check']}")
    L.append(f"- Readiness: **{b['readiness']}**. Blocker: {b['blocker']}")
    L.append("")
    L.append("### Search")
    t=b['target_query']
    L.append(f"- Target query: `{t['query']}` (confirmed by {t['confirmed_by']}; {t['note']})")
    for r in b['related_queries']:
        L.append(f"- Related: `{r['query']}` (confirmed by {r['confirmed_by']}; {r['note']})")
    L.append(f"- Query strength: {b['query_strength']}")
    L.append(f"- Volume: {b['volume']}")
    L.append("")
    L.append("### Hook options")
    for h in b['hooks']: L.append(f"- {h}")
    L.append("")
    L.append(f"### Beat outline ({b['script_target']})")
    for x in b['beats']:
        refs=", ".join("F"+str(i+1) for i in x['facts']) or "framing, no factual claim"
        L.append(f"- **{x['beat']}**: {x['line']} _[{refs}]_")
    L.append("")
    L.append("### Verified facts")
    for i,x in enumerate(b['facts']):
        L.append(f"- F{i+1}. {x['claim']} Source: {x['source']}, {x['url']} (checked {x['checked']})")
    L.append("")
    L.append("### Claims to avoid / caveats")
    for a in b['avoid']: L.append(f"- {a}")
    L.append("")
    L.append("### SEO copy")
    L.append(f"- YouTube title ({b['yt_title_chars']} chars): {b['yt_title']}")
    L.append(f"- Description line 1: {b['yt_desc_line1']}")
    L.append(f"- Description line 2: {b['yt_desc_line2']}")
    L.append(f"- YouTube hashtags: {' '.join(b['yt_hashtags'])}")
    L.append(f"- TikTok caption: {b['tt_caption']}")
    L.append("")
    L.append("### Visuals / B-roll (faceless)")
    for v in b['visuals']: L.append(f"- {v}")
    L.append("")
L.append("## Unverified or refused this run")
L.append("- Google Trends: HTTP 429, all volumes n/a.")
L.append("- Getty v Stability Court of Appeal hearing date (reported 11 Nov 2026 by Pinsent Masons): n/a (unverified at an official court source).")
L.append("- Microsoft Teams / Copilot notetaker policy: n/a (not checked this run; Teams kept out of the brief).")
L.append("- US AI-art cases (e.g. Andersen v Stability): n/a (no court source read; kept out of the brief).")
L.append("- Perplexity help pages: plain fetch 403 / timeout; verified via headless browser.")
L.append("")
open("/workspace/seo-employee/content/shorts-topic-briefs-2026-11-10.md","w").write("\n".join(L)+"\n")
print("ok")
