"""Encode collection and article images, hash static files, write the service worker."""
import base64
import hashlib
import io
import json
from pathlib import Path

from PIL import Image

try:
    import pillow_heif
    pillow_heif.register_heif_opener()
except Exception:
    pillow_heif = None

ROOT = Path(__file__).resolve().parent
STATIC = ROOT / "static"
PIECES = json.loads((ROOT / "collection" / "pieces.json").read_text())
FILMS = json.loads((ROOT / "collection" / "films.json").read_text())

OUT = None
FOLDER = None
WIDTHS = (480, 800, 1200, 1600)


def begin(out: Path):
    global OUT, FOLDER
    OUT = out
    FOLDER = out / "assets" / "f"
    (out / "assets" / "c").mkdir(parents=True, exist_ok=True)
    (out / "assets" / "img").mkdir(parents=True, exist_ok=True)
    (out / "assets" / "og").mkdir(parents=True, exist_ok=True)
    FOLDER.mkdir(parents=True, exist_ok=True)


CACHE = ROOT / ".asset-cache"


def _publish(folder: Path, stem: str, ext: str, data: bytes) -> str:
    digest = hashlib.sha256(data).hexdigest()[:10]
    name = f"{stem}.{digest}.{ext}"
    path = folder / name
    cached = CACHE / name
    if not path.exists():
        if cached.exists() and cached.stat().st_size == len(data):
            path.write_bytes(cached.read_bytes())
        else:
            path.write_bytes(data)
            CACHE.mkdir(parents=True, exist_ok=True)
            if not cached.exists():
                cached.write_bytes(data)
    return "/" + path.relative_to(OUT).as_posix()


def _srcset(pairs):
    seen = {}
    for width, url in pairs:
        seen[width] = url
    return ", ".join(f"{seen[w]} {w}w" for w in sorted(seen))


def _save(im, fmt, **kw):
    buf = io.BytesIO()
    im.save(buf, format=fmt, **kw)
    return buf.getvalue()


def _blur(im):
    c = im.copy()
    c.thumbnail((16, 16), Image.Resampling.LANCZOS)
    data = _save(c.convert("RGB"), "WEBP", quality=18, method=0)
    return "data:image/webp;base64," + base64.b64encode(data).decode()


def _kind(slug):
    if slug.startswith("mystic-orb") or slug.startswith("orb-img"):
        return "orb"
    return "knight"


def encode_file(src: Path, stem: str, folder: Path, copy_webp: bool, with_blur: bool):
    stamp = f"{src.resolve()}:{src.stat().st_mtime_ns}:{src.stat().st_size}:{copy_webp}:{with_blur}"
    key = hashlib.sha256(stamp.encode()).hexdigest()[:20]
    meta_path = CACHE / f"{key}.json"
    if meta_path.exists():
        rec = json.loads(meta_path.read_text())
        for url in rec.get("_files", []):
            name = url.rsplit("/", 1)[-1]
            dest = folder / name
            src_cached = CACHE / name
            if not dest.exists() and src_cached.exists():
                dest.write_bytes(src_cached.read_bytes())
        return {k: v for k, v in rec.items() if k != "_files"}
    raw = src.read_bytes()
    im = Image.open(io.BytesIO(raw))
    im.load()
    w, h = im.size
    webps = []
    avifs = []
    if copy_webp and src.suffix.lower() == ".webp":
        webps.append((w, _publish(folder, f"{stem}-{w}", "webp", raw)))
    targets = [tw for tw in WIDTHS if tw < w]
    if not copy_webp:
        targets.append(w)
    if copy_webp and not any(tw >= min(1600, w - 1) for tw in targets) and w > 1600:
        targets.append(1600)
    for tw in targets:
        c = im.copy()
        c.thumbnail((tw, tw * 8), Image.Resampling.LANCZOS)
        ww = c.size[0]
        webps.append((ww, _publish(folder, f"{stem}-{ww}", "webp", _save(c, "WEBP", quality=84, method=4))))
        if pillow_heif is not None:
            avifs.append((ww, _publish(folder, f"{stem}-{ww}", "avif", _save(c, "AVIF", quality=42))))
    if not avifs and webps:
        avifs = webps[:]
    jpg_w = min(1200, w)
    c = im.copy()
    c.thumbnail((jpg_w, jpg_w * 8), Image.Resampling.LANCZOS)
    rgb = c if c.mode == "RGB" else c.convert("RGB")
    jpg = _publish(folder, f"{stem}-jpg", "jpg", _save(rgb, "JPEG", quality=85, optimize=True, subsampling=0))
    full = sorted(webps)[-1][1]
    rec = {"w": w, "h": h, "av": _srcset(avifs), "wv": _srcset(webps), "j": jpg, "full": full}
    if with_blur:
        rec["b"] = _blur(im)
    im.close()
    files = [jpg, full]
    files += [url for _, url in webps + avifs]
    CACHE.mkdir(parents=True, exist_ok=True)
    (CACHE / f"{key}.json").write_text(json.dumps({**rec, "_files": files}))
    return rec


def encode_collection():
    folder = OUT / "assets" / "c"
    catalog = []
    masters = {}
    for piece in PIECES:
        src = ROOT / "assets-src" / "collection" / f"{piece['slug']}.webp"
        if not src.exists():
            continue
        rec = encode_file(src, piece["slug"], folder, True, True)
        rec.update({"s": piece["slug"], "t": piece["theme"], "a": piece["alt"], "k": _kind(piece["slug"]), "href": piece.get("href") or ""})
        masters[piece["slug"]] = src
        catalog.append(rec)
        print("piece", piece["slug"], rec["w"], rec["h"])
    return catalog, masters


