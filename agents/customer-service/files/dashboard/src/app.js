const DATA = /*DATA*/null;
const KEY = "csat-desk-dashboard";
const state = JSON.parse(localStorage.getItem(KEY) || "{}");
const $ = (s) => document.querySelector(s);
const esc = (t) => String(t == null ? "" : t).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
const empty = (msg) => `<p class="empty">${esc(msg)}</p>`;

function save() { localStorage.setItem(KEY, JSON.stringify(state)); }
function renderTokens() {
  document.querySelectorAll("[data-template]").forEach((el) => {
    const v = state[el.dataset.template];
    el.textContent = v && v.trim() ? v : "\u00ABnotes\u00BB";
  });
}
document.querySelectorAll("[data-field]").forEach((el) => {
  el.value = state[el.dataset.field] || "";
  el.addEventListener("input", () => { state[el.dataset.field] = el.value; save(); renderTokens(); });
});

async function copyRich(html, text) {
  try {
    await navigator.clipboard.write([
      new ClipboardItem({
        "text/html": new Blob([html], { type: "text/html" }),
        "text/plain": new Blob([text], { type: "text/plain" }),
      }),
    ]);
    return "rich";
  } catch (e) {
    const d = document.createElement("div");
    d.contentEditable = "true";
    d.innerHTML = html;
    d.style.cssText = "position:fixed;left:-9999px;top:0;";
    document.body.appendChild(d);
    const r = document.createRange();
    r.selectNodeContents(d);
    const s = getSelection();
    s.removeAllRanges();
    s.addRange(r);
    document.execCommand("copy");
    s.removeAllRanges();
    d.remove();
    return "fallback";
  }
}

const tabs = [...document.querySelectorAll("section.tab")];
function show(name) {
  tabs.forEach((t) => t.classList.toggle("on", t.dataset.tab === name));
  document.querySelectorAll("#tabs button").forEach((b) => b.classList.toggle("on", b.textContent === name));
}
tabs.forEach((t) => {
  const b = document.createElement("button");
  b.textContent = t.dataset.tab;
  b.addEventListener("click", () => show(t.dataset.tab));
  $("#tabs").appendChild(b);
});

$("#built").textContent = "snapshot of the kit files, built " + DATA.built.slice(0, 16).replace("T", " ") + " UTC";
$("#today-brief").innerHTML = DATA.brief ? `<pre>${esc(DATA.brief)}</pre>` : empty("No brief yet. csat-desk-standup writes the first one at its first scheduled morning run, Monday 2026-10-26 at 07:40 Australia/Sydney.");
$("#today-board").innerHTML = DATA.board ? `<pre>${esc(DATA.board)}</pre>` :
  (DATA.inbox.length ? DATA.inbox.map((c) => `<div class="card"><span class="tag">${esc(c.done_kind)}</span><span class="tag">${esc(c.type)}</span>${esc(c.title)} <span class="empty">owner ${esc(c.owner)}</span></div>`).join("") + empty("These cards are waiting in desk/inbox.jsonl. csat-desk-standup gives them ids and builds the board at its first morning run.") : empty("No cards yet."));
$("#waiting-list").innerHTML = DATA.tickets.length ? DATA.tickets.map((t) => `<div class="card"><span class="tag">${esc(t.severity)}</span><span class="tag">${esc(t.channel)}</span><span class="tag">${esc(t.theme)}</span> observed ${esc(t.observed_on)}<p>"${esc(t.verbatim)}"</p><p class="empty">${esc(t.source_url)}</p></div>`).join("") : empty("No open tickets. csat-inbox-sweep fills this tab every weekday morning at 06:40 Australia/Sydney, first scheduled run Monday 2026-10-26.");
$("#waiting-sweep").innerHTML = DATA.sweep ? `<pre>${esc(DATA.sweep)}</pre>` : empty("No sweep yet.");
if (DATA.queue) {
  const entries = DATA.queue.text.split(/\n(?=## [RP]-\d+)/).filter((e) => /^## [RP]-\d+/.test(e));
  $("#drafts-body").innerHTML = `<p class="empty">${esc(DATA.queue.name)}</p>` + entries.map((e, i) => `<div class="card"><pre>${esc(e)}</pre><button data-copy="${i}" data-mode="plain">Copy plain text</button> <button data-copy="${i}" data-mode="rich">Copy rich text</button> <span class="empty" id="copied-${i}"></span></div>`).join("");
  document.querySelectorAll("[data-copy]").forEach((b) => b.addEventListener("click", async () => {
    const body = entries[+b.dataset.copy].split(/\n\n/).slice(1).join("\n\n");
    const html = body.split(/\n\n/).map((p) => `<p>${esc(p)}</p>`).join("");
    const how = b.dataset.mode === "rich" ? await copyRich(html, body) : (await navigator.clipboard.writeText(body).then(() => "plain", () => copyRich(esc(body), body)));
    $("#copied-" + b.dataset.copy).textContent = "copied (" + how + ")";
  }));
} else {
  $("#drafts-body").innerHTML = empty("No reply queue yet. csat-reply-desk writes one each weekday at 08:20 Australia/Sydney when the sweep has captured a ticket. First scheduled run Monday 2026-10-26.");
}
$("#risk-body").innerHTML = DATA.risk ? `<pre>${esc(DATA.risk)}</pre>` : empty("No accounts flagged. csat-churn-watch fills this tab each weekday at 09:25 Australia/Sydney. Nothing is sold today, so it is expected to stay empty.");
$("#week-body").innerHTML = DATA.report ? `<p class="empty">${esc(DATA.report.name)}</p><pre>${esc(DATA.report.text)}</pre>` : empty("No weekly report yet. csat-satisfaction-report writes the first one on Friday 2026-10-30 at 16:10 Australia/Sydney.");

$("#export").addEventListener("click", () => {
  const a = document.createElement("a");
  a.href = URL.createObjectURL(new Blob([JSON.stringify(state, null, 1)], { type: "application/json" }));
  a.download = "csat-dashboard-notes.json";
  a.click();
});
$("#import").addEventListener("change", (ev) => {
  const f = ev.target.files[0];
  if (!f) return;
  f.text().then((t) => { Object.assign(state, JSON.parse(t)); save(); location.reload(); });
});
renderTokens();
show("Today");
