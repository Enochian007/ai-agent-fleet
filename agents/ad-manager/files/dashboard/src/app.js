// Dashboard script. No network call of any kind. Every figure shown is read
// from DASH_DATA, which the build filled from the ledgers, and carries its path.
(function () {
  var D = DASH_DATA;
  var KEY = "ad-manager-dashboard";
  var store = {};
  try { store = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { store = {}; }
  function save() { try { localStorage.setItem(KEY, JSON.stringify(store)); } catch (e) {} }

  function el(tag, cls, text) { var n = document.createElement(tag); if (cls) n.className = cls; if (text != null) n.textContent = text; return n; }
  function src(p) { return el("div", "src", "source: " + p); }
  function copyBtn(value) {
    var b = el("button", "copy", "Copy");
    b.type = "button";
    b.addEventListener("click", function () {
      var done = function () { b.textContent = "Copied"; setTimeout(function () { b.textContent = "Copy"; }, 1200); };
      if (navigator.clipboard && navigator.clipboard.writeText) { navigator.clipboard.writeText(value).then(done, done); }
      else { var t = document.createElement("textarea"); t.value = value; document.body.appendChild(t); t.select(); try { document.execCommand("copy"); } catch (e) {} document.body.removeChild(t); done(); }
    });
    return b;
  }

  // Tabs
  var pages = Array.prototype.slice.call(document.querySelectorAll("section.page"));
  var nav = document.getElementById("tabs");
  function show(id) {
    pages.forEach(function (p) { p.classList.toggle("active", p.id === id); });
    Array.prototype.forEach.call(nav.children, function (b) { b.setAttribute("aria-selected", b.dataset.id === id ? "true" : "false"); });
    store.tab = id; save();
  }
  pages.forEach(function (p) {
    var b = el("button", null, p.dataset.tab); b.type = "button"; b.dataset.id = p.id;
    b.addEventListener("click", function () { show(p.id); }); nav.appendChild(b);
  });
  show(store.tab && document.getElementById(store.tab) ? store.tab : pages[0].id);

  function cardBox(c, queued) {
    var box = el("div", "card");
    var h = el("h3", null, c.title); h.appendChild(copyBtn(c.title)); box.appendChild(h);
    box.appendChild(el("div", "meta", "type " + c.type + ", owner " + c.owner + ", done kind " + c.done_kind + ", status " + c.status + (queued ? ", queued for the first standup" : "")));
    if (c.blocker) box.appendChild(el("div", "meta blocked", "blocked: " + c.blocker));
    if (c.definition_of_done) box.appendChild(el("div", "meta", "done when: " + c.definition_of_done));
    return box;
  }

  // Plan
  var cards = D.board ? D.board.cards : D.inbox.cards;
  var cardSrc = D.board ? D.board.path : D.inbox.path;
  var pc = document.getElementById("plan-cards");
  pc.appendChild(src(cardSrc + " (" + cards.length + " cards)"));
  cards.forEach(function (c) { pc.appendChild(cardBox(c, !D.board)); });
  var pf = document.getElementById("plan-files");
  Object.keys(D.plan).forEach(function (name) {
    var f = D.plan[name]; var box = el("div", "card");
    box.appendChild(el("h3", null, "plan/" + name + ".md"));
    if (!f.present) { box.appendChild(el("div", "meta", "not written yet")); pf.appendChild(box); return; }
    Object.keys(f.sections).forEach(function (s) {
      var v = f.sections[s] || "(empty)";
      var row = el("div", null); row.appendChild(el("strong", null, s + ": "));
      row.appendChild(el("span", null, v.length > 300 ? v.slice(0, 300) + " ..." : v));
      if (f.sections[s]) row.appendChild(copyBtn(f.sections[s]));
      box.appendChild(row);
    });
    box.appendChild(src(f.path)); pf.appendChild(box);
  });

  // Live and cost
  var lb = document.getElementById("live-body");
  if (D.metrics.rows > 0) {
    document.getElementById("live-empty").style.display = "none";
    lb.appendChild(el("p", null, D.metrics.rows + " metrics rows, latest reporting date " + (D.metrics.dates[0] || "n/a")));
  }
  lb.appendChild(src(D.metrics.path + (D.metrics.present ? " (" + D.metrics.rows + " rows)" : " (not written yet)")));
  var rl = el("div", "card"); rl.appendChild(el("h3", null, "Latest run records"));
  if (D.runlog.last.length === 0) rl.appendChild(el("div", "meta", "no run record yet"));
  D.runlog.last.forEach(function (r) { rl.appendChild(el("div", null, r.routine + ", " + r.period + ", " + r.status)); });
  rl.appendChild(src(D.runlog.path + " (" + D.runlog.rows + " records)")); lb.appendChild(rl);

  // Waiting on you
  var wb = document.getElementById("waiting-body");
  store.notes = store.notes || {};
  cards.filter(function (c) { return c.done_kind === "member-action" && !c.done; }).forEach(function (c) {
    var box = cardBox(c, !D.board);
    var ta = el("textarea"); ta.placeholder = "Your note"; ta.value = store.notes[c.title] || "";
    ta.addEventListener("input", function () { store.notes[c.title] = ta.value; save(); });
    box.appendChild(ta); wb.appendChild(box);
  });
  wb.appendChild(src(cardSrc));

  // Changes
  var cb = document.getElementById("changes-body");
  if (D.change_lists.length === 0) cb.appendChild(el("p", "meta", "No change list yet. The first one is written on a Friday once the metrics ledger holds a week of rows."));
  D.change_lists.forEach(function (p) { var r = el("div", "card", p); r.appendChild(copyBtn(p)); cb.appendChild(r); });
  cb.appendChild(src(D.changes.path + (D.changes.present ? " (" + D.changes.rows + " rows)" : " (not written yet)")));

  // Build sheets
  var bb = document.getElementById("build-body");
  if (D.build_sheets.length === 0) bb.appendChild(el("p", "meta", "No build sheet yet."));
  D.build_sheets.forEach(function (p) { var r = el("div", "card", p); r.appendChild(copyBtn(p)); bb.appendChild(r); });
  bb.appendChild(src("build/ (" + D.build_sheets.length + " files)"));

  // Doctrine
  var db = document.getElementById("doctrine-body");
  db.appendChild(el("pre", null, D.doctrine.text || "not written yet"));
  db.appendChild(src(D.doctrine.path));

  // Footer
  document.getElementById("built").textContent = "built " + D.built_on + " from the kit ledgers";
  document.getElementById("export").addEventListener("click", function () {
    var a = document.createElement("a");
    a.href = URL.createObjectURL(new Blob([JSON.stringify(store, null, 2)], { type: "application/json" }));
    a.download = "ad-manager-dashboard-notes.json"; a.click();
  });
  document.getElementById("import").addEventListener("change", function (ev) {
    var f = ev.target.files[0]; if (!f) return;
    var r = new FileReader();
    r.onload = function () { try { store = JSON.parse(r.result); save(); location.reload(); } catch (e) {} };
    r.readAsText(f);
  });
})();
