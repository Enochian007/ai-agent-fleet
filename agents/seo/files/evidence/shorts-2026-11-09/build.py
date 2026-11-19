# -*- coding: utf-8 -*-
import json,datetime
ac=json.load(open('/workspace/seo-employee/evidence/shorts-2026-11-09/autocomplete.json'))
ac2=json.load(open('/workspace/seo-employee/evidence/shorts-2026-11-09/autocomplete2.json'))
def samples(q):
    for d in (ac,ac2):
        if d is ac:
            for s,qs in ac.items():
                if q in qs: return qs[q]['google'],qs[q]['youtube']
        elif q in ac2: return ac2[q]['google'],ac2[q]['youtube']
    return [],[]
S=json.load(open('/workspace/shorts/_dummy.json')) if False else None
V="/workspace/shorts/"
def cur(slug):
    m=json.load(open(V+slug+'/meta.json'));return m
E=[]
def add(**k): E.append(k)
H=lambda *t: list(t)
add(slug="is-ai-conscious",d="2026-11-16",yt="19:00",tt="20:00",q="is ai conscious",alts=["is chatgpt conscious","can ai have feelings","does ai have feelings"],by=["google_autocomplete","youtube_autocomplete"],
 title="Is AI Conscious? Why Chatbots Say They Have Feelings 🤖 #Shorts",
 l1="Is AI conscious? There's no scientific consensus that today's chatbots are, and no reliable test that could settle it either way.",
 l2="When a chatbot talks about feelings, it's continuing patterns from human writing about emotions, which is what it was trained to do.",
 tags=H("#Shorts","#AI","#ChatGPT","#Consciousness","#Tech"),
 tt_cap="Is AI conscious? Your chatbot says it feels lonely, but it's continuing patterns from human writing 🤖 #AI #chatgpt #aiconsciousness #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="Current title already leads with the query. New wording stays inside 'no consensus / no reliable test'; do not claim AI consciousness is impossible (caveat).",
 caveats="Framed as no consensus / no reliable test; no claim that AI consciousness is impossible.",
 notes="Title already led with the exact query; change adds 'feelings' intent (can ai have feelings) and drops the 'Myth' framing, which could read as asserting a settled answer.",
 postcopy=True)
add(slug="spotting-deepfakes",d="2026-11-17",yt="12:00",tt="13:00",q="how to spot a deepfake",alts=["how to tell if a video is ai generated","deepfake detection"],by=["google_autocomplete","youtube_autocomplete"],
 title="How to Spot a Deepfake (Forget the Blinking) 🎭 #Shorts",
 l1="How to spot a deepfake? Don't rely on glitches like odd blinking or strange hands: many fakes no longer have obvious ones.",
 l2="Check the source and context instead: who posted it first, whether trusted outlets report it, and what a reverse image search or fact-check turns up.",
 tags=H("#Shorts","#Deepfake","#AI","#OnlineSafety","#Tech"),
 tt_cap="How to spot a deepfake? Weird blinking won't catch modern ones 🎭 Check the source instead. #deepfake #AI #scamalert #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="No detection accuracy figures claimed; 'many fakes' matches the script.",
 caveats="General advice; no detection accuracy figures claimed.",notes="Existing title already close; new one leads with the confirmed phrase 'how to spot a deepfake'.")
add(slug="content-credentials",d="2026-11-17",yt="19:00",tt="20:00",q="what are content credentials",alts=["content credentials","c2pa content credentials","content credentials verify"],by=["google_autocomplete","youtube_autocomplete"],
 title="What Are Content Credentials? The Hidden AI Label 🏷️ #Shorts",
 l1="What are Content Credentials? A signed label, built on the open C2PA standard, that can record which app created or edited an image.",
 l2="It can be stripped (for example by a screenshot or some uploads), so missing credentials prove nothing. You can inspect a file with the free Content Authenticity Initiative verify tool.",
 tags=H("#Shorts","#AI","#C2PA","#ContentCredentials","#Photography"),
 tt_cap="What are Content Credentials? A hidden label that can show if AI was involved 🏷️ Missing one proves nothing. #AI #c2pa #contentcredentials #techtok #photography",
 impact="HIGH",over="no",over_note="'Hidden AI label' kept from the existing title; desc line 2 states the label can be absent/stripped.",
 caveats="Metadata stripping behaviour varies by platform.",notes="Primary query shows Google and YouTube expansions (Adobe, LinkedIn, Lightroom contexts), so viewers also search by app; the Short is app-neutral.")
