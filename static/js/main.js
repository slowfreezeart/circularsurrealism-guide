/* Deferred module. Theme chrome, counter, search, sound, loupe, and motion. */
var A = window.__ASSETS || {};
var root = document.documentElement;
var reduce = root.classList.contains("is-still");
var lite = root.classList.contains("is-lite");

if (window.__markThemes) window.__markThemes();

document.querySelectorAll("[data-theme-set]").forEach(function (btn) {
  btn.addEventListener("click", function () {
    if (window.__retile) window.__retile(btn.getAttribute("data-theme-set"));
  });
});

var header = document.querySelector(".site-header");
var menuBtn = document.getElementById("nav-menu");
function setMenu(open) {
  if (!header || !menuBtn) return;
  header.classList.toggle("is-menu", open);
  menuBtn.setAttribute("aria-expanded", open ? "true" : "false");
  menuBtn.textContent = open ? "Close" : "Menu";
}
if (menuBtn && header) {
  menuBtn.addEventListener("click", function () { setMenu(!header.classList.contains("is-menu")); });
  document.addEventListener("click", function (e) {
    if (!header.classList.contains("is-menu")) return;
    if (header.contains(e.target)) return;
    setMenu(false);
  });
  document.addEventListener("keydown", function (e) {
    if (e.key === "Escape" && header.classList.contains("is-menu")) setMenu(false);
  });
}
function syncNavHeight() {
  if (!header) return;
  root.style.setProperty("--nav-h", header.offsetHeight + "px");
}
function onScrollFlag() {
  if (header) header.classList.toggle("is-slim", window.scrollY > 24);
  syncNavHeight();
  var top = document.getElementById("to-top");
  if (top) top.classList.toggle("is-on", window.scrollY > 700);
}
document.addEventListener("scroll", onScrollFlag, { passive: true });
window.addEventListener("resize", syncNavHeight);
onScrollFlag();

var toTop = document.getElementById("to-top");
if (toTop) toTop.addEventListener("click", function () {
  window.scrollTo({ top: 0, behavior: reduce ? "auto" : "smooth" });
});

/* Abacus total. Hidden unless a finite count returns. No cookies. */
(function () {
  var el = document.getElementById("visit-counter");
  if (!el || !window.fetch) return;
  var countEl = el.querySelector(".vc-count");
  var labelEl = el.querySelector(".vc-label");
  if (!countEl || !labelEl) return;
  var host = location.hostname;
  var preview = host === "localhost" || host === "127.0.0.1" || host === "::1" || location.protocol === "file:";
  var seen = false;
  try { seen = sessionStorage.getItem("sfb-visit") === "1"; } catch (e) {}
  var op = (preview || seen || navigator.webdriver) ? "get" : "hit";
  var opts = { credentials: "omit", cache: "no-store" };
  var timer = 0;
  if (window.AbortController) {
    var ctrl = new AbortController();
    opts.signal = ctrl.signal;
    timer = setTimeout(function () { ctrl.abort(); }, 4000);
  }
  fetch("https://abacus.jasoncameron.dev/" + op + "/guide.circularsurrealism.com/visits", opts).then(function (r) {
    if (!r.ok) throw new Error("status");
    return r.json();
  }).then(function (d) {
    if (timer) clearTimeout(timer);
    var n = Number(d && d.value);
    if (!isFinite(n) || n < 0) throw new Error("value");
    n = Math.floor(n);
    labelEl.textContent = n === 1 ? "visit" : "visits";
    el.classList.add("is-on");
    el.removeAttribute("aria-hidden");
    if (op === "hit") { try { sessionStorage.setItem("sfb-visit", "1"); } catch (e) {} }
    if (reduce) { countEl.textContent = n.toLocaleString("en-US"); return; }
    var start = performance.now();
    function tick(now) {
      var t = Math.min(1, (now - start) / 600);
      var eased = 1 - Math.pow(1 - t, 3);
      countEl.textContent = Math.round(n * eased).toLocaleString("en-US");
      if (t < 1) requestAnimationFrame(tick);
    }
    requestAnimationFrame(tick);
  }).catch(function () {
    if (timer) clearTimeout(timer);
    el.classList.remove("is-on");
  });
})();

