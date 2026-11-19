#!/usr/bin/env node
// dashboard/build.mjs
// Dependency free concatenator. Reads src/index.html as a shell and substitutes
// three markers with the stylesheet, the page partials in sorted filename
// order, and the script. Ledger facts are read here, at build time, and handed
// to the script with their relative ledger path beside every figure.
// Substitution is split and join, never a string replace, so a dollar sign in
// a replacement string can never be interpreted.
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const HERE = path.dirname(fileURLToPath(import.meta.url));
const ROOT = path.resolve(HERE, "..");
const SRC = path.join(HERE, "src");

const strip = (t) => (t.charCodeAt(0) === 0xfeff ? t.slice(1) : t).replace(/^\uFEFF/, "");
const read = (p) => strip(fs.readFileSync(p, "utf8"));
const readIf = (rel) => { try { return read(path.join(ROOT, rel)); } catch { return null; } };
const sub = (text, marker, value) => text.split(marker).join(value);

function jsonl(rel) {
  const t = readIf(rel);
  if (t === null) return { path: rel, present: false, rows: [], bad: 0 };
  const rows = []; let bad = 0;
  for (const line of t.split(/\r?\n/)) {
    if (!line.trim()) continue;
    try { rows.push(JSON.parse(line)); } catch { bad++; }
  }
  return { path: rel, present: true, rows, bad };
}

function sections(rel) {
  const t = readIf(rel);
  if (t === null) return { path: rel, present: false, sections: {} };
  const out = {}; let cur = null;
  for (const line of t.split(/\r?\n/)) {
    const m = /^##\s+(.*)$/.exec(line);
    if (m) { cur = m[1].trim(); out[cur] = []; continue; }
    if (cur && !line.trim().startsWith("<!--")) out[cur].push(line);
  }
  for (const k of Object.keys(out)) out[k] = out[k].join("\n").trim();
  return { path: rel, present: true, sections: out };
}

function listDir(rel, re) {
  try { return fs.readdirSync(path.join(ROOT, rel)).filter((n) => re.test(n)).sort().map((n) => rel + "/" + n); }
  catch { return []; }
}

const inbox = jsonl("board/inbox.jsonl");
const boardText = readIf("board/board.json");
let board = null;
if (boardText !== null) { try { board = JSON.parse(boardText); } catch { board = null; } }

const data = {
  built_on: new Date().toISOString().slice(0, 10),
  board: board ? { path: "board/board.json", cards: board.cards || [] } : null,
  inbox: { path: inbox.path, cards: inbox.rows.map((r) => ({ ...r.card, proposed_by: r.proposed_by, proposed_on: r.proposed_on })), bad: inbox.bad },
  metrics: (() => { const m = jsonl("metrics/daily.jsonl"); return { path: m.path, present: m.present, rows: m.rows.length, bad: m.bad,
    dates: [...new Set(m.rows.map((r) => r.date))].sort().slice(-1) }; })(),
  changes: (() => { const c = jsonl("changes/ledger.jsonl"); return { path: c.path, present: c.present, rows: c.rows.length }; })(),
  change_lists: listDir("changes", /^change-list-.*\.md$/),
  build_sheets: listDir("build", /\.md$/),
  creative_sets: listDir("creative", /^set-/),
  creative_ledger: (() => { const c = jsonl("creative/ledger.jsonl"); return { path: c.path, rows: c.rows.length }; })(),
  runlog: (() => { const r = jsonl("runlog.jsonl"); return { path: r.path, rows: r.rows.length,
    last: r.rows.slice(-5).map((x) => ({ routine: x.routine, period: x.period, status: x.status })) }; })(),
  plan: Object.fromEntries(["offer", "measurement", "positioning", "account-map", "guardrails", "voice", "proof-inventory"]
    .map((n) => [n, sections("plan/" + n + ".md")])),
  doctrine: { path: "creative/doctrine.md", text: readIf("creative/doctrine.md") },
  brief: { path: "brief-latest.md", text: readIf("brief-latest.md") },
};

const shell = read(path.join(SRC, "index.html"));
const css = read(path.join(SRC, "app.css"));
const js = read(path.join(SRC, "app.js"));
const pagesDir = path.join(SRC, "pages");
const pages = fs.readdirSync(pagesDir).filter((n) => n.endsWith(".html")).sort().map((n) => read(path.join(pagesDir, n))).join("\n");

// The data is JSON inside a script block, with the closing sequence escaped.
const dataJs = "const DASH_DATA = " + JSON.stringify(data).split("</").join("<\\/") + ";\n";

let out = shell;
out = sub(out, "<!--CSS-->", "<style>\n" + css + "\n</style>");
out = sub(out, "<!--PAGES-->", pages);
out = sub(out, "<!--JS-->", "<script>\n" + dataJs + js + "\n</script>");
fs.writeFileSync(path.join(HERE, "index.html"), out, "utf8");
console.log("dashboard/index.html built, " + Buffer.byteLength(out) + " bytes");
