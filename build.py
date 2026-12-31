#!/usr/bin/env python3
"""Static builder for the article hub (guide.circularsurrealism.com).

Usage:  python build.py            # sync drafts, build into docs/
        python build.py --no-sync  # build only from content/

Output goes to docs/ so GitHub Pages can serve "main branch, /docs folder".
Nothing here publishes or pushes anything.
"""
import hashlib, html, json, re, shutil, subprocess, sys
from pathlib import Path

import markdown
import yaml

import hub_assets
import hub_render

ROOT = Path(__file__).resolve().parent
CONTENT = ROOT / "content"
ASSETS_SRC = ROOT / "assets-src"
STATIC = ROOT / "static"
OUT = ROOT / "docs"
DRAFTS = ROOT.parent / "marketing" / "articles" / "polished"
VISUALS = ROOT.parent / "visuals"

cfg = json.loads((ROOT / "config.json").read_text())
HUB = cfg["hub_url"].rstrip("/")
warnings = []


def sync():
    if not DRAFTS.is_dir():
        return
    for md in DRAFTS.glob("*.md"):
        if md.name.lower() == "readme.md":
            continue
        shutil.copy2(md, CONTENT / md.name)
        for ref in set(re.findall(r"visuals/([\w.-]+\.(?:png|jpg|jpeg))", md.read_text(), flags=re.I)):
            src = VISUALS / ref
            if src.exists():
                shutil.copy2(src, ASSETS_SRC / ref)
            else:
                warnings.append(f"{md.name}: image visuals/{ref} not found")


def parse(path):
    text = path.read_text()
    m = re.match(r"^---\n(.*?)\n---\n(.*)$", text, re.S)
    meta, body = yaml.safe_load(m.group(1)), m.group(2)
    meta["body_md"] = body
    return meta


IMG_CACHE = {}


def image(name):
    if name in IMG_CACHE:
        return IMG_CACHE[name]
    info = hub_assets.encode_article(ASSETS_SRC / name)
    if not info:
        warnings.append(f"missing image {name}")
    IMG_CACHE[name] = info
    return info


MONTHS = "Jan Feb Mar Apr May Jun Jul Aug Sep Oct Nov Dec".split()


def pretty_date(value):
    s = str(value or "")
    if len(s) < 10 or s[4] != "-" or s[7] != "-":
        return ""
    y, m, d = s[:10].split("-")
    return f"{MONTHS[int(m) - 1]} {int(d)}, {y}"


def stable_index(key, n):
    if n <= 0:
        return 0
    return int(hashlib.sha256(key.encode()).hexdigest()[:8], 16) % n


def fill_placeholders(s, where):
    s = s.replace("{{HUB_URL}}/", "/").replace("{{HUB_URL}}", "/")
    for key, val in cfg["links"].items():
        tok = "{{" + key + "}}"
        if tok in s:
            if val:
                s = s.replace(tok, val)
            else:
                warnings.append(f"{where}: {tok} not set in config.json (left as placeholder)")
    return s


FOUNDING_TOKEN = "{{FOUNDING_PRICE_LINE}}"


def founding_line(md_text, where):
    """Replace the {{FOUNDING_PRICE_LINE}} token (at most one per article) from config, or drop it."""
    n = md_text.count(FOUNDING_TOKEN)
    if n > 1:
        warnings.append(f"{where}: {FOUNDING_TOKEN} appears {n} times; only the first is used")
    fp = cfg.get("founding_price", {})
    line = ""
    if fp.get("enabled"):
        line = '<p class="founding">' + html.escape(fp["template"].format(price=fp["price"], limit=fp["limit"])) + "</p>"
        if not fp.get("limit_confirmed_by_user"):
            warnings.append(f"{where}: founding-price line is ON but the limit ({fp['limit']}) is not confirmed by the user")
    md_text = md_text.replace(FOUNDING_TOKEN, line, 1)
    return re.sub(r"^\{\{FOUNDING_PRICE_LINE\}\}\s*$", "", md_text, flags=re.M)


TIER_NOTE = "Written guides, no coding experience necessary, works with any AI website builder."