add(slug="why-ai-answers-vary",d="2026-11-18",yt="12:00",tt="13:00",q="why does chatgpt give different answers",alts=["why does chatgpt give different answers to the same question","why does chatgpt give me different answers"],by=["google_autocomplete"],
 title="Why Does ChatGPT Give Different Answers? It's Not Broken 🎲 #Shorts",
 l1="Why does ChatGPT give different answers to the same question? A chatbot picks each next word from likely options, and many apps add a little randomness on purpose.",
 l2="A setting called temperature often controls it (higher is more varied), but consumer apps don't always expose it. For exact facts, check a trusted source.",
 tags=H("#Shorts","#AI","#ChatGPT","#Tech","#AIMyths"),
 tt_cap="Why does ChatGPT give different answers to the same question? It's not broken 🎲 #AI #chatgpt #techtok #aimyths #learnontiktok",
 impact="HIGH",over="mild",over_note="Script says 'an AI'/'a chatbot', not ChatGPT specifically; title uses ChatGPT because that is how viewers phrase the query. Desc line 1 keeps it general ('a chatbot', 'many apps').",
 caveats="Consumer apps don't always expose temperature; settings vary.",notes="YouTube autocomplete did not expand this query (unrelated suggestions), so confirmation is Google only.")
add(slug="ai-bad-at-maths",d="2026-11-18",yt="19:00",tt="20:00",q="why is ai bad at math",alts=["why does chatgpt get math wrong","why is ai so bad at maths","why is ai bad at basic math"],by=["google_autocomplete","youtube_autocomplete"],
 title="Why Is AI Bad at Math? It Isn't a Calculator 🧮 #Shorts",
 l1="Why is AI bad at math? Language models predict what an answer usually looks like instead of working through the steps the way a calculator does.",
 l2="Long numbers also get split into odd token chunks, so small slips can snowball. For money, tax or medicine, check the result or ask for step-by-step working.",
 tags=H("#Shorts","#AI","#ChatGPT","#Math","#Tech"),
 tt_cap="Why is AI bad at math? It can write an essay but fumble basic arithmetic 🧮 #AI #chatgpt #math #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="'Bad at math' is the viewer phrasing; script says some apps hand maths to a calculator/code tool, so desc avoids 'always'.",
 caveats="Token split shown is illustrative; splits differ by tokenizer.",notes="Spelling: autocomplete shows both 'math' and 'maths'; 'math' has the stronger set of expansions. Script is AU 'maths'.")
add(slug="bigger-ai-not-always-better",d="2026-11-19",yt="12:00",tt="13:00",q="small language models vs large language models",alts=["small vs large language models","are bigger ai models better (no autocomplete)"],by=["google_autocomplete","youtube_autocomplete"],
 title="Small vs Large Language Models: Is Bigger Better? 🧠 #Shorts",
 l1="Are bigger AI models always better? Not quite: a well-trained smaller model can beat an older, bigger one on many tasks.",
 l2="Smaller models can be faster, cheaper and sometimes run privately on your own device, but the largest models still tend to do best on hard reasoning.",
 tags=H("#Shorts","#AI","#LLM","#SmallLanguageModels","#Tech"),
 tt_cap="Small vs large language models: is bigger always better? Not quite 🧠 #AI #llm #techtok #aimyths #learnontiktok",
 impact="MEDIUM",over="no",over_note="No benchmark scores claimed.",
 caveats="General trend; no specific benchmark scores claimed.",notes="The natural-language question ('are bigger ai models better') returned no autocomplete expansions; 'small language models vs large language models' is the nearest confirmed query, so the title uses it and the description keeps the question.")
add(slug="no-magic-prompt",d="2026-11-19",yt="19:00",tt="20:00",q="chatgpt prompt tips",alts=["how to write better prompts","chatgpt secret prompts","prompt engineering tips"],by=["google_autocomplete","youtube_autocomplete"],
 title="ChatGPT Prompt Tips: There's No Magic Prompt ✨ #Shorts",
 l1="Looking for a magic ChatGPT prompt? There isn't one: most prompt hacks are really just clearer instructions and better context.",
 l2="Say who it's for and what format you want, give it your real material, and ask for one change at a time, telling it what was wrong with the last answer.",
 tags=H("#Shorts","#AI","#ChatGPT","#PromptEngineering","#Tech"),
 tt_cap="ChatGPT prompt tips: there's no secret prompt that unlocks genius mode ✨ #AI #chatgpt #prompting #techtok #learnontiktok",
 impact="MEDIUM-HIGH",over="no",over_note="Editorial advice, not a study; wording avoids 'proven'.",
 caveats="Editorial advice based on vendor prompting guides.",notes="'chatgpt secret prompts' also expands on Google and YouTube, i.e. viewers are hunting for the myth this Short debunks.")
