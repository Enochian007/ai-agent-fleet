// build.mjs  renders the live working files of this kit into one self contained page.
// Rebuild after any run: node dashboard/build.mjs
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..");
const read = (p) => (existsSync(p) ? readFileSync(p, "utf8").replace(/^\uFEFF/, "") : "");
const esc = (t) => String(t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const jsonl = (p) => read(p).split("\n").filter((l) => l.trim()).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
const newestQueue = () => { const d = join(root, "queue"); if (!existsSync(d)) return null; const f = readdirSync(d).filter((x) => /\.md$/.test(x) && !/replies/.test(x)).sort().pop(); return f ? { name: "queue/" + f, text: read(join(d, f)) } : null; };

const brief = read(join(root, "brief-latest.md"));
const cal = read(join(root, "calendar", "CALENDAR.md"));
const slots = jsonl(join(root, "calendar", "inbox.jsonl")).map((x) => x.slot);
const q = newestQueue();
const voice = read(join(root, "voice", "voice.md"));
const samples = (voice.split("## Samples")[1] || "").split("## Banned words")[0].trim();
const allow = read(join(root, "plan", "channels.md")).split("\n").filter((l) => /^\s{2}\S/.test(l) && !/^\s*#/.test(l));
const entries = q ? q.text.split(/\n(?=## P-\d+)/).filter((e) => /^## P-\d+/.test(e)) : [];

const section = (id, title, body) => `<section id="${id}"><h2>${title}</h2>${body}</section>`;
const empty = (m) => `<p class="empty">${esc(m)}</p>`;
const html = `<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><title>Social Media desk</title>
<style>body{margin:0;font:15px/1.5 system-ui,-apple-system,"Segoe UI",Roboto,sans-serif;color:#1d2430;background:#f6f7f9}header{background:#fff;border-bottom:1px solid #d9dee6;padding:10px 16px}main{max-width:900px;margin:0 auto;padding:16px}pre{white-space:pre-wrap;background:#fff;border:1px solid #d9dee6;border-radius:8px;padding:12px;font:13px/1.45 ui-monospace,Menlo,Consolas,monospace}.empty{color:#5b6575;font-style:italic}.warn{background:#fff4ec;border:1px solid #f0cdb5;padding:8px 12px;border-radius:6px}</style></head><body>
<header><strong>Social Media desk</strong> <span class="empty">built ${esc(new Date().toISOString().slice(0, 16).replace("T", " "))} UTC from the kit files</span></header><main>
${section("allow", "Publishing", allow.length ? `<p>Allowed destinations: ${esc(allow.join(", "))}</p>` : `<p class="warn">The publish allow list in plan/channels.md is empty. Nothing publishes until you type a destination name there.</p>`)}
${section("today", "Today", brief ? `<pre>${esc(brief)}</pre>` : empty("No brief yet. soc-calendar-standup writes the first one at its first scheduled run, Monday 2026-10-26 at 07:00 Australia/Sydney."))}
${section("drafts", "Drafts", q ? `<p class="empty">${esc(q.name)}</p>` + entries.map((e) => `<pre>${esc(e.replace(/\n---\s*$/, ""))}</pre>`).join("") : empty("No drafts yet. soc-draft-queue writes them each weekday at 09:10 Australia/Sydney."))}
${section("calendar", "Calendar", cal ? `<pre>${esc(cal)}</pre>` : (slots.length ? `<pre>${esc(slots.map((s) => s.date + " " + s.time + " | " + s.platform + " | " + s.pillar).join("\n"))}</pre>` + empty("Seeded slots waiting in calendar/inbox.jsonl. The standup gives them ids on its first morning.") : empty("No slots.")))}
${section("voice", "Voice samples", samples ? `<pre>${esc(samples)}</pre>` : empty("No voice file."))}
</main></body></html>`;
writeFileSync(join(here, "index.html"), html, "utf8");
console.log("built index.html", html.length, "bytes");