def guide_url():
    """The House Guide link: with the founding offer code only while founding_price.enabled."""
    fp = cfg.get("founding_price", {})
    url = cfg["links"]["GUIDE_URL"]
    if fp.get("enabled") and fp.get("code"):
        url += ("&" if "?" in url else "?") + "offer_code=" + fp["code"]
    return url


def founding_text():
    fp = cfg.get("founding_price", {})
    if not fp.get("enabled"):
        return None
    t = f"{fp['price']} founding price for the first {fp['limit']} buyers"
    return t + (f", code {fp['code']}" if fp.get("code") else "")


TIERS = [
    {"key": "guide", "name": "The House Guide", "price": "$39", "featured": True, "badge": "Most complete",
     "points": ["21 modules, 115 written lessons", "152-page PDF + EPUB",
                "Deep dives: live data, live counters, catalog and shop, performance, deep zoom, hero and search, gallery, themes and UI",
                "Prompt library (22 prompts), troubleshooting playbook, build diary"],
     "button": "Get The House Guide"},
    {"key": "quick", "name": "Quick Start", "price": "$19",
     "points": ["7 modules, 41 written lessons", "61-page PDF + EPUB",
                "Planning and content, the full performance module, publish, domain, backup, launch review",
                "Prompt library (22 prompts)"],
     "button": "Get Quick Start", "link": "QUICKSTART_URL"},
    {"key": "free", "name": "Performance Checklist", "price": "Free",
     "points": ["12-item checklist", "The full 8-lesson performance module", "14-page PDF"],
     "button": "Get the free checklist", "link": "CHECKLIST_URL"},
]


def tier_link(t):
    return guide_url() if t["key"] == "guide" else cfg["links"][t["link"]]


def tiers_block(heading="Build your own high-end site with AI", eyebrow="The guides", hid="guides"):
    """Full 3-card pricing block, styled after the cards at the end of circularsurrealism.com/articles/the-house."""
    e = html.escape
    out = []
    for t in TIERS:
        ft = founding_text() if t["key"] == "guide" else None
        if ft:
            price = (f'<p class="tier-price"><span class="now">{e(cfg["founding_price"]["price"])}</span>'
                     f'<s class="was" aria-label="regular price {e(t["price"])}">{e(t["price"])}</s></p>'
                     f'<p class="tier-founding">{e(ft)}</p>')
        else:
            price = f'<p class="tier-price"><span class="now">{e(t["price"])}</span></p>'
        badge = f'<span class="tier-badge">{e(t["badge"])}</span>' if t.get("badge") else ""
        lis = "".join(f"<li>{e(x)}</li>" for x in t["points"])
        cls = "tier featured" if t.get("featured") else "tier"
        btn = "tier-btn primary" if t.get("featured") else "tier-btn"
        out.append(f'<div class="{cls}"><div class="tier-top"><h3 class="tier-name">{e(t["name"])}</h3>{badge}</div>{price}'
                   f'<ul class="tier-points">{lis}</ul>'
                   f'<a class="{btn}" href="{e(tier_link(t))}" rel="noopener">{e(t["button"])}</a></div>')
    return (f'<section class="tiers" id="{hid}" aria-labelledby="{hid}-h"><p class="tiers-eyebrow">{e(eyebrow)}</p>'
            f'<h2 class="tiers-h" id="{hid}-h">{e(heading)}</h2>'
            f'<div class="tier-grid">{out[0]}<div class="tier-pair">{out[1]}{out[2]}</div></div>'
            f'<p class="tiers-note">{e(TIER_NOTE)}</p></section>')


FEATURED_SIZES = "(max-width: 719px) calc(100vw - 34px), 50vw"
ADDON_SIZES = "(max-width: 719px) calc(100vw - 34px), (max-width: 1099px) 44vw, 29vw"


