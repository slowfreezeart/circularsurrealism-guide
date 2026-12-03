var ready = null;
var active = -1;

function load() {
  if (!ready) {
    ready = fetch(window.__ASSETS.index, { credentials: "omit" }).then(function (r) { return r.json(); });
  }
  return ready;
}

export function open() {
  var dialog = document.getElementById("search-dialog");
  var input = document.getElementById("search-input");
  var list = document.getElementById("search-results");
  var empty = document.getElementById("search-empty");
  if (!dialog || !input) return;
  var form = dialog.querySelector("form");
  if (form && !form.dataset.bound) {
    form.dataset.bound = "1";
    form.addEventListener("submit", function (e) { e.preventDefault(); });
  }
  var closeBtn = document.getElementById("search-close");
  if (closeBtn && !closeBtn.dataset.bound) {
    closeBtn.dataset.bound = "1";
    closeBtn.addEventListener("click", function () { dialog.close(); });
  }
  if (!dialog.open) dialog.showModal();
  input.focus();
  load().then(function (items) { paint(items, input.value, list, empty); });
  if (input.dataset.bound) return;
  input.dataset.bound = "1";
  input.addEventListener("input", function () {
    load().then(function (items) { paint(items, input.value, list, empty); });
  });
  input.addEventListener("keydown", function (e) {
    var links = list.querySelectorAll("a");
    if (e.key === "ArrowDown") { e.preventDefault(); active = Math.min(links.length - 1, active + 1); mark(links); }
    else if (e.key === "ArrowUp") { e.preventDefault(); active = Math.max(0, active - 1); mark(links); }
    else if (e.key === "Enter" && links[active]) { e.preventDefault(); links[active].click(); }
  });
}

function mark(links) {
  for (var i = 0; i < links.length; i++) links[i].classList.toggle("is-active", i === active);
  if (links[active]) links[active].scrollIntoView({ block: "nearest" });
}

function paint(items, q, list, empty) {
  var query = q.trim().toLowerCase();
  active = -1;
  var hits = items.filter(function (item) {
    if (!query) return true;
    var hay = (item.title + " " + item.description + " " + (item.headings || []).join(" ")).toLowerCase();
    return hay.indexOf(query) >= 0;
  }).slice(0, 8);
  list.innerHTML = hits.map(function (item) {
    return '<li><a href="' + item.url + '"><strong>' + escapeHtml(item.title) + '</strong><span>' + escapeHtml(item.description) + '</span></a></li>';
  }).join("");
  if (empty) empty.hidden = hits.length !== 0;
}

function escapeHtml(s) {
  return String(s).replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;");
}
