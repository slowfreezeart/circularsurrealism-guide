/* Minted-film scrub. Poster first. The file is attached only after first
   paint, and only while the section is within one viewport.
   Smoothing matches the house film scrub: shown += (target - shown) * (1 - exp(-dt / tau)). */
var TAU = 140;
var live = null;

function release(slot) {
  var video = slot.querySelector("video");
  if (video) {
    video.pause();
    video.removeAttribute("src");
    video.load();
  }
  slot.classList.remove("is-playing");
  delete slot.dataset.scrubbing;
  var btn = slot.querySelector(".film-toggle");
  if (btn) { btn.textContent = "Play"; btn.setAttribute("aria-pressed", "false"); }
  if (live === slot) live = null;
}

function bindScrub(slot, video, frame) {
  var target = 0;
  var shown = 0;
  var rootTop = 0;
  var span = 1;
  function measure() {
    rootTop = slot.offsetTop;
    span = Math.max(1, slot.offsetHeight - window.innerHeight);
  }
  measure();
  if (slot.dataset.measured !== "1") {
    slot.dataset.measured = "1";
    if (window.ResizeObserver) new ResizeObserver(measure).observe(slot);
  }
  function progress() {
    if (slot.getAttribute("data-film-slot") === "hero") {
      return Math.max(0, Math.min(1, window.scrollY / Math.max(1, window.innerHeight)));
    }
    return Math.max(0, Math.min(1, (window.scrollY - rootTop) / span));
  }
  if (slot.dataset.scroll !== "1") {
    slot.dataset.scroll = "1";
    document.addEventListener("scroll", function () { slot._target = progress(); }, { passive: true });
  }
  slot._target = progress();
  target = slot._target;
  video.addEventListener("loadeddata", function () { slot.classList.add("is-playing"); });
  frame(function (now, dt) {
    if (live !== slot) return false;
    var k = 1 - Math.exp(-dt / TAU);
    shown += ((slot._target || 0) - shown) * k;
    var dur = video.duration;
    if (dur && isFinite(dur) && video.readyState >= 1) {
      var next = Math.max(0, Math.min(dur - 0.05, shown * dur));
      if (Math.abs((video.currentTime || 0) - next) > 0.03) {
        try { video.currentTime = next; } catch (e) {}
      }
    }
    return true;
  });
}

function arm(slot, frame) {
  var film = slot.getAttribute("data-film-slot") === "hero" ? window.__heroFilm : (slot.id === "end-piece" ? window.__articleFilm : window.__filmChoice);
  if (!film) return;
  if (live && live !== slot) release(live);
  var video = slot.querySelector("video");
  if (!video) return;
  if (video.getAttribute("src") !== film.src) {
    video.preload = "auto";
    video.src = film.src;
    delete slot.dataset.scrubbing;
  }
  live = slot;
  var loop = slot.getAttribute("data-film-slot") === "loop";
  if (!loop && slot.dataset.scrubbing === "1") {
    var btnSame = slot.querySelector(".film-toggle");
    if (btnSame) { btnSame.textContent = "Pause"; btnSame.setAttribute("aria-pressed", "true"); }
    return;
  }
  if (loop) {
    video.loop = true;
    var play = video.play();
    if (play && play.then) play.then(function () { slot.classList.add("is-playing"); }).catch(function () {});
  } else {
    video.pause();
    slot.dataset.scrubbing = "1";
    bindScrub(slot, video, frame);
  }
  var btn = slot.querySelector(".film-toggle");
  if (btn) { btn.textContent = "Pause"; btn.setAttribute("aria-pressed", "true"); }
}

var io = null;

export function mount(frame) {
  var reduce = document.documentElement.classList.contains("is-still");
  var lite = document.documentElement.classList.contains("is-lite");
  var slots = [].slice.call(document.querySelectorAll("[data-film-slot]"));

  function ensureHero() {
    if (document.documentElement.getAttribute("data-hero-film") !== "1" || !window.__heroFilm) return;
    var frameEl = document.getElementById("hero-frame");
    if (!frameEl || frameEl.getAttribute("data-film-slot") === "hero") return;
    var video = document.createElement("video");
    video.className = "hero-video";
    video.muted = true;
    video.playsInline = true;
    video.setAttribute("playsinline", "");
    video.preload = "none";
    var shift = document.getElementById("hero-shift");
    if (shift) shift.appendChild(video);
    frameEl.setAttribute("data-film-slot", "hero");
    if (slots.indexOf(frameEl) < 0) slots.push(frameEl);
  }

  function watch() {
    ensureHero();
    if (!("IntersectionObserver" in window)) return;
    io = new IntersectionObserver(function (entries) {
      entries.forEach(function (entry) {
        var slot = entry.target;
        if (!entry.isIntersecting) {
          if (live === slot) release(slot);
          return;
        }
        if (reduce || lite) return;
        if (live && live !== slot) {
          var a = Math.abs(live.getBoundingClientRect().top);
          var b = Math.abs(slot.getBoundingClientRect().top);
          if (b < a) release(live);
          else return;
        }
        arm(slot, frame);
      });
    }, { rootMargin: "100% 0px", threshold: 0.01 });
    slots.forEach(function (slot) { io.observe(slot); });
  }

  function start() {
    var run = function () { watch(); };
    if (window.requestIdleCallback) requestIdleCallback(run, { timeout: 1500 });
    else setTimeout(run, 300);
  }
  if (document.readyState === "complete") start();
  else window.addEventListener("load", start);

  document.addEventListener("click", function (e) {
    var btn = e.target.closest && e.target.closest(".film-toggle");
    if (!btn) return;
    var slot = btn.closest("[data-film-slot]");
    if (!slot) return;
    if (slot.classList.contains("is-playing")) release(slot);
    else arm(slot, frame);
  });

  document.addEventListener("sfb-theme", function () {
    if (live) release(live);
    var hero = document.getElementById("hero-frame");
    if (hero) {
      hero.removeAttribute("data-film-slot");
      var old = hero.querySelector("video");
      if (old) old.remove();
    }
    slots = [].slice.call(document.querySelectorAll("[data-film-slot]"));
    ensureHero();
    if (io) slots.forEach(function (slot) { io.observe(slot); });
  });
}