def products_block():
    """Home section for the template and its add-ons. One products.json entry is one card."""
    path = ROOT / "products.json"
    if not path.exists():
        warnings.append("products.json missing; template section left out")
        return ""
    data = json.loads(path.read_text())
    products = data.get("products") or []
    if not products:
        return ""
    section = data["section"]
    e = html.escape
    cards = []
    for p in products:
        info = image(p["image"])
        if not info:
            raise SystemExit(f"product image missing: {p.get('image')}")
        sizes = FEATURED_SIZES if p.get("featured") else ADDON_SIZES
        media = hub_render.picture(info, p.get("alt") or "", sizes)
        price = f'<p class="tier-price"><span class="now">{e(p["price"])}</span>'
        if p.get("was"):
            price += f'<s class="was" aria-label="regular price {e(p["was"])}">{e(p["was"])}</s>'
        price += "</p>"
        if p.get("price_note"):
            price += f'<p class="tier-founding">{e(p["price_note"])}</p>'
        summary = f'<p class="product-summary">{e(p["summary"])}</p>' if p.get("summary") else ""
        lis = "".join(f"<li>{e(x)}</li>" for x in p.get("points") or [])
        cls = "tier product featured" if p.get("featured") else "tier product"
        btn = "tier-btn primary" if p.get("featured") else "tier-btn"
        cards.append(
            f'<div class="{cls}"><div class="product-media">{media}</div>'
            f'<div class="product-copy">'
            f'<p class="product-kicker">{e(p.get("kicker") or "")}</p>'
            f'<div class="tier-top"><h3 class="tier-name">{e(p["name"])}</h3></div>'
            f"{price}{summary}<ul class=\"tier-points\">{lis}</ul>"
            f'<a class="{btn}" href="{e(p["href"])}" rel="noopener">{e(p["button"])}</a>'
            f'</div></div>'
        )
    sid = section["id"]
    return (
        f'<section class="tiers products" id="{e(sid)}" aria-labelledby="{e(sid)}-h">'
        f'<p class="tiers-eyebrow">{e(section["eyebrow"])}</p>'
        f'<h2 class="tiers-h" id="{e(sid)}-h">{e(section["heading"])}</h2>'
        f'<div class="tier-grid">{"".join(cards)}</div>'
        f'<p class="tiers-note">{e(section["note"])}</p></section>'
    )


def tiers_bar():
    """Compact version for the top of each article: one slim row, links straight to each product."""
    e = html.escape
    g, q, f = TIERS
    ft = founding_text()
    gprice = f'{cfg["founding_price"]["price"]} <s>{g["price"]}</s>' if ft else g["price"]
    return (f'<aside class="tier-bar" aria-label="The guides"><span class="tb-label">The guides</span>'
            f'<a class="tb-item tb-main" href="{e(tier_link(g))}" rel="noopener">{e(g["name"])} <b>{gprice}</b></a>'
            f'<a class="tb-item" href="{e(tier_link(q))}" rel="noopener">{e(q["name"])} <b>{q["price"]}</b></a>'
            f'<a class="tb-item" href="{e(tier_link(f))}" rel="noopener">Checklist <b>{f["price"]}</b></a>'
            f'<a class="tb-more" href="#guides">Compare &darr;</a>'
            + (f'<span class="tb-founding">{e(ft)}</span>' if ft else "") + '</aside>')


def place_tiers(h):
    """Slim bar after the 1st paragraph; full cards replace the link list (and founding line) under 'Go further'."""
    ps = [m.end() for m in re.finditer(r"</p>", h)]
    first_h2 = h.find("<h2")
    cut = ps[0] if ps else 0
    if first_h2 != -1 and cut > first_h2:
        cut = first_h2
    h = h[:cut] + "\n" + tiers_bar() + "\n" + h[cut:]
    i = h.find('id="go-further"')
    if i != -1:
        rest = h[i:]
        rest = re.sub(r'<p class="founding">.*?</p>', "", rest, count=1, flags=re.S)
        new, n = re.subn(r"<ul>.*?</ul>", lambda m: tiers_block(), rest, count=1, flags=re.S)
        if n:
            return h[:i] + new
    warnings.append("article has no 'Go further' link list; full tier cards appended at the end")
    return h + tiers_block()


def is_film_story(meta):
    """layout: film-story opts out of the guide sales blocks.

    series is already used by guide articles (for example "0 to 100"), so it
    cannot be the switch. On a film story it only sets the eyebrow and the
    sibling cards.
    """
    return str(meta.get("layout") or "").strip() == "film-story"


