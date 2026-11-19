// Sales Employee dashboard. Renders live working files into dashboard/index.html.
// Reads only files inside the kit root. Writes only dashboard/index.html.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";
const root = path.resolve(path.dirname(fileURLToPath(import.meta.url)), "..");
const rd = (p) => { try { return fs.readFileSync(path.join(root, p), "utf8"); } catch { return null; } };
const esc = (s) => String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
const jsonl = (p) => (rd(p) || "").split("\n").filter(Boolean).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
const fold = (rows, key) => { const m = new Map(); for (const r of rows) m.set(key(r), r); return [...m.values()]; };
const prospects = fold(jsonl("crm/prospects.jsonl"), (r) => r.prospect_id);
const contacted = jsonl("crm/contacted.jsonl");
const inbox = jsonl("pipeline/inbox.jsonl");
const runs = jsonl("runlog.jsonl").slice(-15).reverse();
const queues = fs.existsSync(path.join(root, "queue")) ? fs.readdirSync(path.join(root, "queue")).filter((f) => f.endsWith(".md")).sort().reverse() : [];
const unsent = contacted.filter((c) => c.status === "queued" && !c.sent_on).length;
const sched = (rd("SCHEDULE.md") || "").split("\n").filter((l) => /^\| `sales-[a-z-]+` \| `/.test(l));
const brief = rd("brief-latest.md");
const sec = (t, body) => `<section><h2>${esc(t)}</h2>${body}</section>`;
const table = (heads, rows) => `<table><tr>${heads.map((h) => `<th>${esc(h)}</th>`).join("")}</tr>${rows.map((r) => `<tr>${r.map((c) => `<td>${esc(c ?? "")}</td>`).join("")}</tr>`).join("")}</table>`;
const html = `<!doctype html><html><head><meta charset="utf-8"><title>Sales Employee</title>
<style>body{font-family:system-ui,sans-serif;margin:24px;max-width:1200px;color:#1b1b1b}h1{margin:0 0 4px}small{color:#666}section{margin:24px 0}table{border-collapse:collapse;font-size:14px}td,th{border:1px solid #ddd;padding:6px;text-align:left;vertical-align:top}th{background:#f4f4f4}.pill{display:inline-block;padding:2px 8px;border-radius:10px;background:#fde68a}pre{background:#f7f7f7;padding:12px;white-space:pre-wrap}</style></head><body>
<h1>Sales Employee</h1><small>Built from live files in ${esc(root)} at ${esc(new Date().toString())}. Nothing here has been sent.</small>
${sec("Waiting on you", `<p><span class="pill">Unsent drafts in queue files: ${unsent}</span> (folded from crm/contacted.jsonl). Mailbox drafts: none, no mailbox connected.</p><ul>${queues.map((q) => `<li>queue/${esc(q)}</li>`).join("")}</ul>`)}
${sec("Morning brief", brief ? `<pre>${esc(brief)}</pre>` : "<p>No brief yet. sales-desk-standup writes brief-latest.md on its first weekday run.</p>")}
${sec("Qualified list (folded crm/prospects.jsonl)", table(["contact", "name", "company", "status", "passed", "failed", "evidence", "source"], prospects.map((p) => [p.contact_id, p.name, p.company, p.status, (p.tests_passed || []).join(", "), (p.tests_failed || []).join(", "), p.evidence, p.source_url])))}
${sec("Cards waiting to be folded (pipeline/inbox.jsonl)", table(["title", "type", "done kind", "owner"], inbox.map((c) => [c.card.title, c.card.type, c.card.done_kind, c.card.owner])))}
${sec("Schedule (SCHEDULE.md, Australia/Sydney)", `<pre>${esc(sched.join("\n"))}</pre>`)}
${sec("Recent runs (runlog.jsonl)", table(["routine", "period", "status", "notes"], runs.map((r) => [r.routine, r.period, r.status, r.notes])))}
</body></html>`;
fs.writeFileSync(path.join(root, "dashboard", "index.html"), html);
console.log("dashboard: wrote dashboard/index.html");