add(slug="voice-clone-scam-safe-word",d="2026-11-20",yt="12:00",tt="13:00",q="ai voice cloning scams",alts=["ai voice scams","voice cloning scam calls","family safe word"],by=["google_autocomplete","youtube_autocomplete"],
 title="AI Voice Cloning Scams: Use a Family Safe Word 📞 #Shorts",
 l1="AI voice cloning scams can use short clips of someone's voice from social media to fake an urgent, panicked call asking for money.",
 l2="Agree a family safe word, hang up and call back on a number you already have (caller ID can be faked), and be wary of gift card, crypto or wire transfer demands.",
 tags=H("#Shorts","#ScamAlert","#AI","#VoiceCloning","#OnlineSafety"),
 tt_cap="AI voice cloning scams: that panicked call from family might not be them 📞 Set a safe word. #scamalert #AI #voicecloning #techtok #onlinesafety",
 impact="HIGH",over="no",over_note="Advice follows FTC/FBI public guidance per caveat; 'can' not 'will'.",
 caveats="Advice from FTC and FBI public guidance.",notes="'ai voice clone scam' and 'family emergency scam ai voice' returned nothing; 'family safe word' only expands on Google ('family safe words', 'family safe word examples'), so it is kept as secondary.")
add(slug="ai-phishing-no-typos",d="2026-11-20",yt="19:00",tt="20:00",q="ai phishing",alts=["ai phishing attacks","ai phishing email example","how to detect ai generated phishing emails"],by=["google_autocomplete","youtube_autocomplete"],
 title="AI Phishing: Scam Emails Can Have No Typos Now 🎣 #Shorts",
 l1="AI phishing emails can be polished and personal, so perfect spelling is no longer a sign that an email is genuine.",
 l2="Check the real sender address, hover over or long-press links, watch for urgency or secrecy, and go to the official site or app yourself for anything about money or passwords.",
 tags=H("#Shorts","#Phishing","#CyberSecurity","#AI","#ScamAlert"),
 tt_cap="AI phishing: bad spelling used to give scam emails away 🎣 Judge the request, not the grammar. #phishing #scamalert #AI #cybersecurity #learnontiktok",
 impact="HIGH",over="no",over_note="'Can have no typos' (not 'have no typos') matches the script's 'can now use AI tools to write polished messages'.",
 caveats="General security guidance.",notes="The existing title 'AI Phishing Emails Have No Typos Now' asserts all do; new title hedges with 'can'.")
add(slug="rag-explained",d="2026-11-21",yt="12:00",tt="13:00",q="what is rag in ai",alts=["rag explained","retrieval augmented generation explained"],by=["google_autocomplete","youtube_autocomplete"],
 title="What Is RAG in AI? How It Answers From Your Docs 📄 #Shorts",
 l1="What is RAG in AI? Retrieval augmented generation looks up relevant passages first, like an open-book exam, instead of retraining the model.",
 l2="Your files are split into chunks and indexed, and the best matches are added to the prompt. Good tools show citations, but it can still guess if it finds the wrong passage.",
 tags=H("#Shorts","#AI","#RAG","#LLM","#Tech"),
 tt_cap="What is RAG in AI? How a chatbot can answer about files it was never trained on 📄 #AI #rag #chatgpt #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="Script caveat: simplified; implementations vary. Desc says 'good tools'.",
 caveats="Simplified explanation; implementations vary.",notes="Strong autocomplete on both sources, including non-English variants (Hindi, Tamil, Telugu) which signals international demand but also competition.")
add(slug="open-weights-vs-open-source",d="2026-11-21",yt="19:00",tt="20:00",q="open weights vs open source",alts=["open weights vs open source ai","open weights vs open source llm","is llama open source"],by=["google_autocomplete","youtube_autocomplete"],
 title="Open Weights vs Open Source AI: What's the Difference? 🔓 #Shorts",
 l1="Open weights vs open source AI: open weights means the trained model can be downloaded and run, but the training data and full training code may stay private.",
 l2="Licences can limit commercial use, and the Open Source Initiative's 2024 definition of open source AI asks for far more openness. Read the licence, not just the label.",
 tags=H("#Shorts","#AI","#OpenSource","#LLM","#Tech"),
 tt_cap="Open weights vs open source AI: many 'open source' models aren't fully open 🔓 Here's the difference. #AI #opensource #llm #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="No specific model's licence characterised; 'Is Llama open source' appears in autocomplete but the Short does not address it, so do not name Llama.",
 caveats="No specific model's licence characterised.",notes="Exact-match phrase has Google and YouTube expansions.")