def film_label(meta):
    series = str(meta.get("series") or "").strip()
    if series:
        return f"{series} short film"
    return "Short film"


def film_watch(url, where):
    href = str(url or "").strip()
    if not href:
        warnings.append(f"{where}: film-story is missing tl_url")
        return ""
    e = html.escape
    return (
        '<aside class="author-box" aria-label="Watch the film">\n'
        '<p class="author-eyebrow">Watch the film</p>\n'
        '<p>The full short film is on Transient Labs.</p>\n'
        f'<p class="film-links"><a class="film-link" href="{e(href, quote=True)}" rel="noopener">Watch the film on Transient Labs</a></p>\n'
        '</aside>\n'
    )


def film_series_html(slug, meta, arts):
    """Cards for other film stories in the same series. Omitted when there are none."""
    series = str(meta.get("series") or "").strip()
    if not series:
        return ""
    sibs = []
    for other, item in arts.items():
        if other == slug or not is_film_story(item):
            continue
        if str(item.get("series") or "").strip() != series:
            continue
        sibs.append(item)
    if not sibs:
        return ""

    def sort_key(item):
        try:
            part = int(item.get("series_part"))
        except (TypeError, ValueError):
            part = 10 ** 9
        return (part, item.get("slug") or "")

    sibs.sort(key=sort_key)
    cards = []
    for item in sibs:
        cover = image(Path(item["og_image"]).name) if item.get("og_image") else None
        cards.append(hub_render.card(item["slug"], item["h1"], item["description"], pretty_date(item.get("published")), cover))
    heading = f"More {series} short films"
    return f'<h2 class="list-h">{html.escape(heading)}</h2>\n<ul class="cards">\n{"".join(cards)}\n</ul>\n'


def film_index_section(cards):
    """Own index block. Empty when there are no film stories, so the home page is unchanged."""
    if not cards:
        return ""
    return '<h2 class="list-h">Short films</h2>\n<ul class="cards">\n' + "".join(cards) + "\n</ul>\n"


def split_order(order, arts):
    guides = [s for s in order if not is_film_story(arts[s])]
    films = [s for s in order if is_film_story(arts[s])]
    return guides, films


def guide_neighbors(slugs, i, arts):
    neighbors = []
    slug = slugs[i]
    for j in (i - 1, i + 1, i - 2, i + 2):
        if 0 <= j < len(slugs) and slugs[j] != slug:
            neighbors.append((slugs[j], arts[slugs[j]]["h1"]))
        if len(neighbors) == 3:
            break
    return neighbors


def article_main(a, body, heads, slot, neighbors, arts):
    """Return (main html, sales_float). Guide markup matches the previous template."""
    if not is_film_story(a):
        main = f"""<main id="main" class="article"><div class="wrap">
<p class="eyebrow"><a href="/">Slowfreeze Builds</a> · Case study: circularsurrealism.com</p>
<h1>{html.escape(a['h1'])}</h1>
<p class="dek">{html.escape(a['description'])}</p>
{hub_render.toc(heads)}
<div class="prose">
{body}
</div>
<figure class="chapter dock" id="end-piece"{slot}><script>document.write(window.__endHTML||"")</script></figure>
{hub_render.related(neighbors)}
{AUTHOR_BOX}</div></main>"""
        return main, True
    watch = film_watch(a.get("tl_url"), a["slug"])
    series = film_series_html(a["slug"], a, arts)
    main = f"""<main id="main" class="article" data-layout="film-story"><div class="wrap">
<p class="eyebrow"><a href="/">Slowfreeze Builds</a> · {html.escape(film_label(a))}</p>
<h1>{html.escape(a['h1'])}</h1>
<p class="dek">{html.escape(a['description'])}</p>
{hub_render.toc(heads)}
<div class="prose">
{body}
</div>
<figure class="chapter dock" id="end-piece"{slot}><script>document.write(window.__endHTML||"")</script></figure>
{watch}{series}{AUTHOR_BOX}</div></main>"""
    return main, False


