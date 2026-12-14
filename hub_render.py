"""HTML shell for the guide hub. Article words stay in the markdown."""
import html
import re

MARK = '<svg class="mark" viewBox="0 0 32 32" fill="none" aria-hidden="true"><circle cx="16" cy="16" r="14.25" stroke="currentColor" stroke-width="0.75"></circle><circle cx="16" cy="16" r="9.5" stroke="currentColor" stroke-width="0.75" opacity="0.7"></circle><circle cx="16" cy="16" r="4.5" stroke="currentColor" stroke-width="0.9"></circle><circle cx="16" cy="16" r="1.4" fill="currentColor"></circle></svg>'

HERO_SIZES = "(max-width: 800px) 100vw, 62vw"
ARTICLE_SIZES = "(max-width: 820px) 100vw, 820px"
CARD_SIZES = "(max-width: 719px) calc(100vw - 34px), calc((min(1180px, 100vw - 32px) - 26px) / 2)"


def picture(p, alt, sizes, eager=False, cls="", vt=False):
    if not p:
        return ""
    lazy = ' fetchpriority="high" decoding="auto"' if eager else ' loading="lazy" decoding="async"'
    klass = f' class="{cls}"' if cls else ""
    style = ' style="view-transition-name:guide-cover"' if vt else ""
    return (f'<picture><source type="image/avif" srcset="{p["av"]}" sizes="{sizes}">'
            f'<source type="image/webp" srcset="{p["wv"]}" sizes="{sizes}">'
            f'<img{klass} src="{p["j"]}" alt="{html.escape(alt, quote=True)}" width="{p["w"]}" height="{p["h"]}"{lazy}{style}></picture>')


def preload(p, sizes):
    if not p:
        return ""
    return f'<link rel="preload" as="image" type="image/avif" imagesrcset="{p["av"]}" imagesizes="{sizes}" fetchpriority="high">'


def figure(p, alt, eager=False):
    cap = html.escape(alt)
    return f'<figure>{picture(p, alt, ARTICLE_SIZES, eager, vt=eager)}<figcaption>{cap}</figcaption></figure>'


def kinetic(text):
    words = text.split(" ")
    spans = "".join(f"<span>{html.escape(word)}</span> " for word in words).strip()
    return f'<h1 class="kinetic" aria-label="{html.escape(text)}">{spans}</h1>'


def fold_faq(body):
    parts = re.split(r"(?=<h2\b)", body)
    out = []
    for part in parts:
        m = re.match(r"<h2([^>]*)>(.*?)</h2>", part, re.S)
        label = re.sub(r"<.*?>", "", m.group(2)).strip().lower() if m else ""
        if label == "faq":
            out.append(f'<details class="fold"><summary>{m.group(0)}</summary>{part[m.end():]}</details>')
        else:
            out.append(part)
    return "".join(out)


