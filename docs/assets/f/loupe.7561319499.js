/* In-dialog zoom. The pointer stays the system cursor.
   Pan and pinch follow circularsurrealism deep-look.tsx; the loupe is a
   second pane, not a cursor. */
var scale = 1;
var x = 0;
var y = 0;
var drag = null;

export function open(src, alt, href) {
  var dialog = document.getElementById("lightbox");
  var stage = document.getElementById("lb-stage");
  var loupe = document.getElementById("lb-loupe");
  var cap = document.getElementById("lb-cap");
  var site = document.getElementById("lb-site");
  if (!dialog || !stage) return;
  scale = 1; x = 0; y = 0;
  stage.innerHTML = '<img id="lb-img" src="' + src + '" alt="' + alt.replace(/"/g, "&quot;") + '" draggable="false">';
  if (cap) cap.textContent = alt;
  if (site) {
    var ok = href && href !== "https://circularsurrealism.com" && href !== "https://circularsurrealism.com/"
      && (href.indexOf("https://circularsurrealism.com/works/") === 0 || href.indexOf("https://circularsurrealism.com/collections/") === 0);
    if (ok) {
      site.href = href;
      site.hidden = false;
    } else {
      site.removeAttribute("href");
      site.hidden = true;
    }
  }
  if (loupe) {
    loupe.style.backgroundImage = 'url("' + src + '")';
    loupe.hidden = !matchMedia("(pointer: fine)").matches;
  }
  if (!dialog.open) dialog.showModal();
  var img = document.getElementById("lb-img");
  apply(img);
  if (stage.dataset.bound) return;
  stage.dataset.bound = "1";
  stage.addEventListener("pointerdown", function (e) {
    drag = { id: e.pointerId, px: e.clientX, py: e.clientY, x: x, y: y };
    stage.setPointerCapture(e.pointerId);
  });
  stage.addEventListener("pointermove", function (e) {
    if (loupe && !loupe.hidden) {
      var r = stage.getBoundingClientRect();
      var px = (e.clientX - r.left) / r.width;
      var py = (e.clientY - r.top) / r.height;
      loupe.style.backgroundPosition = (px * 100) + "% " + (py * 100) + "%";
    }
    if (!drag || drag.id !== e.pointerId) return;
    x = drag.x + (e.clientX - drag.px);
    y = drag.y + (e.clientY - drag.py);
    apply(document.getElementById("lb-img"));
  });
  stage.addEventListener("pointerup", function () { drag = null; });
  stage.addEventListener("wheel", function (e) {
    e.preventDefault();
    scale = Math.max(1, Math.min(4, scale + (e.deltaY < 0 ? 0.2 : -0.2)));
    apply(document.getElementById("lb-img"));
  }, { passive: false });
  stage.addEventListener("keydown", function (e) {
    if (e.key === "+" || e.key === "=") scale = Math.min(4, scale + 0.2);
    if (e.key === "-" || e.key === "_") scale = Math.max(1, scale - 0.2);
    apply(document.getElementById("lb-img"));
  });
  var pointers = [];
  stage.addEventListener("pointerdown", function (e) {
    pointers.push(e);
  });
  stage.addEventListener("pointerup", function (e) {
    pointers = pointers.filter(function (p) { return p.pointerId !== e.pointerId; });
  });
}

function apply(img) {
  if (!img) return;
  img.style.transform = "translate3d(" + x + "px," + y + "px,0) scale(" + scale + ")";
}

document.getElementById("lb-close").addEventListener("click", function () {
  document.getElementById("lightbox").close();
});