def render_article_page(meta, arts, shell, slot="still", neighbors=None):
    """Full article document. Used by the film-story check and the same helpers as build()."""
    slug = meta["slug"]
    body, lcp = render_body(meta["body_md"], slug, sales=not is_film_story(meta))
    body = hub_render.insert_chapter(body)
    heads = hub_render.headings(body)
    body = hub_render.fold_faq(body)
    slot_attr = ' data-film-slot="loop"' if slot == "film" else ""
    main, sales_on = article_main(meta, body, heads, slot_attr, neighbors or [], arts)
    shell = dict(shell)
    shell["sales"] = sales_on
    if lcp and not shell.get("preload"):
        shell["preload"] = hub_render.preload(lcp, hub_render.ARTICLE_SIZES)
    canonical = f"{HUB}/{slug}/"
    return hub_render.document("article", meta["title"], meta["description"], canonical, None, "article", "", main, shell)


def render_body(md_text, where, sales=True):
    if sales:
        md_text = founding_line(md_text, where)
    else:
        md_text = md_text.replace(FOUNDING_TOKEN, "")
    md_text = re.sub(r"^- \[ \] ", "- \u2610 ", md_text, flags=re.M)
    md_text = fill_placeholders(md_text, where)
    h = markdown.markdown(md_text, extensions=["fenced_code", "tables", "toc", "attr_list", "sane_lists"],
                          extension_configs={"toc": {"permalink": False}})
    first = [True]
    lcp = [None]

    def fig(m):
        alt, src = html.unescape(m.group(1)), m.group(2)
        name = src.split("/")[-1]
        r = image(name) if src.startswith("visuals/") else None
        if not r:
            return m.group(0)
        eager = first[0]
        first[0] = False
        if eager:
            lcp[0] = r
        return hub_render.figure(r, alt, eager)

    h = re.sub(r'<p><img alt="([^"]*)" src="([^"]+)" ?/?></p>', fig, h)
    # external links open normally; mark outbound
    h = re.sub(r'<a href="(https?://(?!guide\.circularsurrealism\.com)[^"]+)"', r'<a href="\1" rel="noopener"', h)
    # code blocks become prompt cards
    h = h.replace("<pre><code>", '<div class="prompt"><span class="prompt-label">Prompt</span><button class="copy" type="button">Copy</button><pre><code>').replace("</code></pre>", "</code></pre></div>")
    h = re.sub(r"<table\b[^>]*>.*?</table>", lambda m: f'<div class="table-scroll">{m.group(0)}</div>', h, flags=re.S)
    if sales:
        h = place_tiers(h)
    return h, lcp[0]


# Entity graph (from /workspace/course/seo/guide.circularsurrealism.com-home.jsonld.json).
PERSON_ID = "https://circularsurrealism.com/#slowfreeze"
ORG_ID = f"{HUB}/#org"
WEBSITE_ID = f"{HUB}/#website"
LOGO = {"@type": "ImageObject", "url": f"{HUB}/circular-surrealism-icon.png"}
PERSON_SAMEAS = ["https://x.com/Slowfreeze98", "https://www.transient.xyz/@slowfreeze", "https://opensea.io/Slowfreeze"]
ABOUT_URL = cfg["art_site_url"].rstrip("/") + "/about"


def home_graph():
    return {"@context": "https://schema.org", "@graph": [
        {"@type": "WebSite", "@id": WEBSITE_ID, "url": f"{HUB}/", "name": cfg["site_name"],
         "alternateName": "Circular Surrealism · Build Notes", "inLanguage": cfg["lang"],
         "publisher": {"@id": ORG_ID}, "author": {"@id": PERSON_ID}},
        {"@type": "Organization", "@id": ORG_ID, "name": cfg["site_name"], "url": f"{HUB}/", "logo": LOGO,
         "description": "Vibe coding guides and free build notes from one real 400+ prompt website build: circularsurrealism.com. No coding experience necessary.",
         "founder": {"@id": PERSON_ID}, "parentOrganization": {"@id": "https://circularsurrealism.com/#studio"},
         "sameAs": ["https://x.com/SlowfreezeBuild", "https://slowfreezebuilds.gumroad.com/", "https://www.pinterest.com/slowfreezebuilds/"]},
        {"@type": "Person", "@id": PERSON_ID, "name": cfg["author"], "url": ABOUT_URL, "sameAs": PERSON_SAMEAS},
    ]}


