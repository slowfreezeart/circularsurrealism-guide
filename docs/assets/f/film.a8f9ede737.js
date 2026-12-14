/* Scroll copies scrub the home stage and the hero.
   Originals play only after a tap on Play with sound.
   Nothing heavy is attached to an end figure until that tap.
   Smoothing matches the house film scrub: shown += (target - shown) * (1 - exp(-dt / tau)). */
var TAU = 140;
var live = null;
var frameFn = null;

function filmFor(slot) {
  var kind = slot.getAttribute("data-film-slot");
  if (kind === "hero") return window.__heroFilm;
  if (slot.id === "end-piece") return window.__articleFilm;
  return window.__filmChoice;
}

function soundButton(slot, pressed) {
  var btn = slot.querySelector(".film-sound");
  if (!btn) return;
  btn.setAttribute("aria-pressed", pressed ? "true" : "false");
}

function scrubButton(slot, playing) {
  var btn = slot.querySelector(".film-toggle");
  if (!btn) return;
  btn.textContent = playing ? "Pause" : "Play";
  btn.setAttribute("aria-pressed", playing ? "true" : "false");
}

function release(slot) {
  var video = slot.querySelector("video");
  if (video) {
    video.pause();
    video.removeAttribute("src");
    video.removeAttribute("controls");
    video.controls = false;
    video.loop = false;
    video.muted = true;
    video.defaultMuted = true;
    video.load();
  }
  slot.classList.remove("is-playing", "is-sound");
  delete slot.dataset.scrubbing;
  delete slot.dataset.sound;
  scrubButton(slot, false);
  soundButton(slot, false);
  if (live === slot) live = null;
}

function bindScrub(slot, video, frame) {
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
  shown = slot._target;
  if (video.dataset.scrubBound !== "1") {
    video.dataset.scrubBound = "1";
    video.addEventListener("loadeddata", function () {
      if (slot.dataset.sound === "1") return;
      slot.classList.add("is-playing");
    });
  }
  frame(function (now, dt) {
    if (slot.dataset.sound === "1" || live !== slot) return false;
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

function armScroll(slot, frame) {
  var kind = slot.getAttribute("data-film-slot");
  if (kind !== "scrub" && kind !== "hero") return;
  if (slot.dataset.sound === "1") return;
  var film = filmFor(slot);
  if (!film || !film.scroll) return;
  if (live && live !== slot) release(live);
  var video = slot.querySelector("video");
  if (!video) return;
  video.loop = false;
  video.muted = true;
  video.defaultMuted = true;
  video.playsInline = true;
  video.setAttribute("playsinline", "");
  video.removeAttribute("controls");
  video.controls = false;
  if (video.getAttribute("src") !== film.scroll) {
    video.preload = "auto";
    video.src = film.scroll;
    delete slot.dataset.scrubbing;
  }
  live = slot;
  if (slot.dataset.scrubbing === "1") {
    scrubButton(slot, true);
    return;
  }
  video.pause();
  slot.dataset.scrubbing = "1";
  bindScrub(slot, video, frame);
  scrubButton(slot, true);
}

function restoreScroll(slot) {
  var video = slot.querySelector("video");
  delete slot.dataset.sound;
  slot.classList.remove("is-sound", "is-playing");
  soundButton(slot, false);
  if (video) {
    video.pause();
    video.removeAttribute("src");
    video.removeAttribute("controls");
    video.controls = false;
    video.loop = false;
    video.muted = true;
    video.defaultMuted = true;
    video.load();
  }
  if (live === slot) live = null;
  if (!frameFn) return;
  armScroll(slot, frameFn);
}

function playOriginal(slot) {
  if (!slot || slot.getAttribute("data-film-slot") === "hero") return;
  var film = filmFor(slot);
  if (!film || !film.src) return;
  var video = slot.querySelector("video");
  if (!video) return;
  if (slot.dataset.sound === "1" && video.getAttribute("src") === film.src && !video.paused && !video.ended) return;
  if (live && live !== slot) release(live);
  slot.dataset.sound = "1";
  delete slot.dataset.scrubbing;
  video.loop = false;
  video.preload = "auto";
  video.playsInline = true;
  video.setAttribute("playsinline", "");
  if (film.poster) video.poster = film.poster;
  if (video.getAttribute("src") !== film.src) video.src = film.src;
  video.muted = false;
  video.defaultMuted = false;
  video.removeAttribute("muted");
  video.controls = true;
  video.setAttribute("controls", "");
  live = slot;
  slot.classList.add("is-playing", "is-sound");
  soundButton(slot, true);
  scrubButton(slot, false);
  if (video.dataset.soundBound !== "1") {
    video.dataset.soundBound = "1";
    video.addEventListener("ended", function () {
      if (slot.dataset.sound !== "1") return;
      if (slot.getAttribute("data-film-slot") !== "scrub") return;
      var root = document.documentElement;
      if (root.classList.contains("is-still") || root.classList.contains("is-lite")) return;
      restoreScroll(slot);
    });
  }
  var started = video.play();
  if (started && started.catch) {
    started.catch(function () {
      if (slot.dataset.sound !== "1") return;
      slot.classList.remove("is-playing", "is-sound");
      delete slot.dataset.sound;
      soundButton(slot, false);
    });
  }
}

var io = null;

export function mount(frame) {
  frameFn = frame;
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
        if (slot.getAttribute("data-film-slot") === "loop") return;
        if (live && live !== slot) {
          var a = Math.abs(live.getBoundingClientRect().top);
          var b = Math.abs(slot.getBoundingClientRect().top);
          if (b < a) release(live);
          else return;
        }
        armScroll(slot, frame);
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
    var sound = e.target.closest && e.target.closest(".film-sound");
    if (sound) {
      var soundSlot = sound.closest("[data-film-slot]");
      if (soundSlot) playOriginal(soundSlot);
      return;
    }
    var btn = e.target.closest && e.target.closest(".film-toggle");
    if (!btn) return;
    var slot = btn.closest("[data-film-slot]");
    if (!slot) return;
    if (slot.dataset.sound === "1") {
      restoreScroll(slot);
      return;
    }
    if (slot.classList.contains("is-playing") || slot.dataset.scrubbing === "1") release(slot);
    else armScroll(slot, frame);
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