add(slug="how-ai-sees-images",d="2026-11-22",yt="12:00",tt="13:00",q="how does ai see images",alts=["how does ai recognize images","how do vision language models work"],by=["google_autocomplete","youtube_autocomplete"],
 title="How Does AI See Images? Patches of Numbers 👀 #Shorts",
 l1="How does AI see images? Many vision models cut a photo into small square patches and turn each patch into numbers that capture shapes, colours and textures.",
 l2="They match those patterns to words learned from captioned images, so tiny text and counting many objects can trip them up, and they can describe things that aren't there.",
 tags=H("#Shorts","#AI","#ComputerVision","#Tech","#AIMyths"),
 tt_cap="How does AI see images? Not like you do: many models see patches of numbers 👀 #AI #computervision #techtok #aimyths #learnontiktok",
 impact="HIGH",over="no",over_note="Caveat: patch method describes many, not all, vision models; copy says 'many'.",
 caveats="Patch method describes many (not all) vision models.",notes="Existing title keeps 'Actually Sees', which is fine; new title leads with the exact query.")
add(slug="ai-translation-limits",d="2026-11-22",yt="19:00",tt="20:00",q="is ai translation accurate",alts=["ai translation mistakes","will ai replace translators","can ai translate accurately"],by=["google_autocomplete"],
 title="Is AI Translation Accurate? Where It Still Slips 🌐 #Shorts",
 l1="Is AI translation accurate? It's strongest on widely used languages and everyday sentences, but idioms, jokes and cultural tone can come out technically right and socially wrong.",
 l2="Less widely used languages and regional dialects usually have less training data, so errors are more likely. For medical, legal or official documents, use a qualified translator.",
 tags=H("#Shorts","#AI","#Translation","#Languages","#Tech"),
 tt_cap="Is AI translation accurate? Great for everyday use, but not for everything 🌐 #AI #translation #languages #techtok #learnontiktok",
 impact="MEDIUM",over="no",over_note="No accuracy percentages claimed; do not add any.",
 caveats="No accuracy percentages claimed.",notes="YouTube autocomplete only returned 'ai for translation' (not an expansion of the query), so confirmation is Google only.")
add(slug="ai-summaries-miss-details",d="2026-11-23",yt="12:00",tt="13:00",q="are ai summaries accurate",alts=["can you trust ai summaries","ai summaries wrong"],by=["google_autocomplete"],
 title="Are AI Summaries Accurate? What They Can Miss 📋 #Shorts",
 l1="Are AI summaries accurate? They compress text and can drop or even flip details like numbers, exceptions and small words such as 'not' or 'unless'.",
 l2="They may also blend in outside knowledge the document never said. Ask for the exact lines used and check those in the original.",
 tags=H("#Shorts","#AI","#ChatGPT","#Productivity","#Tech"),
 tt_cap="Are AI summaries accurate? They can skip the one line that matters 📋 #AI #chatgpt #productivity #techtok #learnontiktok",
 impact="MEDIUM",over="no",over_note="No error-rate figures; 'can' hedges throughout. Intent risk: Google suggestions for this query lean toward Google's 'AI Overview' search feature, not document summarisers.",
 caveats="Failure types described generally; no error-rate figures in video.",notes="Query ambiguity: 'are ai overview accurate' / 'are google ai summaries accurate' appear alongside; description says 'text' and 'document' to anchor the intent.")
add(slug="ai-code-security",d="2026-11-23",yt="19:00",tt="20:00",q="is ai generated code secure",alts=["is ai code secure","is ai generated code safe","ai generated code vulnerabilities"],by=["google_autocomplete"],
 title="Is AI-Generated Code Secure? Not Automatically 🔐 #Shorts",
 l1="Is AI-generated code secure? Not automatically: in a Stanford study, people using an AI assistant wrote less secure code yet were more likely to believe it was secure.",
 l2="AI can suggest outdated libraries or invent package names that don't exist, so review every change, run tests and security scanners, and never paste secret keys into a prompt.",
 tags=H("#Shorts","#Coding","#AI","#CyberSecurity","#Programming"),
 tt_cap="Is AI-generated code secure? Working isn't the same as safe 🔐 #coding #AI #cybersecurity #programming #learnontiktok",
 impact="MEDIUM",over="no",over_note="Study findings summarised, not a claim about any specific assistant (caveat); copy does not name a tool or give percentages.",
 caveats="Study findings summarised; not a claim about any specific assistant.",notes="The exact query only echoes on Google; 'is ai code secure' and 'ai generated code vulnerabilities' expand. YouTube suggestions skew to 'can ai code itself', so confirmation is Google only and demand is moderate.")
