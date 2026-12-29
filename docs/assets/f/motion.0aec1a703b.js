/* Pointer parallax and section docks.
   Parallax follows hdr-grade landing/main.js mountHeroParallax (lerp 0.08).
   Docks follow landing/main.js sectionMotion / applyDock, with CSS
   animation-timeline: view() where the browser has it. */
var jobs = [];
var running = false;
var last = 0;

function loop(now) {
  running = false;
  if (document.hidden) return;
  var dt = last ? Math.min(48, now - last) : 16;
  last = now;
  jobs = jobs.filter(function (job) { return job(now, dt) !== false; });
  if (jobs.length) kick();
}
function kick() {
  if (!running && jobs.length && !document.hidden) {
    running = true;
    requestAnimationFrame(loop);
  }
}
export function frame(job) {
  jobs.push(job);
  kick();
}
document.addEventListener("visibilitychange", function () {
  if (!document.hidden) kick();
});

export function mount(flags) {
  var lite = flags.lite;
  var reduce = flags.reduce;
  var fine = matchMedia("(pointer: fine)").matches && !lite && !reduce;

  if (!reduce) {
    var openTimer = setTimeout(function () { document.documentElement.classList.add("is-open"); }, 1200);
    if (document.documentElement.classList.contains("is-still")) clearTimeout(openTimer);
  }

  if (window.CSS && CSS.supports("animation-timeline: view()")) {
    document.documentElement.classList.add("css-docks");
  } else if (!reduce) {
    document.documentElement.classList.add("js-motion");
    var docks = document.querySelectorAll(".dock");
    if ("IntersectionObserver" in window) {
      var io = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) { if (e.isIntersecting) e.target.classList.add("in"); });
      }, { threshold: 0.16 });
      docks.forEach(function (el) { io.observe(el); });
    }
  }

  /* Article cards stay on a one-way reveal. A view() timeline plus
     content-visibility can snap iOS Safari cards back to invisible
     while the first row is still on screen. */
  if (!reduce && document.documentElement.classList.contains("css-docks")) {
    var cards = document.querySelectorAll(".card.dock");
    if (cards.length && "IntersectionObserver" in window) {
      document.documentElement.classList.add("js-card-docks");
      var cardIo = new IntersectionObserver(function (entries) {
        entries.forEach(function (e) {
          if (!e.isIntersecting) return;
          e.target.classList.add("in");
          cardIo.unobserve(e.target);
        });
      }, { threshold: 0.16 });
      cards.forEach(function (el) { cardIo.observe(el); });
    }
  }

  /* Hero parallax. Translate only, inside a 12px gutter, so the piece is not cropped. */
  var shift = document.getElementById("hero-shift");
  var frame = document.getElementById("hero-frame");
  if (shift && frame && fine) {
    var tx = 0, ty = 0, cx = 0, cy = 0, alive = false;
    frame.addEventListener("pointermove", function (e) {
      if (e.pointerType !== "mouse") return;
      var r = frame.getBoundingClientRect();
      tx = (e.clientX - (r.left + r.width / 2)) / r.width;
      ty = (e.clientY - (r.top + r.height / 2)) / r.height;
      if (!alive) { alive = true; step(); }
    });
    frame.addEventListener("pointerleave", function () { tx = 0; ty = 0; });
    function step() {
      cx += (tx - cx) * 0.08;
      cy += (ty - cy) * 0.08;
      shift.style.transform = "translate3d(" + (cx * -10) + "px," + (cy * -8) + "px,0)";
      if (Math.abs(tx - cx) > 0.001 || Math.abs(ty - cy) > 0.001) requestAnimationFrame(step);
      else alive = false;
    }
  }

  if (fine) {
    document.querySelectorAll(".tier-btn, .film-link, .icon-btn").forEach(function (btn) {
      btn.addEventListener("pointerenter", function () { btn._rect = btn.getBoundingClientRect(); });
      btn.addEventListener("pointermove", function (e) {
        if (e.pointerType !== "mouse" || !btn._rect) return;
        var r = btn._rect;
        var x = (e.clientX - (r.left + r.width / 2)) / r.width;
        var y = (e.clientY - (r.top + r.height / 2)) / r.height;
        btn.style.transform = "translate3d(" + (x * 5) + "px," + (y * 3) + "px,0)";
      });
      btn.addEventListener("pointerleave", function () { btn.style.transform = ""; });
    });
    document.querySelectorAll(".card").forEach(function (card) {
      var body = card.querySelector(".card-body");
      card.addEventListener("pointerenter", function () {
        card._rect = card.getBoundingClientRect();
        card.classList.add("is-hot");
      });
      card.addEventListener("pointermove", function (e) {
        if (e.pointerType !== "mouse" || !card._rect) return;
        var r = card._rect;
        var px = (e.clientX - r.left) / r.width;
        var py = (e.clientY - r.top) / r.height;
        card.style.transform = "rotateX(" + ((0.5 - py) * 5) + "deg) rotateY(" + ((px - 0.5) * 7) + "deg)";
        if (body) {
          body.style.setProperty("--sheen-x", (px * 100) + "%");
          body.style.setProperty("--sheen-y", (py * 100) + "%");
        }
      });
      card.addEventListener("pointerleave", function () {
        card.style.transform = "";
        card.classList.remove("is-hot");
      });
    });
  }

  /* Compare slider, ported from hdr-grade landing/main.js bindCompare.
     No knight or orb in this collection has a before frame, so nothing mounts. */
  document.querySelectorAll("[data-compare]").forEach(function (box) {
    var range = box.querySelector("input[type=range]");
    if (!range) return;
    function set(v) { box.style.setProperty("--wipe", v + "%"); }
    range.addEventListener("input", function () { set(range.value); });
    set(range.value || 50);
  });

  document.querySelectorAll("[data-park]").forEach(function (el) {
    if (!("IntersectionObserver" in window)) return;
    var io = new IntersectionObserver(function (entries) {
      entries.forEach(function (e) { el.toggleAttribute("data-parked", !e.isIntersecting); });
    });
    io.observe(el);
  });
}