AUTHOR_BOX = f"""<aside class="author-box" aria-label="About the author">
<p class="author-eyebrow">About the author</p>
<p><strong>Slowfreeze</strong> is an AI artist and the creator of Circular Surrealism, making AI Art since 2022. He vibe coded <a href="{cfg['art_site_url']}" rel="noopener">circularsurrealism.com</a> himself in Grok Build over about 8 weeks and 400+ prompts, and shares what that build taught him here, as Slowfreeze Builds.</p>
<p class="author-links"><a href="{ABOUT_URL}" rel="noopener">About Slowfreeze</a> · <a href="https://x.com/Slowfreeze98" rel="noopener">@Slowfreeze98 on X</a> · <a href="https://x.com/SlowfreezeBuild" rel="noopener">@SlowfreezeBuild on X</a></p>
</aside>
"""


FOOT = f"""<p class="credit"><strong>Written with Grok.</strong> The case-study site, <a href="{cfg['art_site_url']}" rel="noopener">circularsurrealism.com</a>, was built with Grok Build by SpaceXSI. These articles and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.</p>
<p class="small">&copy; Slowfreeze Builds · by Slowfreeze, creator of <a href="{cfg['art_site_url']}" rel="noopener">Circular Surrealism</a></p>"""


def check_meta(a):
    if len(a["description"]) > 155:
        warnings.append(f"{a['slug']}: description is {len(a['description'])} chars (>155)")
    if len(a["title"]) > 65:
        warnings.append(f"{a['slug']}: title is {len(a['title'])} chars (Google may truncate)")
    want = f"{{{{HUB_URL}}}}/{a['slug']}/"
    if a.get("canonical") != want:
        warnings.append(f"{a['slug']}: canonical in front matter is {a.get('canonical')!r}, expected {want!r}")


def prepare_font():
    try:
        from fontTools.ttLib import TTFont
        font = TTFont(str(STATIC / "fonts" / "syne-latin.woff2"))
        font.flavor = None
        font.save("/tmp/syne.ttf")
    except Exception as exc:
        print("font", exc)


