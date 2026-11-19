# Open-source expert AI agents — research, 16 Nov 2026

Researched for Dan Brown (Australia/Brisbane, UTC+10) on Monday 16 Nov 2026. All star counts, licenses, and last-commit dates were verified against the GitHub API that morning. Times below are Australia/Brisbane unless a source timestamp is labelled otherwise.

This was read-only research. Nothing was cloned into kit folders, installed, starred, forked, or opened as an issue. Nothing was posted or scheduled.

## How to read this

Most GitHub "agent" repos are **not** the same shape as the AI Employee kits already on this box. Three families show up again and again:

| Shape | What you actually get | Fits the current fleet? |
|---|---|---|
| **Scheduled AI Employees** | A folder of weekday routines, morning briefs, veto windows, and browser work. | Yes — this is what `/workspace/*-employee` already is. |
| **Session subagents / skills** | Markdown prompts a coding tool (Claude Code, Cursor, Codex, OpenCode, Pi) loads mid-task. | Useful as expertise add-ons inside an existing kit. Not a drop-in ninth employee. |
| **Frameworks and methodologies** | Libraries or workflows you use to *build* agents (CrewAI, AutoGen, LangGraph, OpenHands, BMAD, Superpowers, ECC). | Useful for custom work. Not ready-made Video Editor or Data Analyst employees. |

The club's locked **Video Editor** and **Data Analyst** Premium employees have no true open-source twin in the same scheduled-kit format. The closest free stand-ins are session subagents and a couple of video *tools*.

Existing kits already on disk: Chief of Staff, Web Dev, SEO (v1.10.0), Ad Manager, Sales, Customer Service / Customer Satisfaction, Social Media (all v1.9.0), and GTM Engineer (v1.9.0, downloaded, not installed). Businesses in scope: AI-Myths Explained, FinanceTips4Interest (paused), AEONPEGASUS / Pegasus OS, AstrologyPro, I Ching Oracle, Atlas Game Design Studio, AI Legion.

---

## Top 5 shortlist