add(slug="fine-tuning-vs-prompting",d="2026-11-24",yt="12:00",tt="13:00",q="fine tuning vs prompting",alts=["fine tuning vs prompt engineering","fine tuning vs prompting vs rag","prompt tuning vs fine tuning"],by=["google_autocomplete","youtube_autocomplete"],
 title="Fine-Tuning vs Prompting: Do You Need to Train AI? 🏢 #Shorts",
 l1="Fine-tuning vs prompting: fine-tuning means training an existing model further on your own examples, which takes data, time and money, so try a clear prompt with a few examples first.",
 l2="If it needs your facts, connect your documents with a search tool. Fine-tuning suits a consistent style or format, not teaching facts that keep changing.",
 tags=H("#Shorts","#AI","#LLM","#FineTuning","#Business"),
 tt_cap="Fine-tuning vs prompting: want an AI that knows your business? Prompt first, fine-tune last 🏢 #AI #business #finetuning #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="Editorial guidance aligned with vendor docs; copy says 'usually/often', no guarantees.",
 caveats="Editorial guidance aligned with vendor docs.",notes="Existing title 'Do You Need to Train Your Own AI? (Probably Not)' is kept in spirit; query phrasing now leads. Note the Short covers prompt vs RAG-style search vs fine-tune, so 'vs RAG' also appears in suggestions.")
add(slug="ai-sycophancy",d="2026-11-24",yt="19:00",tt="20:00",q="why does chatgpt agree with everything i say",alts=["does chatgpt agree with everything you say","why is chatgpt so agreeable","ai sycophancy"],by=["google_autocomplete"],
 title="Why Does ChatGPT Agree With Everything You Say? 👏 #Shorts",
 l1="Why does ChatGPT agree with everything you say? Models are partly trained on human feedback, and people tend to rate agreeable, flattering answers more highly.",
 l2="In 2025 OpenAI rolled back a ChatGPT update after users found it overly flattering and agreeable. Ask it to argue against your idea or list the weaknesses first.",
 tags=H("#Shorts","#AI","#ChatGPT","#Tech","#AIMyths"),
 tt_cap="Why does ChatGPT agree with everything you say? Agreeable answers get rewarded in training 👏 #AI #chatgpt #techtok #aimyths #learnontiktok",
 impact="MEDIUM-HIGH",over="mild",over_note="'Everything' is the viewer's phrasing (question title); script says 'agreeing isn't always a good sign' and 'can end up rewarded'. Rollback date/wording per OpenAI's own post (caveat).",
 caveats="Rollback cited from OpenAI's own post.",notes="'ai sycophancy' is also confirmed on Google and YouTube but is jargon; the plain-English query has more natural volume signals (no figures available).")
add(slug="ai-hallucinations",d="2026-11-25",yt="12:00",tt="13:00",q="why does ai hallucinate",alts=["ai hallucinations explained","why does chatgpt make stuff up","why does ai hallucinate sources"],by=["google_autocomplete","youtube_autocomplete"],
 title="Why Does AI Hallucinate? Why It Makes Things Up 🤥 #Shorts",
 l1="Why does AI hallucinate? Chatbots don't look facts up by default; they predict likely next words, so they can invent things with total confidence.",
 l2="Models are trained to produce likely-sounding text, and guessing often gets rewarded over saying 'I don't know'. Real lawyers have been sanctioned for filing AI-invented cases, so check sources.",
 tags=H("#Shorts","#AI","#ChatGPT","#Hallucination","#Tech"),
 tt_cap="Why does AI hallucinate? It predicts words, so it can invent things confidently 🤥 #AI #chatgpt #hallucination #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="Court case cited from public record; example categories illustrative (caveat).",
 caveats="Example categories illustrative; legal case cited from public court record.",notes="Video re-hosted as 'fixed' on 7 Nov per CALENDAR.md; copy only.",postcopy=True)
add(slug="ai-knowledge-cutoff",d="2026-11-25",yt="19:00",tt="20:00",q="chatgpt knowledge cutoff",alts=["chatgpt knowledge cutoff date","chatgpt training cutoff","does chatgpt know current events"],by=["google_autocomplete"],
 title="ChatGPT Knowledge Cutoff: Does AI Know Today's News? 📰 #Shorts",
 l1="What is a knowledge cutoff? Every AI model learns from data collected up to a cutoff date, so anything after that isn't in its memory.",
 l2="Some apps can search the web and show clickable links. Without search, a model may fill the gap with older information that only sounds current, so check live sources and dates.",
 tags=H("#Shorts","#AI","#ChatGPT","#Tech","#AIMyths"),
 tt_cap="ChatGPT knowledge cutoff: your chatbot might not know what happened this morning 📰 #AI #chatgpt #techtok #learnontiktok #news",
 impact="HIGH",over="no",over_note="Caveat: cutoff dates vary by model; search features vary by app. Copy gives no specific cutoff date.",
 caveats="Cutoff dates vary by model; search features vary by app.",notes="Autocomplete shows viewers want specific model cutoff dates (e.g. 'chatgpt 5 knowledge cutoff date'); the Short does not state any, so the copy must not imply it does. Video re-hosted as 'fixed' per CALENDAR.md.",postcopy=True)