def build(extra_paths=(), out_dir=None):
    global OUT
    if out_dir is not None:
        OUT = Path(out_dir)
    if OUT.exists():
        shutil.rmtree(OUT)
    OUT.mkdir()
    for f in STATIC.iterdir():
        if f.name in {"style.css", "site.js"} or f.is_dir():
            continue
        shutil.copy2(f, OUT / f.name)
    if (STATIC / "catalog-prints").is_dir():
        shutil.copytree(STATIC / "catalog-prints", OUT / "catalog-prints")
    (OUT / "CNAME").write_text(HUB.split("//", 1)[1] + "\n")
    (OUT / ".nojekyll").write_text("")
    hub_assets.begin(OUT)
    prepare_font()
    catalog, masters = hub_assets.encode_collection()
    knights = [rec["s"] for rec in catalog if rec["k"] == "knight"]
    assets = hub_assets.publish_static()
    boot, catalog_bytes = hub_assets.boot_source(catalog, cfg["art_site_url"])
    print("inline catalog bytes", catalog_bytes)
    hub_assets.write_sw()

    arts = {p.stem: parse(p) for p in CONTENT.glob("*.md") if p.name.lower() != "readme.md"}
    for extra in extra_paths:
        meta = parse(Path(extra))
        arts[meta["slug"]] = meta
    order = [s for s in cfg["article_order"] if s in arts] + sorted(s for s in arts if s not in cfg["article_order"])
    search = []
    for slug in order:
        a = arts[slug]
        search.append({"title": a["h1"], "description": a["description"], "url": f"/{slug}/",
                       "headings": re.findall(r"^##\s+(.+)$", a["body_md"], re.M)})
    index_url = hub_assets.write_search(search)

    def shell(preload="", end="", sales=True):
        return {"lang": cfg["lang"], "site": cfg["site_name"], "art": cfg["art_site_url"],
                "assets": assets, "boot": boot, "index": index_url, "footer": FOOT,
                "preload": preload, "end": end, "sales": sales}

    def knight_path(key):
        if not knights:
            return None
        return masters.get(knights[stable_index(key, len(knights))])

    guide_order, film_order = split_order(order, arts)
    guide_pos = {slug: i for i, slug in enumerate(guide_order)}
    film_pos = {slug: i for i, slug in enumerate(film_order)}
    cards = []
    film_cards = []
    lastmods = {}
    for slug in order:
        a = arts[slug]
        assert a["slug"] == slug, f"slug mismatch in {slug}.md"
        check_meta(a)
        canonical = f"{HUB}/{slug}/"
        og = hub_assets.og_image(slug, a["h1"], knight_path(slug), HUB)
        body, lcp = render_body(a["body_md"], slug, sales=slug not in film_pos)
        body = hub_render.insert_chapter(body)
        heads = hub_render.headings(body)
        body = hub_render.fold_faq(body)
        ld = {"@context": "https://schema.org", "@type": "Article", "@id": f"{canonical}#article",
              "headline": a["h1"][:110], "description": a["description"], "mainEntityOfPage": canonical,
              "author": {"@type": "Person", "@id": PERSON_ID, "name": cfg["author"], "url": ABOUT_URL,
                         "sameAs": PERSON_SAMEAS},
              "publisher": {"@type": "Organization", "@id": ORG_ID, "name": cfg["site_name"], "logo": LOGO},
              "isPartOf": {"@id": WEBSITE_ID}, "about": {"@id": "https://circularsurrealism.com/#website"}}
        if og:
            ld["image"] = og
        for key, field in (("datePublished", "published"), ("dateModified", "updated")):
            if a.get(field):
                ld[key] = str(a[field])
            else:
                warnings.append(f"{slug}: no '{field}:' in front matter, {key} left out")
        lastmods[f"{HUB}/{slug}/"] = str(a.get("updated") or a.get("published") or "") or None
        extra = f'<script type="application/ld+json">{json.dumps(ld, ensure_ascii=False)}</script>'
        if slug in film_pos:
            slot_i = film_pos[slug]
            neighbors = []
        else:
            slot_i = guide_pos[slug]
            neighbors = guide_neighbors(guide_order, slot_i, arts)
        end = "film" if slot_i % 3 == 0 else "still"
        slot = ' data-film-slot="loop"' if end == "film" else ""
        main, sales_on = article_main(a, body, heads, slot, neighbors, arts)
        page = hub_render.document("article", a["title"], a["description"], canonical, og, "article", extra, main,
                                   shell(hub_render.preload(lcp, hub_render.ARTICLE_SIZES), end, sales=sales_on))
        d = OUT / slug
        d.mkdir()
        (d / "index.html").write_text(page)
        cover = image(Path(a["og_image"]).name) if a.get("og_image") else None
        card = hub_render.card(slug, a["h1"], a["description"], pretty_date(a.get("published")), cover)
        if slug in film_pos:
            film_cards.append(card)
        else:
            cards.append(card)

    idx_desc = cfg["site_tagline"][:155]
    site_ld = home_graph()
    home_og = hub_assets.og_image("home", "Build a high-end website with AI", knight_path("home"), HUB) if order else None
    note = 'Every number here comes from the real build: the chat history, the code, or the author\'s own article. Nothing is invented, and load times were never measured, so you will not find "X seconds faster" claims.'
    home = f"""<main id="main">
<section class="hero">
<div class="hero-copy">
<p class="eyebrow">Free articles</p>
{hub_render.kinetic("Build a high-end website with AI")}
<p class="dek">{html.escape(cfg['site_tagline'])}</p>
<p class="hero-note">{html.escape(note)}</p>
<p class="hero-piece" id="hero-piece"><script>document.write(window.__heroName||"")</script></p>
<a class="scroll-cue" href="#guides">Scroll</a>
</div>
<div class="hero-frame" id="hero-frame"><div class="hero-art"><div class="hero-shift" id="hero-shift"><script>document.write(window.__heroHTML||"")</script></div></div></div>
</section>
<section class="moment dock" id="moment-0"><script>document.write(window.__momentHTML[0]||"")</script></section>
<div class="wrap">
{tiers_block()}
</div>
<div class="wrap">
{products_block()}
</div>
<section class="moment dock" id="moment-1"><script>document.write(window.__momentHTML[1]||"")</script></section>
<div class="wrap">
<h2 class="list-h">The articles</h2>
<ul class="cards">
{''.join(cards)}
</ul>
{film_index_section(film_cards)}{AUTHOR_BOX}
</div>
<section class="film-moment dock" id="film-moment" data-film-slot="scrub"><div class="film-sticky"><div class="film-stage" id="film-stage"><script>document.write(window.__filmStageHTML||"")</script></div></div></section>
<section class="strip"><div class="wrap"><h2>From the collection</h2><ul class="strip-row" id="strip-row"><script>document.write(window.__thumbsHTML||"")</script></ul></div></section>
</main>"""
    page = hub_render.document("home", "Build a High-End Website with AI — Slowfreeze Builds", idx_desc, f"{HUB}/",
                               home_og, "website",
                               f'<script type="application/ld+json">{json.dumps(site_ld, ensure_ascii=False)}</script>',
                               home, shell())
    (OUT / "index.html").write_text(fill_placeholders(page, "index"))

    missing = """<main id="main" class="wrap missing"><h1>Not here.</h1><p class="dek">This page does not exist. <a href="/">Back to the articles</a>.</p><figure class="lone" id="lone-orb"><script>document.write(window.__orbHTML||"")</script></figure></main>"""
    nf = hub_render.document("missing", "Page not found — Slowfreeze Builds", "This page does not exist.", f"{HUB}/404.html",
                             None, "website", '<meta name="robots" content="noindex">', missing, shell())
    (OUT / "404.html").write_text(nf)

    urls = [f"{HUB}/"] + [f"{HUB}/{s}/" for s in order]
    sm = '<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
    # Home lastmod: its own last change (config "home_updated", from git) or the newest article, whichever is later.
    # ISO 8601 strings with the same offset compare correctly as text.
    home = [d for d in [cfg.get("home_updated")] + list(lastmods.values()) if d]
    lastmods[f"{HUB}/"] = max(home) if home else None
    sm += "".join(f"  <url><loc>{u}</loc>" + (f"<lastmod>{lastmods[u]}</lastmod>" if lastmods.get(u) else "") + "</url>\n"
                  for u in urls) + "</urlset>\n"
    (OUT / "sitemap.xml").write_text(sm)
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\n\nSitemap: {HUB}/sitemap.xml\n")

    left = sorted(set(re.findall(r"\{\{[A-Z_]+\}\}", "".join(p.read_text() for p in OUT.rglob("*.html")))))
    needs = sorted(set(re.findall(r"\[NEEDS FACT[^\]]*\]", "".join(a["body_md"] for a in arts.values()))))
    print(f"Built {len(order)} articles into {OUT}")
    print("Placeholders left in HTML:", ", ".join(left) or "none")
    print("NEEDS FACT markers:", ", ".join(needs) or "none")
    for w in sorted(set(warnings)):
        print("WARN", w)

    checker = ROOT / "scripts" / "check-piece-links.py"
    print("Piece link check:", flush=True)
    rc_links = subprocess.run([sys.executable, str(checker)]).returncode
    film_checker = ROOT / "scripts" / "check-film-players.py"
    print("Film player check:", flush=True)
    rc_films = subprocess.run([sys.executable, str(film_checker)]).returncode
    if rc_links != 0 or rc_films != 0:
        sys.exit(rc_links or rc_films)
    story_checker = ROOT / "scripts" / "check-film-story.py"
    print("Film story check:", flush=True)
    rc_story = subprocess.run([sys.executable, str(story_checker), str(OUT)]).returncode
    if rc_story != 0:
        sys.exit(rc_story)


if __name__ == "__main__":
    if "--no-sync" not in sys.argv:
        sync()
    build()
