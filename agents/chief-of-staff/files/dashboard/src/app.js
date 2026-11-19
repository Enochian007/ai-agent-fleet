(function () {
  var KEY = "cos-dashboard";
  var state = {};
  try { state = JSON.parse(localStorage.getItem(KEY) || "{}"); } catch (e) { state = {}; }
  var save = function () { try { localStorage.setItem(KEY, JSON.stringify(state)); } catch (e) {} };
  var tabs = Array.prototype.slice.call(document.querySelectorAll("section.tab"));
  var nav = document.getElementById("tabs");
  var show = function (id) {
    tabs.forEach(function (t) { t.classList.toggle("on", t.id === id); });
    Array.prototype.forEach.call(nav.children, function (b) { b.classList.toggle("on", b.dataset.id === id); });
    state.tab = id; save();
  };
  tabs.forEach(function (t) {
    var b = document.createElement("button");
    b.type = "button"; b.textContent = t.dataset.title; b.dataset.id = t.id;
    b.addEventListener("click", function () { show(t.id); });
    nav.appendChild(b);
  });
  show(state.tab && document.getElementById(state.tab) ? state.tab : tabs[0].id);
  document.getElementById("export").addEventListener("click", function () {
    var blob = new Blob([JSON.stringify(state)], { type: "application/json" });
    var a = document.createElement("a");
    a.href = URL.createObjectURL(blob); a.download = "cos-dashboard.json"; a.click();
  });
  document.getElementById("import").addEventListener("change", function (ev) {
    var f = ev.target.files[0]; if (!f) return;
    var r = new FileReader();
    r.onload = function () { try { state = JSON.parse(r.result); save(); show(state.tab || tabs[0].id); } catch (e) {} };
    r.readAsText(f);
  });
})();