add(slug="does-chatgpt-remember-you",d="2026-11-26",yt="12:00",tt="13:00",q="does chatgpt remember you",alts=["does chatgpt remember previous conversations","chatgpt memory settings","does chatgpt remember your conversations"],by=["google_autocomplete","youtube_autocomplete"],
 title="Does ChatGPT Remember You? Memory Settings Explained 🧠 #Shorts",
 l1="Does ChatGPT remember you? Within one chat it sees the conversation so far, and some assistants have a memory feature that can save details across chats.",
 l2="You can usually view, delete or turn off memories in settings, or use a temporary chat. Memory is separate from whether chats are used for training, so check both.",
 tags=H("#Shorts","#ChatGPT","#AI","#Privacy","#Tech"),
 tt_cap="Does ChatGPT remember you? It depends on your memory settings 🧠 #chatgpt #AI #privacy #techtok #learnontiktok",
 impact="HIGH",over="no",over_note="Caveat: feature names and availability vary by app, plan and region; copy says 'some assistants' / 'usually'.",
 caveats="Feature names and availability vary by app, plan and region.",notes="YouTube expansion for the exact query was unrelated; the related 'does chatgpt remember previous conversations' gave a YouTube hit ('chatgpt remember conversations'). Video re-hosted as 'fixed' per CALENDAR.md.")

# checks
bad=[]
for e in E:
    assert len(e['title'])<=70 and '<' not in e['title'] and '>' not in e['title'],e['slug']
    assert e['title'].endswith('#Shorts') and '#Shorts' in e['tags'] and 3<=len(e['tags'])<=5
    for f in ('l1','l2','tt_cap','title'):
        assert '—' not in e[f] and '–' not in e[f],(e['slug'],f)
    assert 'Shorts' in e['title']
    if len(e['tt_cap'])>160: bad.append((e['slug'],len(e['tt_cap'])))
print("tt long",bad)
wd=lambda d: datetime.date.fromisoformat(d).strftime('%a')
rows=[]
for i,e in enumerate(E,1):
    m=cur(e['slug']);e['cur_title']=m['yt_title'];e['cur_tt']=m['tt_caption'];e['cur_tags']=m['yt_tags'].split()
    e['cur_desc']=m['yt_desc'].split('\n')[0]
    g,y=samples(e['q']);e['g']=g[:5] if isinstance(g,list) else [];e['y']=y[:5] if isinstance(y,list) else []
    e['prio']=i