1. **[wshobson/agents](https://github.com/wshobson/agents)** — 42,558 stars, MIT, last commit 8 Nov 2026, 11:14 PM Brisbane. The largest well-maintained, MIT-licensed catalog that works across Claude Code, Codex, Cursor, OpenCode, Antigravity, Copilot and Pi, with real Data Analyst, SEO, content, social and game plugins you can cherry-pick.
2. **[VoltAgent/awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents)** — 26,580 stars, MIT, last commit 2 Nov 2026, 4:50 PM Brisbane. Best organised by domain, and the only major collection that ships both a literal `data-analyst` agent and a new `motion-director` agent (merged 2 Nov). Closest free stand-in for the two Premium gaps.
3. **[markfulton/ai-employees](https://github.com/markfulton/ai-employees)** — 899 stars, MIT, last commit 30 Oct 2026, 12:18 PM Brisbane. Canonical open-source upstream of the eight kits already on this box. Same shape, same roles, nothing new — but it is the repo to watch for upgrades.
4. **[0xfurai/claude-code-subagents](https://github.com/0xfurai/claude-code-subagents)** — 1,024 stars, MIT, last commit 7 Nov 2026, 11:34 PM Brisbane. 140 language-and-framework experts (Next.js, FastAPI, Postgres, and so on). Best upgrade path for Web Dev work on AEONPEGASUS, AstrologyPro and the I Ching Oracle.
5. **[bmad-code-org/BMAD-METHOD](https://github.com/bmad-code-org/BMAD-METHOD)** — 55,401 stars, MIT (the LICENSE file is MIT; GitHub's SPDX badge says `NOASSERTION` because of a trademark notice), last commit 12 Nov 2026, 9:41 PM Brisbane. A structured analysis-plan-build-QA method with role skills. Useful for shipping Atlas, Pegasus and AstrologyPro in a disciplined way, not as a new employee.

### Argument against the top pick

`wshobson/agents` is a catalog of 202 session subagents and 185 skills, not a scheduled AI Employee with routines, a morning brief, or a veto window. Installing the lot would drown the fleet in overlapping prompts, it still does not cut Shorts with voiceover and captions the way a Video Editor employee would, and some community reports call individual agents generic. Cherry-pick a handful of plugins — `business-analytics`, the three `seo-*` plugins, `content-marketing`, `social-publishing`, and maybe `game-development` — rather than treating the repo as a ninth hire.

---

## Club / Reinventing.AI repos (checked as requested)

### markfulton/ai-employees

- **URL:** https://github.com/markfulton/ai-employees
- **Stars:** 899 · **Forks:** 250 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 30 Oct 2026, 12:18 PM Brisbane (`2cdd34e`, README link for newcomers). Repo last pushed 7 Nov 2026, 1:37 PM Brisbane.
- **Status:** Active. Not abandoned.
- **What it contains:** The same eight scheduled employees already on disk, 60 routines, installer and a Claude Code plugin. Roles: GTM Engineer, SEO/AEO, Web Dev, Social Media, Ad Manager, Sales, Customer Satisfaction, Chief of Staff. Harnesses documented: Claude Code, OpenClaw, Hermes, OpenCode, Grok Bot, Codex, Antigravity, Pi, Cline, Qwen Code, DeepSeek, Muse and Dots.
- **Fits:** Canonical upstream for upgrades. Latest kit versions in the public changelog are SEO/AEO 1.10.0 and the others 1.9.0 (prepared 2 Oct 2026), which matches what is already installed. Does **not** include Video Editor or Data Analyst — those stay Premium in the club.
- **Verdict:** Keep as the upgrade source for existing kits. Do not expect new roles here.

### markfulton/awesome-ai-employees

- **URL:** https://github.com/markfulton/awesome-ai-employees
- **Stars:** 2 · **License:** `NOASSERTION` (inherited; not a clean MIT badge)
- **Created:** 8 Oct 2026. **Last push:** 15 Oct 2026, 9:39 PM Brisbane. **Latest commit on the default branch:** 28 Jun 2026, 10:44 PM Brisbane (an upstream merge). This is a fork.
- **Upstream:** [akshitkrnagpal/awesome-ai-employees](https://github.com/akshitkrnagpal/awesome-ai-employees) — 16 stars, last commit 20 Oct 2026, 3:10 PM Brisbane, also `NOASSERTION`. The parent is the one actually being updated.
- **What it contains:** A curated directory of **101 companies selling** AI employees and digital workers (Lindy, Relevance AI, CrewAI's commercial platform, and so on). It is not a kit of installable agents. README on the fork still says "Last updated: 2026-05-20".
- **Fits:** Market map only. No agent to add to the fleet. Prefer the upstream list if you want to browse vendors.
- **Verdict:** Low value for this task. Not a source of free expert agents.

### markfulton/claude-antigravity-agents

- **URL:** https://github.com/markfulton/claude-antigravity-agents
- **Stars:** 143 · **Forks:** 37 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 28 Jul 2026, 3:04 AM Brisbane (`f1911e4`). About 3.5 months quiet. Not yet at the 6-month abandoned line, but stale.
- **What it contains:** One Claude Code skill (`antigravity-agents`) that hands coding, review, analysis and research jobs to Google Antigravity CLI (`agy`) sub-agents so Claude can orchestrate a second model in parallel.
- **Fits:** Only useful if Antigravity CLI is in the toolchain. It is an orchestrator skill, not a role employee, and it does not fill Video Editor or Data Analyst.
- **Verdict:** Optional later. Flag as quiet.

---

## Major session-subagent collections

### wshobson/agents — top pick

- **URL:** https://github.com/wshobson/agents
- **Stars:** 42,558 · **Forks:** 4,497 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 8 Nov 2026, 11:14 PM Brisbane. Active.
- **What it contains:** 94 plugins (92 local), **202 agents**, **185 skills**, 105 commands. Written once in Markdown and adapted to Claude Code, Codex CLI, Cursor, OpenCode, Antigravity CLI, GitHub Copilot and Pi.
- **Agents that match Dan's gaps and kits:**
  - Data Analyst gap: `business-analytics` (business-analyst, plus `kpi-dashboard-design` and `data-storytelling` skills), `startup-business-analyst`, `data-engineering` (data-engineer, backend-architect).
  - Finance (weaker fit): `quantitative-trading` (quant-analyst, risk-manager) — trading and risk, not consumer-finance explainer Shorts.
  - YouTube / content / SEO upgrade: `content-marketing`, `social-publishing`, `seo-analysis-monitoring`, `seo-content-creation` (auditor, planner, writer), `seo-technical-optimization`.
  - Atlas / game: `game-development` (unity-developer, minecraft-bukkit-pro, Godot and Unity skills) — game *engineering*, not game design docs.
  - Web Dev upgrade: python, javascript-typescript, frontend-mobile, backend, cicd, security plugins.
- **Missing:** No video-editor or YouTube-growth employee.
- **Verdict:** Best library to cherry-pick from. Do not install all 202.

### VoltAgent/awesome-claude-code-subagents

- **URL:** https://github.com/VoltAgent/awesome-claude-code-subagents
- **Stars:** 26,580 · **Forks:** 3,037 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 2 Nov 2026, 4:50 PM Brisbane (PR adding `motion-director`). Active.
- **What it contains:** **166** specialised Claude Code subagents in 10 categories, plus an install script and a plugin manifest.
- **Agents that match Dan's gaps and kits:**
  - Data Analyst gap: `data-analyst`, `data-engineer`, `data-scientist`, plus research-analysis agents `ab-test-analysis`, `cohort-analysis`, `trend-analyst`, `data-researcher`, `market-researcher`, `research-analyst`.
  - Video Editor gap (partial): `motion-director` — directs and renders launch-quality 2D/3D motion films, UI walkthroughs and kinetic typography in code (deterministic 60 FPS export via Playwright + FFmpeg). This is motion-graphics-in-code, **not** a Shorts cutter with VO, captions and Buffer export.
  - YouTube / content: `content-marketer`, `content-quality-editor`, `seo-specialist`, `trend-analyst`, `landing-page-copywriter`.
  - Finance: `fintech-engineer`, `quant-analyst`, `risk-manager` — engineering/trading, not explainer content.
  - Atlas: `game-developer`.
  - Web / product: frontend, backend, fullstack, ui-designer, plus business-product roles (business-analyst, product-manager, sales-engineer, customer-success-manager).
- **Verdict:** Strongest free answer to the two Premium gaps, with the caveat that both are session prompts, and `motion-director` is not a faceless-Shorts editor.

### 0xfurai/claude-code-subagents

- **URL:** https://github.com/0xfurai/claude-code-subagents
- **Stars:** 1,024 · **Forks:** 188 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 7 Nov 2026, 11:34 PM Brisbane. Active.
- **What it contains:** **140** production-oriented language, framework and infra experts (`nextjs-expert`, `fastapi-expert`, `postgres-expert`, `react-expert`, `unreal-expert`, and a long tail of stacks). The similarly named `0xfurai/claude-code-subagents-collection` does **not** exist (HTTP 404).
- **Fits:** Web Dev upgrades for the site stack (Next-style front ends, FastAPI I Ching Oracle, Postgres). `unreal-expert` is a weak Atlas adjunct. No business-role, video, or data-analyst employee.
- **Verdict:** Worth sampling a few stack experts. Skip the long tail you will never invoke.

### contains-studio/agents — popular but risky

- **URL:** https://github.com/contains-studio/agents
- **Stars:** 12,424 · **Forks:** 2,488 · **License:** **NONE** (no LICENSE file, no license section in the README)
- **Last commit:** 29 Jul 2025, 2:13 AM Brisbane. **Abandoned** (about 15.5 months with no commits). The star count is still climbing; that is not maintenance.
- **What it contains:** About 35 Claude Code agents organised by department. Marketing is the interesting part for AI-Myths: `tiktok-strategist`, `content-creator`, `growth-hacker`, `instagram-curator`, `twitter-engager`, `reddit-community-builder`, `visual-storyteller`. Operations: `analytics-reporter`, `finance-tracker`. Product: `trend-researcher`.
- **Fits:** On paper, YouTube/TikTok growth and a light analytics stand-in. In practice: abandoned, unlicensed, built around a 6-day app-sprint studio — not a faceless Shorts pipeline.
- **Verdict:** Do not copy into production kits without a license decision from Dan. Treat as inspiration only.

### vijaythecoder/awesome-claude-agents — abandoned

- **URL:** https://github.com/vijaythecoder/awesome-claude-agents
- **Stars:** 4,407 · **Forks:** 535 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 30 Oct 2025, 10:06 AM Brisbane. **Abandoned** (about 12.5 months).
- **What it contains:** A small orchestrated "dev team": core (code-reviewer, documentation-specialist, performance-optimizer, code-archaeologist), orchestrators (tech-lead, project-analyst, team-configurator), universal (frontend, backend, api-architect), and specialised stacks (Django, Laravel, Python, Rails, React, Vue).
- **Fits:** Narrow Web Dev overlap. Nothing for video, data analysis, YouTube or games.
- **Verdict:** Skip. Better-maintained collections cover the same ground.

---

## Frameworks and methodologies (not drop-in employees)

### OpenHands/OpenHands

- **URL:** https://github.com/OpenHands/OpenHands (formerly All-Hands-AI/OpenHands)
- **Stars:** 93,529 · **Forks:** 12,527 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 16 Nov 2026, 5:38 AM Brisbane. Very active.
- **What it is:** A full AI software-engineering agent (the product), not a set of business-role kits.
- **Fits:** Heavy coding help for the web projects. Does not fill Video Editor or Data Analyst as employees.
- **Verdict:** Keep in mind as a coding runner, not a fleet hire.

### crewAIInc/crewAI and crewAI-examples

- **Framework URL:** https://github.com/crewAIInc/crewAI — 60,958 stars, MIT, last commit 16 Nov 2026, 5:27 AM Brisbane. Active.
- **Examples URL:** https://github.com/crewAIInc/crewAI-examples — 6,162 stars, **no license**, last commit 21 Apr 2026, 5:45 AM Brisbane. **Archived.**
- **Example crews of interest (frozen in the archive):** `game-builder-crew`, `instagram_post`, `marketing_strategy`, `screenplay_writer`, `stock_analysis`, `landing_page_generator`, `content_creator_flow`, `write_a_book_with_flows`, plus `industry-agents`.
- **Fits:** Patterns you could borrow for a custom YouTube, finance or game crew. Not installable employees, and the example repo is archived and unlicensed.
- **Verdict:** Use the live framework only if you want to *build* a custom crew. Do not depend on the archived examples repo.

### microsoft/autogen

- **URL:** https://github.com/microsoft/autogen
- **Stars:** 61,858 · **Forks:** 9,409
- **License:** Split — documentation is **CC-BY-4.0**; code is **MIT** (`LICENSE-CODE`). Free to use the code; attribute the docs.
- **Last commit:** 12 Nov 2026, 8:19 PM Brisbane. Active.
- **What it is:** A programming framework for multi-agent apps, with samples under `python/` and `dotnet/`. Not a role-kit catalog.
- **Verdict:** Framework only. Weaker fit than CrewAI examples for marketing/content roles, and the dual license is easy to misread.

### langchain-ai/langgraph

- **URL:** https://github.com/langchain-ai/langgraph
- **Stars:** 44,992 · **Forks:** 7,765 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 16 Nov 2026, 5:59 AM Brisbane. Active.
- **Examples:** https://github.com/langchain-ai/langgraph-example is **archived** (last push 15 Oct 2024, no license). Current recipes live in LangGraph docs, not that repo.
- **Verdict:** Excellent agent runtime if you are building something custom (a data-analyst loop, a research graph). Not a source of ready employees.

### bmad-code-org/BMAD-METHOD — shortlist #5

- **URL:** https://github.com/bmad-code-org/BMAD-METHOD
- **Stars:** 55,401 · **Forks:** 6,175 · **License:** MIT in `LICENSE`, plus a BMad trademark notice (hence GitHub `NOASSERTION`). Forks must not reuse the BMad name. MIT-compatible for use and modification.
- **Last commit:** 12 Nov 2026, 9:41 PM Brisbane. Very active.
- **What it is:** "Breakthrough Method for Agile AI-Driven Development" — skill folders for analysis, planning, solutioning and implementation (PRD, architecture, story, QA), installed with `npx bmad-method install`.
- **Fits:** Shipping Atlas, Pegasus, AstrologyPro and I Ching in a planned lifecycle. Not a Video Editor or Data Analyst employee.
- **Verdict:** Good disciplined workflow. Different shape from the current kits.

### affaan-m/ECC (Everything Claude Code)

- **URL:** https://github.com/affaan-m/ECC (the old `affaan-m/everything-claude-code` name redirects here)
- **Stars:** 303,802 · **Forks:** 44,779 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 7 Nov 2026, 7:21 AM Brisbane. Very active.
- **What it is:** A large "agent harness performance" system — skills, instincts, memory, security, research-first development — for Claude Code, Codex, OpenCode, Cursor and others. Cross-harness dotfolders (including `.hermes`, `.opencode`, `.cursor`).
- **Fits:** Harness hardening, not new business roles. The star count is huge; that measures harness popularity, not Video Editor coverage.
- **Verdict:** Optional later if the coding workflow needs a standard kit. Not a fleet employee.

### obra/superpowers

- **URL:** https://github.com/obra/superpowers
- **Stars:** 318,049 · **Forks:** 28,338 · **License:** MIT (free, MIT-compatible)
- **Last commit:** 4 Nov 2026, 8:17 AM Brisbane. Active. Official Anthropic plugin marketplace listing.
- **What it is:** A skills-based software methodology (brainstorm → plan → TDD → subagent-driven development). It does not ship `.claude/agents/` role files.
- **Verdict:** Workflow, not employees. Skip for this search.

### Other frameworks checked

| Repo | Stars | License | Last commit (Brisbane) | Note |
|---|---:|---|---|---|
| [anthropics/skills](https://github.com/anthropics/skills) | 195,325 | Apache-2.0 (per README; GitHub badge unset) | 15 Nov 2026, 1:16 AM | Official skills (docx, pdf, pptx, xlsx, frontend-design, webapp-testing). Useful tools, not role employees. |
| [ruvnet/ruflo](https://github.com/ruvnet/ruflo) (was `ruvnet/claude-flow`) | 81,815 | MIT | 16 Nov 2026 (afternoon push) | Multi-agent harness / swarm runtime. Not role kits. |
| [kyegomez/swarms](https://github.com/kyegomez/swarms) | 7,383 | Apache-2.0 | 16 Nov 2026 | Enterprise multi-agent framework. Same caveat. |
| [hesreallyhim/awesome-claude-code](https://github.com/hesreallyhim/awesome-claude-code) | 58,084 | `NOASSERTION` | 16 Nov 2026, 7:05 AM | Curated index, not a shipped agent set. Good discovery map. |
| [ccplugins/awesome-claude-code-plugins](https://github.com/ccplugins/awesome-claude-code-plugins) | 1,011 | Apache-2.0 | 13 Aug 2026, 1:32 AM | Plugin index. Quiet for ~3 months. Not abandoned. |

`rshah515/agents` (mentioned in some 2026 audits) **does not exist** (HTTP 404).

---

## Gap fillers: Video Editor, Data Analyst, YouTube, finance, games

### Video Editor (club Premium — locked)

No open-source **scheduled Video Editor AI Employee** turned up. Closest options:

| Repo | Stars | License | Last commit (Brisbane) | What you actually get | Risk |
|---|---:|---|---|---|---|
| VoltAgent `motion-director` (inside [awesome-claude-code-subagents](https://github.com/VoltAgent/awesome-claude-code-subagents)) | 26,580 (parent) | MIT | 2 Nov 2026 | Code-driven motion films and typography, FFmpeg export | Not a Shorts editor. Still the best *agent* on offer. |
| [OpenCut-app/OpenCut](https://github.com/OpenCut-app/OpenCut) | 98,506 | MIT | 24 Sep 2026, 6:58 PM | Open-source CapCut alternative (a video *app*, not an agent) | Last commit ~7.5 weeks ago. A tool a future Video Editor kit could drive. |
| [Ekaanth/OpenCut-AI](https://github.com/Ekaanth/OpenCut-AI) | 278 | MIT | 23 Sep 2026, 4:25 PM | Fork of OpenCut with local AI: transcribe, edit-by-text, captions, B-roll, thumbnails, script-to-video, a co-pilot agent, Shorts composer | Smaller, still an app. More AI surface than upstream OpenCut. |
| [metiutek/tube-assistant](https://github.com/metiutek/tube-assistant) | 39 | MIT | 22 Oct 2026, 11:38 PM | Autonomous YouTube pipeline: script, TTS, stock clips, FFmpeg, thumbnail, **auto-upload**, Telegram control | Small. Auto-upload conflicts with the standing rule that nothing is posted without Dan's explicit OK. |
| [AndreySukhanov/ai-video-factory](https://github.com/AndreySukhanov/ai-video-factory) | 5 | Source-available, **non-commercial only** | 6 Nov 2026, 5:35 AM | Trend watch + viral-pattern extraction + series generation. Mentions a finance niche pack. | Not MIT. Commercial/derivative use needs written permission. Too small to trust. |
| [phuhao00/bony-agent](https://github.com/phuhao00/bony-agent) | 19 | **NONE** | 5 Oct 2026, 1:01 PM | 27+ agents including video, music, short drama, script writer, and `game_design_agent` | Unlicensed, tiny. Do not adopt. |
| [rabiuhamza11/omega-content-ai](https://github.com/rabiuhamza11/omega-content-ai) | 0 | MIT | 2 Aug 2026 | Claims a full content studio (including a "Cut VideoEditor") | Unproven. Ignore. |

**Practical path for the Video Editor gap:** use VoltAgent `motion-director` only if you want motion-in-code; otherwise treat OpenCut or OpenCut-AI as a local editor a future employee could drive, and keep the existing in-house Shorts pipeline. Do not turn on tube-assistant auto-upload.

### Data Analyst (club Premium — locked)

This gap *is* fillable with free MIT subagents:

1. **VoltAgent** `data-analyst` — "extract insights from business data, create dashboards and reports, or perform statistical analysis." Pair with `ab-test-analysis`, `cohort-analysis`, `trend-analyst`.
2. **wshobson** `business-analytics` and `startup-business-analyst` — business-analyst agent plus KPI dashboard, data storytelling, market sizing and startup metrics skills.
3. **contains-studio** `analytics-reporter` — only as a prompt reference, given the license and abandonment issues.

None of these is a scheduled employee that reads YouTube Analytics and Buffer every morning. They are the right raw material if you want to *build* that.

### YouTube / TikTok growth (AI-Myths)

Best maintained prompts: wshobson `content-marketing` + `social-publishing` + the SEO trio, and VoltAgent `content-marketer`, `trend-analyst`, `seo-specialist`. contains-studio's `tiktok-strategist` / `growth-hacker` / `content-creator` are on-topic but abandoned and unlicensed. tube-assistant is a full pipeline, not a strategist, and must not auto-post.

### Finance content (FinanceTips4Interest, paused)

No dedicated consumer-finance Shorts employee showed up. `quantitative-trading` and `fintech-engineer` are the wrong specialism (markets infrastructure, not explainer videos). Closest reusable pieces: SEO/content writers from wshobson or VoltAgent, plus the archived CrewAI `stock_analysis` crew as a pattern only. Leave the paused channel paused.

### Game design (Atlas Game Design Studio)

- VoltAgent `game-developer` (session subagent).
- wshobson `game-development` — Unity / Godot / Minecraft engineering, not design documentation.
- 0xfurai `unreal-expert`.
- Archived CrewAI `game-builder-crew`.
- bony-agent's `game_design_agent` is the only file that *sounds* like a designer, but the repo is unlicensed and has 19 stars.

There is no strong, maintained open-source *game designer* employee. Engineering specialists are plentiful; design is thin.

### Web Dev (already have a kit)

Upgrade with cherry-picked 0xfurai stack experts and/or wshobson frontend/backend plugins. OpenHands or BMAD if a project needs a heavier coding or planning harness. The existing Web Dev employee stays the scheduled owner of site health.

---

## Abandoned, archived, quiet, or legally risky

| Repo | Issue | Action |
|---|---|---|
| [contains-studio/agents](https://github.com/contains-studio/agents) | No commits since 29 Jul 2025 (~15.5 months). **No license.** 12,424 stars are misleading. | Do not install. Inspiration only. |
| [vijaythecoder/awesome-claude-agents](https://github.com/vijaythecoder/awesome-claude-agents) | No commits since 30 Oct 2025 (~12.5 months). MIT. | Skip. Superseded by wshobson and VoltAgent. |
| [crewAIInc/crewAI-examples](https://github.com/crewAIInc/crewAI-examples) | **Archived** 21 Apr 2026. No license. | Read as history only. |
| [langchain-ai/langgraph-example](https://github.com/langchain-ai/langgraph-example) | **Archived** Oct 2024. No license. | Ignore. Use current LangGraph docs. |
| [markfulton/claude-antigravity-agents](https://github.com/markfulton/claude-antigravity-agents) | Quiet since 28 Jul 2026 (~3.5 months). MIT. | Flag, do not call abandoned yet. |
| [ccplugins/awesome-claude-code-plugins](https://github.com/ccplugins/awesome-claude-code-plugins) | Quiet since 13 Aug 2026 (~3 months). Apache-2.0. | Index only. |
| [AndreySukhanov/ai-video-factory](https://github.com/AndreySukhanov/ai-video-factory) | Source-available, non-commercial only. 5 stars. | Not MIT-compatible for business use. |
| [phuhao00/bony-agent](https://github.com/phuhao00/bony-agent) | No license. 19 stars. | Avoid. |
| [rabiuhamza11/omega-content-ai](https://github.com/rabiuhamza11/omega-content-ai) | 0 stars. | Ignore. |
| [markfulton/awesome-ai-employees](https://github.com/markfulton/awesome-ai-employees) | 2-star fork of a company list; default-branch tip is Jun 2026. | Use upstream if needed. Not an agent kit. |
| microsoft/autogen docs | CC-BY-4.0 (code is MIT) | Attribute docs; code is fine. |
| bmad-code-org/BMAD-METHOD | MIT code, BMad trademarks reserved | Use the method; do not reuse the name on a fork. |

Nothing in this research should be auto-published to Buffer, YouTube or TikTok. That includes any pipeline that offers auto-upload.

---

## Suggested next step (not done)

If Dan wants to try a free stand-in for the two locked Premium roles, the low-risk move is to **cherry-pick**, not install a marketplace wholesale:

- Data Analyst: VoltAgent `data-analyst` plus `trend-analyst` / `ab-test-analysis`, or wshobson `business-analytics`.
- Video / motion: VoltAgent `motion-director` for code-rendered motion; OpenCut or OpenCut-AI only as a local editor tool.
- SEO / Social upgrades: wshobson `seo-content-creation`, `seo-technical-optimization`, `seo-analysis-monitoring`, `content-marketing`, `social-publishing`.
- Web stack: a few 0xfurai experts matching each site.
- Leave GTM Engineer unpacked until a business is chosen for it.
- Do not touch Buffer, do not star or fork anything, and do not copy unlicensed prompts into the kits.

Wait for an explicit OK before installing or wiring any of the above into a scheduled routine.