def insert_chapter(body):
    idxs = [m.start() for m in re.finditer(r"<h2\b", body)]
    slot = '<figure class="chapter dock" id="chapter"><script>document.write(window.__chapterHTML||"")</script></figure>\n'
    if len(idxs) < 2:
        return body + slot
    mid = idxs[len(idxs) // 2]
    return body[:mid] + slot + body[mid:]


def headings(body):
    found = []
    for hid, inner in re.findall(r'<h2 id="([^"]+)"[^>]*>(.*?)</h2>', body, re.S):
        text = re.sub(r"<.*?>", "", inner)
        text = html.unescape(text).strip()
        if text:
            found.append((hid, text))
    return found


def toc(items):
    if not items:
        return ""
    lis = "".join(f'<li><a href="#{html.escape(hid)}">{html.escape(text)}</a></li>' for hid, text in items)
    return f'<details class="toc"><summary>On this page</summary><ol>{lis}</ol></details>'


def related(items):
    if not items:
        return ""
    lis = "".join(f'<li><a href="/{html.escape(slug)}/">{html.escape(title)}</a></li>' for slug, title in items)
    return f'<aside class="related"><h2>Related guides</h2><ul>{lis}</ul></aside>'


def card(slug, title, description, date, info):
    e = html.escape
    media = picture(info, "", CARD_SIZES) if info else '<div class="card-media" data-cover-fallback><script>document.write(window.__cardFallback||"")</script></div>'
    return (f'<li class="card dock"><a href="/{e(slug)}/"><div class="card-media">{media}</div>'
            f'<div class="card-body"><h2>{e(title)}</h2><p class="card-meta">Slowfreeze · {e(date)}</p>'
            f'<span class="more">Read the article →</span></div></a>'
            f'<details class="preview"><summary>Preview</summary><p>{e(description)}</p></details></li>')


def document(page, title, desc, canonical, og_img, og_type, extra, main, shell):
    e = html.escape
    og = f'<meta property="og:image" content="{e(og_img)}">\n<meta name="twitter:image" content="{e(og_img)}">' if og_img else ""
    end = f' data-end="{shell["end"]}"' if shell.get("end") else ""
    assets = shell["assets"]
    js = assets["js"]
    fonts = assets["fonts"]
    asset_json = ('{"motion":"%s","film":"%s","search":"%s","sound":"%s","loupe":"%s","index":"%s"}'
                  % (js["motion"], js["film"], js["search"], js["sound"], js["loupe"], shell["index"]))
    # Guide pages keep this float. Film stories pass sales False so the line is absent.
    sales_float = '<a class="tier-float" href="#guides" hidden>Guides from $19</a>\n' if shell.get("sales", True) else ""
    return f"""<!doctype html>
<html lang="{e(shell["lang"])}" data-page="{e(page)}"{end}>
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
<link rel="canonical" href="{e(canonical)}">
<meta property="og:type" content="{e(og_type)}">
<meta property="og:site_name" content="{e(shell["site"])}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{e(canonical)}">
{og}
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{e(title)}">
<meta name="twitter:description" content="{e(desc)}">
<meta name="theme-color" content="#0d0b08">
<meta name="p:domain_verify" content="8b572280ec21d7344ce35e3d0566f415"/>
<link rel="icon" type="image/png" sizes="32x32" href="/favicon-32.png">
<link rel="icon" type="image/png" sizes="16x16" href="/favicon-16.png">
<link rel="icon" href="/favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="/favicon.svg">
<link rel="apple-touch-icon" sizes="180x180" href="/circular-surrealism-icon.png">
<link rel="preload" href="{fonts["syne"]}" as="font" type="font/woff2" crossorigin>
<link rel="preload" href="{fonts["outfit"]}" as="font" type="font/woff2" crossorigin>
{shell.get("preload", "")}
<style>{assets["critical"]}</style>
<link rel="preload" href="{assets["css"]}" as="style" onload="this.onload=null;this.rel='stylesheet'">
<noscript><link rel="stylesheet" href="{assets["css"]}"></noscript>
{extra}
<script>{shell["boot"]}</script>
</head>
<body>
<a class="skip" href="#main">Skip to content</a>
<div class="atmosphere-field" aria-hidden="true"></div>
<div class="opening" aria-hidden="true"><div class="opening-wash"></div><div class="opening-mark"><div class="opening-ring"></div>{MARK}</div></div>
<header class="site-header">
<div class="progress" id="progress"></div>
<div class="bar wrap">
<a class="brand" href="/">{MARK}<span class="wordmark">Slowfreeze Builds</span></a>
<div class="nav-tools">
<p class="visit-counter" id="visit-counter" aria-hidden="true" aria-live="polite"><span class="vc-count"></span> <span class="vc-label"></span></p>
<div class="nav-pop" id="nav-pop">
<nav class="nav" aria-label="Primary"><a href="/">Articles</a><a href="{e(shell["art"])}" rel="noopener">The site</a></nav>
<div class="themes" role="group" aria-label="Theme">
<button type="button" data-theme-set="lagoon" aria-pressed="false">Lagoon</button>
<button type="button" data-theme-set="aureole" aria-pressed="false">Aureole</button>
<button type="button" data-theme-set="noir" aria-pressed="false">Noir</button>
</div>
<button type="button" class="icon-btn" id="search-open">Search</button>
<button type="button" class="icon-btn" id="sound-toggle" aria-pressed="false">Sound off</button>
</div>
<button type="button" class="icon-btn nav-menu" id="nav-menu" aria-expanded="false" aria-controls="nav-pop">Menu</button>
</div>
</div>
<div class="bar-hair" data-park aria-hidden="true"></div>
</header>
{main}
<footer class="site-footer"><div class="wrap">
{shell["footer"]}
</div></footer>
{sales_float}<button type="button" class="to-top" id="to-top" aria-label="Back to top">{MARK}</button>
<dialog class="search-dialog" id="search-dialog" aria-label="Search articles">
<div class="search-head">
<form role="search"><input id="search-input" type="search" placeholder="Search articles" aria-label="Search articles" autocomplete="off"></form>
<button type="button" class="icon-btn" id="search-close">Close</button>
</div>
<p class="search-empty" id="search-empty" hidden>No matches</p>
<ul class="search-results" id="search-results"></ul>
</dialog>
<dialog class="lightbox" id="lightbox" aria-label="Artwork">
<button type="button" class="lb-close" id="lb-close">Close</button>
<div class="lb-layout"><div class="lb-stage" id="lb-stage" tabindex="0"></div><div class="lb-loupe" id="lb-loupe" hidden></div></div>
<p class="lb-cap" id="lb-cap"></p>
<a id="lb-site" href="{e(shell["art"])}">On the site</a>
</dialog>
<div class="toast" id="toast" role="status" hidden>Link copied</div>
<script>window.__ASSETS={asset_json};</script>
<script type="module" src="{js["main"]}"></script>
</body></html>
"""
