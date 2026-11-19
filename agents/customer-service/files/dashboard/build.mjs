// build.mjs  concatenates src into one self contained index.html
// It also embeds a snapshot of the live working files, so the page shows
// what the routines wrote at the moment of the build. Rebuild after any run.
import { readFileSync, writeFileSync, readdirSync, existsSync } from "node:fs";
import { join, dirname } from "node:path";
import { fileURLToPath } from "node:url";

const here = dirname(fileURLToPath(import.meta.url));
const root = join(here, "..");
const src = join(here, "src");
const read = (p) => readFileSync(p, "utf8").replace(/^\uFEFF/, "");
const maybe = (p) => (existsSync(p) ? read(p) : "");
const lines = (p) => maybe(p).split("\n").filter((l) => l.trim()).map((l) => { try { return JSON.parse(l); } catch { return null; } }).filter(Boolean);
const newest = (dir, re) => { const d = join(root, dir); if (!existsSync(d)) return null; const f = readdirSync(d).filter((x) => re.test(x)).sort().pop(); return f ? { name: dir + "/" + f, text: read(join(d, f)) } : null; };

const fold = (rows, key) => { const m = new Map(); for (const r of rows) m.set(r[key], r); return [...m.values()]; };
const data = {
  built: new Date().toISOString(),
  brief: maybe(join(root, "brief-latest.md")),
  board: maybe(join(root, "desk", "DESK-BOARD.md")),
  inbox: lines(join(root, "desk", "inbox.jsonl")).map((x) => ({ title: x.card.title, done_kind: x.card.done_kind, owner: x.card.owner, type: x.card.type })),
  tickets: fold(lines(join(root, "tickets", "tickets.jsonl")), "ticket_id").filter((t) => !["resolved", "dropped", "replied"].includes(t.status)),
  sweep: maybe(join(root, "tickets", "tickets-latest.md")),
  queue: newest("queue", /-(reply|community)\.md$/),
  risk: maybe(join(root, "risk", "at-risk-latest.md")),
  report: newest("report", /^satisfaction-.*\.md$/),
};

const css = read(join(src, "app.css"));
const js = read(join(src, "app.js")).split("/*DATA*/null").join(JSON.stringify(data).split("</").join("<\\/"));
const pages = readdirSync(join(src, "pages"))
  .filter((f) => f.endsWith(".html"))
  .sort()
  .map((f) => read(join(src, "pages", f)))
  .join("\n");

// split/join, not replace: a replacement string containing $& or $1 would be
// interpreted by String.replace and silently mangle the page.
let out = read(join(src, "index.html"));
out = out.split("<!--CSS-->").join(`<style>\n${css}\n</style>`);
out = out.split("<!--PAGES-->").join(pages);
out = out.split("<!--JS-->").join(`<script>\n${js}\n</script>`);

writeFileSync(join(here, "index.html"), out, "utf8");
console.log("built index.html", out.length, "bytes");