document.querySelectorAll(".prompt .copy").forEach(function (b) {
  b.addEventListener("click", function () {
    var code = b.parentElement.querySelector("code");
    var text = code ? code.innerText : "";
    (navigator.clipboard ? navigator.clipboard.writeText(text) : Promise.reject()).then(function () {
      b.textContent = "Copied";
      setTimeout(function () { b.textContent = "Copy"; }, 1500);
    }, function () { b.textContent = "Select and copy"; });
  });
});

(function () {
  var f = document.querySelector(".tier-float");
  var blocks = document.querySelectorAll(".tiers");
  if (!f || !blocks.length || !("IntersectionObserver" in window)) return;
  f.hidden = false;
  var seen = 0;
  var io = new IntersectionObserver(function (es) {
    es.forEach(function (e) { seen += e.isIntersecting ? 1 : -1; if (seen < 0) seen = 0; });
    upd();
  });
  blocks.forEach(function (b) { io.observe(b); });
  function upd() { f.classList.toggle("on", window.scrollY > window.innerHeight * 0.9 && seen === 0); }
  window.addEventListener("scroll", upd, { passive: true });
  f.addEventListener("click", function (ev) {
    var t = document.getElementById("guides");
    if (t) { ev.preventDefault(); t.scrollIntoView({ behavior: reduce ? "auto" : "smooth" }); history.replaceState(null, "", "#guides"); }
  });
})();

if (!("animationTimeline" in document.documentElement.style) && !CSS.supports("animation-timeline", "scroll()")) {
  var bar = document.getElementById("progress");
  if (bar) {
    var ticking = false;
    function paint() {
      ticking = false;
      var max = document.documentElement.scrollHeight - window.innerHeight;
      bar.style.transform = "scaleX(" + (max > 0 ? window.scrollY / max : 0) + ")";
    }
    document.addEventListener("scroll", function () {
      if (!ticking) { ticking = true; requestAnimationFrame(paint); }
    }, { passive: true });
    paint();
  }
}

(function () {
  var toc = document.querySelector(".toc");
  if (!toc) return;
  var links = [].slice.call(toc.querySelectorAll("a"));
  var heads = links.map(function (a) { return document.getElementById(a.getAttribute("href").slice(1)); });
  var tops = [];
  function measure() {
    tops = heads.map(function (h) { return h ? h.getBoundingClientRect().top + window.scrollY : 0; });
  }
  measure();
  if (window.ResizeObserver) new ResizeObserver(measure).observe(document.body);
  var active = -1;
  function update() {
    var y = window.scrollY + 120;
    var next = 0;
    for (var i = 0; i < tops.length; i++) if (heads[i] && tops[i] <= y) next = i;
    if (next === active) return;
    active = next;
    links.forEach(function (a, i) { a.classList.toggle("is-active", i === next); });
  }
  document.addEventListener("scroll", update, { passive: true });
  update();
})();

document.querySelectorAll(".prose h2[id], .prose h3[id]").forEach(function (h) {
  var btn = document.createElement("button");
  btn.type = "button";
  btn.className = "copy-link";
  btn.textContent = "Copy link";
  btn.addEventListener("click", function () {
    var url = location.origin + location.pathname + "#" + h.id;
    (navigator.clipboard ? navigator.clipboard.writeText(url) : Promise.reject()).then(function () {
      var toast = document.getElementById("toast");
      if (!toast) return;
      toast.hidden = false;
      toast.textContent = "Link copied";
      clearTimeout(btn._t);
      btn._t = setTimeout(function () { toast.hidden = true; }, 1600);
    }, function () {});
  });
  h.appendChild(btn);
});

document.addEventListener("click", function (e) {
  var a = e.target.closest && e.target.closest(".card > a");
  if (!a) return;
  var img = a.querySelector("img");
  if (img) img.style.viewTransitionName = "guide-cover";
});

if (matchMedia("(pointer: fine)").matches && !lite) {
  document.addEventListener("pointerover", function (e) {
    var a = e.target.closest && e.target.closest("a[href]");
    if (!a || a.dataset.prefetched) return;
    var href = a.getAttribute("href") || "";
    if (href.charAt(0) !== "/" || href.indexOf("//") === 0) return;
    a.dataset.prefetched = "1";
    var link = document.createElement("link");
    link.rel = "prefetch";
    link.href = href;
    document.head.appendChild(link);
  }, { passive: true });
}