def encode_article(src: Path):
    if not src.exists():
        return None
    return encode_file(src, src.stem, OUT / "assets" / "img", False, False)


def publish_static(catalog_for_boot=None):
    fonts = {
        "syne": _publish(FOLDER, "syne", "woff2", (STATIC / "fonts" / "syne-latin.woff2").read_bytes()),
        "outfit": _publish(FOLDER, "outfit", "woff2", (STATIC / "fonts" / "outfit-latin.woff2").read_bytes()),
        "plex400": _publish(FOLDER, "plex400", "woff2", (STATIC / "fonts" / "plex-400-latin.woff2").read_bytes()),
        "plex500": _publish(FOLDER, "plex500", "woff2", (STATIC / "fonts" / "plex-500-latin.woff2").read_bytes()),
    }
    css = (STATIC / "style.css").read_text()
    css = (css.replace("@@SYNE@@", fonts["syne"]).replace("@@OUTFIT@@", fonts["outfit"])
           .replace("@@PLEX400@@", fonts["plex400"]).replace("@@PLEX500@@", fonts["plex500"]))
    start = css.find("/* critical:start */")
    end = css.find("/* critical:end */")
    critical = css[start + len("/* critical:start */"):end].strip() if start >= 0 and end > start else ""
    css_url = _publish(FOLDER, "style", "css", css.encode())
    modules = {}
    for name in ("main", "motion", "film", "search", "sound", "loupe"):
        modules[name] = _publish(FOLDER, name, "js", (STATIC / "js" / f"{name}.js").read_bytes())
    return {"fonts": fonts, "critical": critical, "css": css_url, "js": modules}


def boot_source(catalog, art_url):
    slim_films = [{
        "s": f["slug"],
        "t": f["theme"],
        "title": f["title"],
        "src": f["src"],
        "scroll": f.get("scroll") or "",
        "poster": f["poster"],
        "w": f["w"],
        "h": f["h"],
        "href": f.get("href") or "",
        "mint": f.get("mint") or "",
    } for f in FILMS]
    slim = []
    for rec in catalog:
        slim.append({k: rec[k] for k in ("s", "t", "a", "k", "w", "h", "av", "wv", "j", "full", "b", "href")})
    raw = (STATIC / "js" / "boot.js").read_text()
    payload_pieces = json.dumps(slim, separators=(",", ":"), ensure_ascii=False).replace("<", "\\u003c")
    payload_films = json.dumps(slim_films, separators=(",", ":"), ensure_ascii=False).replace("<", "\\u003c")
    raw = raw.replace("__PIECES__", payload_pieces).replace("__FILMS__", payload_films).replace("__ART_URL__", json.dumps(art_url))
    return raw, len(payload_pieces) + len(payload_films)


def write_search(entries):
    data = json.dumps(entries, separators=(",", ":"), ensure_ascii=False).encode()
    return _publish(FOLDER, "search", "json", data)


def write_sw():
    body = r"""/* Hashed assets are cache-first. HTML is network-first.
   GitHub Pages cannot set cache headers, so the hash in the filename is the cache key.
   This worker does not call clients.claim, so the first view stays uncached. */
const CACHE = "sfb-v1";
self.addEventListener("install", function () {});
self.addEventListener("activate", function (event) {
  event.waitUntil(caches.keys().then(function (keys) {
    return Promise.all(keys.filter(function (k) { return k !== CACHE; }).map(function (k) { return caches.delete(k); }));
  }));
});
self.addEventListener("fetch", function (event) {
  var req = event.request;
  if (req.method !== "GET") return;
  var url = new URL(req.url);
  if (url.origin !== location.origin) return;
  var hashed = /\/assets\/.+\.[a-f0-9]{10}\.\w+$/.test(url.pathname);
  if (hashed) {
    event.respondWith(caches.open(CACHE).then(function (cache) {
      return cache.match(req).then(function (hit) {
        if (hit) return hit;
        return fetch(req).then(function (res) {
          if (res.ok) cache.put(req, res.clone());
          return res;
        });
      });
    }));
    return;
  }
  if (req.mode === "navigate") {
    event.respondWith(fetch(req).catch(function () { return caches.match(req); }));
  }
});
"""
    (OUT / "sw.js").write_text(body)


def og_image(slug, title, knight_path, hub):
    from PIL import ImageDraw, ImageFont
    W, H = 1200, 630
    canvas = Image.new("RGB", (W, H), (12, 10, 6))
    if knight_path and Path(knight_path).exists():
        im = Image.open(knight_path).convert("RGB")
        im.thumbnail((540, 582), Image.Resampling.LANCZOS)
        canvas.paste(im, (36, (H - im.height) // 2))
    draw = ImageDraw.Draw(canvas)
    font = None
    small = None
    for path in ("/tmp/syne.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"):
        if Path(path).exists():
            try:
                font = ImageFont.truetype(path, 42)
                small = ImageFont.truetype(path, 22)
                break
            except Exception:
                font = None
    if font is None:
        font = ImageFont.load_default()
        small = font
    words = title.split()
    lines = []
    line = ""
    for word in words:
        trial = (line + " " + word).strip()
        if len(trial) > 22 and line:
            lines.append(line)
            line = word
        else:
            line = trial
    if line:
        lines.append(line)
    lines = lines[:6]
    y = 150
    for row in lines:
        draw.text((620, y), row, fill=(247, 237, 212), font=font)
        y += 54
    draw.text((620, H - 80), "Slowfreeze Builds", fill=(212, 188, 130), font=small)
    dest = OUT / "assets" / "og" / f"{slug}.jpg"
    canvas.save(dest, "JPEG", quality=85, optimize=True)
    return f"{hub}/assets/og/{slug}.jpg"