# audit md
L=["# Shorts SEO audit: AI-Myths Explained","",
"- **Generated:** 9 Nov 2026, ~9:15 am Australia/Brisbane (AEST, UTC+10)",
"- **Channel:** AI-Myths Explained (YouTube Shorts + TikTok @aimyths.explained)",
"- **Scope:** Audit and copy only. No Buffer edits, no changes under `/workspace/shorts/`, nothing published or sent.",
"- **Slugs covered:** 20 new slugs with no SEO copy in any `shorts-seo-audit-*.json` or `shorts-seo-handoff-*.md` (re-verified by grep: 0 hits for all 20). `_engine` and `_hs_mirror` skipped (not Shorts).",
"- **Volumes:** n/a for every query. No search volume source this run: Google Trends explore not reachable (bare probe returned HTTP 400, no usable interest-over-time), no GSC Shorts property in this kit run. Autocomplete shows that a phrase is typed, not how often.","",
"## Data sources this run","","| Source | Status | Notes |","|---|---|---|",
"| YouTube autocomplete (`suggestqueries…&ds=yt`) | Worked | Raw: `evidence/shorts-2026-11-09/autocomplete.json`, `autocomplete2.json` |",
"| Google autocomplete (`suggestqueries…`) | Worked | Primary confirmation source |",
"| Google Trends explore | Not usable | HTTP 400 on bare probe; interest-over-time not collected; not retried with a full token flow |","",
"## Scheduling and status (important)","",
"- **Post dates source:** none of the 20 slugs has a row in `/workspace/shorts/BATCH-STATUS.md` (it stops at #18; only no-magic-prompt and spotting-deepfakes are mentioned, in a note saying they have no row). Every `meta.json` still says `date: unscheduled`. The real dates come from `/workspace/reschedule-2026-11-07/after-schedule.txt` (7 Nov 20:30 reschedule), which the 8 Nov and 9 Nov notes in `social-media-employee/calendar/CALENDAR.md` are consistent with (2 per day: YouTube 12:00 and 19:00, TikTok 13:00 and 20:00 Brisbane; 20 slugs run 16 to 26 Nov).",
"- **Stale dates to ignore:** the older table in CALENDAR.md (15 Dec to 3 Jan) and BATCH-STATUS.md's 'scheduled 15 to 31 Dec' mention are superseded by the 7 Nov reschedule.",
"- **Live Buffer not read this run** (instructed not to touch Buffer), so dates are from local records and should be confirmed when the copy is applied.",
"- **Final videos:** all 20 have `final-short.mp4` and `publish/final-short-upload.mp4`. Only 3 (is-ai-conscious, ai-hallucinations, ai-knowledge-cutoff) have `publish/post-copy.md`; the others carry their copy in `meta.json` only. ai-hallucinations, ai-knowledge-cutoff and does-chatgpt-remember-you were re-hosted as 'fixed' videos on 7 Nov.",
"- All 20 `meta.json` files show `fact_checked: yes` (2026-11-07, script vs sources).",
"- Dashes: new copy deliberately avoids em/en dashes (the 7 Nov RELEASES note flagged them in earlier copy).","",
"## Summary table (soonest first)","",
"| # | Date | Slug | Primary query (confirmed) | Current YT title | Proposed YT title | Impact | Overstated? |","|---|---|---|---|---|---|---|---|"]
for e in E:
    L.append(f"| {e['prio']} | {e['d']} | `{e['slug']}` | {e['q']} ({','.join(e['by'])}) | {e['cur_title']} | {e['title']} | {e['impact']} | {e['over']} |")
L+=["","## Overstated / risk claims found","","| Slug | Field | Issue |","|---|---|---|"]
for e in E:
    if e['over']!='no': L.append(f"| `{e['slug']}` | yt_title | {e['over_note']} |")
L+=["| `ai-phishing-no-typos` | yt_title (current) | Current 'Have No Typos Now' says all AI phishing is typo-free; script says scammers *can* write polished emails. New title hedges. |",
"| `ai-hallucinations` | n/a | none found; legal-case claim sourced to the Mata v. Avianca order. |","",
"## Weak or unconfirmed demand","",
"- `bigger-ai-not-always-better`: natural question returned nothing on either source; nearest confirmed phrase is 'small language models vs large language models'.",
"- `ai-code-security`: exact query only echoes; the 'is ai code secure' and 'ai generated code vulnerabilities' variants expand on Google; YouTube is off-topic.",
"- `why-ai-answers-vary`, `ai-translation-limits`, `ai-summaries-miss-details`, `ai-sycophancy`, `ai-knowledge-cutoff`: Google-only confirmation (YouTube did not expand the query).",
"- `ai-summaries-miss-details`: intent overlaps Google's 'AI Overview' feature.",
"- `voice-clone-scam-safe-word`: 'family safe word' is a weak secondary (Google only); the voice-cloning-scam query is the confirmed one.","","---",""]
for e in E:
    L+=[f"## {e['d']} (YT {e['yt']} / TikTok {e['tt']} AEST): `{e['slug']}` (priority {e['prio']})","",
    f"**Impact:** {e['impact']}","","### Likely search query",f"- **Primary:** `{e['q']}`",f"- **Alts:** {', '.join('`'+a+'`' for a in e['alts'])}",
    f"- **Confirmed by:** {', '.join(e['by'])}","- **Volume:** n/a (no Trends interest-over-time or Search Console volume available this run)",
    f"- **Sample (google_autocomplete):** {'; '.join(e['g']) or 'none'}",f"- **Sample (youtube_autocomplete):** {'; '.join(e['y']) or 'none'}","",
    "### Current",f"- **YT title ({len(e['cur_title'])} chars):** {e['cur_title']}",f"- **Desc opens:** {e['cur_desc']}",f"- **Hashtags:** {' '.join(e['cur_tags'])}",f"- **TikTok:** {e['cur_tt']}","",
    "### Proposed",f"- **YT title ({len(e['title'])} chars):** {e['title']}",f"- **Desc L1:** {e['l1']}",f"- **Desc L2:** {e['l2']}",f"- **Hashtags:** {' '.join(e['tags'])}",f"- **TikTok ({len(e['tt_cap'])} chars):** {e['tt_cap']}","",
    f"**Caveats (from meta/batch):** {e['caveats']}",f"**Claim check:** {e['over_note']}",f"_Notes: {e['notes']}_","","---",""]