var searchLoaded = null;
document.getElementById("search-open").addEventListener("click", function () {
  setMenu(false);
  if (!searchLoaded) searchLoaded = import(A.search);
  searchLoaded.then(function (m) { m.open(); });
});
document.addEventListener("keydown", function (e) {
  var tag = (e.target.tagName || "").toLowerCase();
  if (e.key === "/" && tag !== "input" && tag !== "textarea") {
    e.preventDefault();
    document.getElementById("search-open").click();
  }
  var keys = ["ArrowUp", "ArrowUp", "ArrowDown", "ArrowDown", "ArrowLeft", "ArrowRight", "ArrowLeft", "ArrowRight", "b", "a"];
  window.__konami = window.__konami || [];
  window.__konami.push(e.key);
  if (window.__konami.length > keys.length) window.__konami.shift();
  if (keys.every(function (k, i) { return window.__konami[i] === k; })) burst();
});

var brand = document.querySelector(".brand");
var taps = 0;
var tapTimer = 0;
if (brand) brand.addEventListener("click", function (e) {
  taps += 1;
  clearTimeout(tapTimer);
  tapTimer = setTimeout(function () { taps = 0; }, 700);
  if (taps >= 3) { e.preventDefault(); taps = 0; burst(); }
});
function burst() {
  if (reduce) return;
  var n = 14;
  for (var i = 0; i < n; i++) {
    var bit = document.createElement("span");
    bit.className = "burst-bit";
    bit.style.setProperty("--bx", Math.cos((i / n) * Math.PI * 2) * (80 + (i % 3) * 36) + "px");
    bit.style.setProperty("--by", Math.sin((i / n) * Math.PI * 2) * (50 + (i % 4) * 28) + "px");
    bit.innerHTML = '<svg viewBox="0 0 32 32" fill="none" aria-hidden="true"><circle cx="16" cy="16" r="12" stroke="currentColor" stroke-width="1.2"></circle><circle cx="16" cy="16" r="3" fill="currentColor"></circle></svg>';
    document.body.appendChild(bit);
    setTimeout(function (el) { return function () { el.remove(); }; }(bit), 1100);
  }
}

var soundOn = false;
try { soundOn = localStorage.getItem("sfb-sound") === "1"; } catch (e) {}
var soundBtn = document.getElementById("sound-toggle");
var soundMod = null;
function paintSound() {
  soundBtn.setAttribute("aria-pressed", soundOn ? "true" : "false");
  soundBtn.textContent = soundOn ? "Sound on" : "Sound off";
}
paintSound();
soundBtn.addEventListener("click", function () {
  soundOn = !soundOn;
  try { localStorage.setItem("sfb-sound", soundOn ? "1" : "0"); } catch (e) {}
  paintSound();
  if (soundOn) {
    if (!soundMod) soundMod = import(A.sound);
    soundMod.then(function (m) { m.enable(); m.whoosh(); });
  }
});
document.addEventListener("pointerenter", function (e) {
  if (!soundOn) return;
  var el = e.target.closest && e.target.closest("a, button");
  if (!el || el === soundBtn) return;
  if (soundMod) soundMod.then(function (m) { m.tick(); });
}, true);

document.addEventListener("click", function (e) {
  var btn = e.target.closest && e.target.closest("[data-loupe]");
  if (!btn) return;
  import(A.loupe).then(function (m) {
    m.open(btn.getAttribute("data-src"), btn.getAttribute("data-alt") || "", btn.getAttribute("data-href") || "");
  });
});

var needsFilm = document.querySelector("[data-film-slot]") || root.getAttribute("data-hero-film") === "1";
import(A.motion).then(function (motion) {
  motion.mount({ lite: lite, reduce: reduce });
  if (needsFilm) return import(A.film).then(function (film) { film.mount(motion.frame); });
});

if ("serviceWorker" in navigator && location.hostname.endsWith("circularsurrealism.com")) {
  window.addEventListener("load", function () {
    var reg = function () { navigator.serviceWorker.register("/sw.js").catch(function () {}); };
    if (window.requestIdleCallback) requestIdleCallback(reg, { timeout: 4000 });
    else setTimeout(reg, 1500);
  });
}