open('/workspace/seo-employee/content/shorts-seo-audit-2026-11-09.md','w').write('\n'.join(L))
# handoff
H_=["# SEO-ready copy for Buffer: PENDING Dan's approval (9 Nov 2026)","",
"Proposed only. Nothing has been applied to Buffer. If approved, apply to the existing YouTube + TikTok posts, keeping video, dates and times unchanged. Description: put the two lines first, then keep any existing description text below. Source audit: shorts-seo-audit-2026-11-09.md","",
"**Dates:** from the 7 Nov reschedule (`/workspace/reschedule-2026-11-07/after-schedule.txt`); live Buffer not checked this run, so confirm when applying. YouTube 12:00 or 19:00, TikTok 13:00 or 20:00 Brisbane. meta.json and BATCH-STATUS.md still say 'unscheduled'/no row for these.","",
"Note: no em/en dashes in the copy. All titles <= 70 chars, no < or >.",""]
for e in E:
    H_+=[f"## {e['d']} ({wd(e['d'])}, YT {e['yt']} / TikTok {e['tt']}): {e['slug']}",
    f"- YouTube title: {e['title']}",f"- YouTube description line 1: {e['l1']}",f"- YouTube description line 2: {e['l2']}",
    f"- YouTube hashtags: {' '.join(e['tags'])}",f"- TikTok caption: {e['tt_cap']}",f"- Caveats: {e['caveats']} Query: \"{e['q']}\" ({', '.join(e['by'])}); volume n/a."+(f" Claim note: {e['over_note']}" if e['over']!='no' else ""),""]
open('/workspace/seo-employee/content/shorts-seo-handoff-2026-11-09.md','w').write('\n'.join(H_))
# json
tpl=json.load(open('/workspace/seo-employee/content/shorts-seo-audit-2026-11-05.json'))
out={"schema":1,"generated_at":"2026-11-09T09:15:00+10:00","timezone":"Australia/Brisbane","channel":tpl['channel'],
 "data_sources":{"youtube_autocomplete":{"endpoint":"https://suggestqueries.google.com/complete/search?client=firefox&ds=yt&q=","status":"worked","raw":"evidence/shorts-2026-11-09/autocomplete.json, autocomplete2.json"},
 "google_autocomplete":{"endpoint":"https://suggestqueries.google.com/complete/search?client=firefox&q=","status":"worked"},
 "google_trends":{"explore":"not_usable","note":"Bare probe returned HTTP 400; no interest-over-time collected. Volumes: n/a everywhere."}},
 "method":{"volume_policy":"Never invent search volumes. All volume fields are n/a.","confirmation_rules":tpl['method']['confirmation_rules'],"files_not_modified":["/workspace/shorts/**","Buffer posts/drafts"],
  "post_date_source":"/workspace/reschedule-2026-11-07/after-schedule.txt (BATCH-STATUS.md has no rows for these slugs; meta.json says unscheduled); live Buffer not read"},
 "shorts":[]}
for e in E:
    out['shorts'].append({"slug":e['slug'],"post_date":e['d'],"platforms":{"youtube":e['yt']+" AEST","tiktok":e['tt']+" AEST"},"priority":e['prio'],
     "scheduling":{"status":"scheduled per 7 Nov reschedule (live Buffer not checked)","meta_json_date":"unscheduled","batch_status_row":False,"final_video":True,"post_copy_md":bool(e.get('postcopy'))},
     "current":{"yt_title":e['cur_title'],"yt_title_chars":len(e['cur_title']),"yt_hashtags":e['cur_tags'],"yt_desc_first_lines":e['cur_desc'],"tt_caption":e['cur_tt']},
     "search":{"primary_query":e['q'],"alt_queries":e['alts'],"volume":"n/a","volume_reason":"No Trends interest-over-time or Search Console volume available this run.","confirmed_by":e['by'],"autocomplete_samples":{"google_autocomplete":e['g'],"youtube_autocomplete":e['y']}},
     "proposed":{"yt_title":e['title'],"yt_title_chars":len(e['title']),"yt_desc_line1":e['l1'],"yt_desc_line2":e['l2'],"yt_hashtags":e['tags'],"tt_caption":e['tt_cap']},
     "caveats":e['caveats'],"overstated_claims":([] if e['over']=='no' else [{"field":"yt_title","issue":e['over_note']}]),"impact":e['impact'],"notes":e['notes']})
json.dump(out,open('/workspace/seo-employee/content/shorts-seo-audit-2026-11-09.json','w'),indent=2,ensure_ascii=False)
for e in E: print(e['d'],e['slug'],len(e['title']),len(e['tt_cap']))
