#!/usr/bin/env python3
"""Check collection piece and film links, then the built pages.

Fails when a still or film link is missing, points at the homepage,
or points at a collection page. Every piece href must be one
individual /works/ page.

Nav, footer, and the no-JS lightbox fallback may keep the homepage.
Those are site links, not piece links. Network title checks are
skipped when this machine is offline.
"""
import json
import re
import sys
import urllib.error
import urllib.request
from html import unescape
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
HOME = "https://circularsurrealism.com"
HOME_SLASH = HOME + "/"
COLLECTIONS = HOME + "/collections/"
BARE = re.compile(r"https://circularsurrealism\.com/?(?![\w/])")
EXPECT = {"pieces": 40, "films": 9, "works": 49}
PIECE_PAGE = re.compile(r"^https://circularsurrealism\.com/works/[a-z0-9]+(?:-[a-z0-9]+)*$")

failures = []


def fail(message):
    failures.append(message)


def load(name):
    return json.loads((ROOT / "collection" / name).read_text())


def bad_href(href):
    if not isinstance(href, str) or not href:
        return "missing href"
    base = href.split("#", 1)[0].split("?", 1)[0]
    if base in (HOME, HOME_SLASH) or base.rstrip("/") == HOME:
        return "href is the homepage"
    if base.rstrip("/") == HOME + "/collections" or base.startswith(COLLECTIONS):
        return "href is a collection page"
    if not PIECE_PAGE.match(href):
        return "href is not an individual piece page"
    return ""


def self_check():
    """The rule itself, separate from the current catalog."""
    rejected = {
        "https://circularsurrealism.com": "homepage",
        "https://circularsurrealism.com/": "homepage",
        "https://circularsurrealism.com/#slowfreeze": "homepage",
        "https://circularsurrealism.com/#": "homepage",
        "https://circularsurrealism.com/collections": "collection",
        "https://circularsurrealism.com/collections/": "collection",
        "https://circularsurrealism.com/collections/based-knights": "collection",
        "https://circularsurrealism.com/collections/mystic-orbs": "collection",
        "https://circularsurrealism.com/works": "individual piece page",
        "https://circularsurrealism.com/works/": "individual piece page",
        "https://circularsurrealism.com/stage": "individual piece page",
    }
    for href, kind in rejected.items():
        reason = bad_href(href)
        if kind not in reason:
            fail(f"self-check: {href} should fail as a {kind} link, got {reason!r}")
    if bad_href("https://circularsurrealism.com/works/bk-still-eth-3"):
        fail("self-check: an individual /works/ page was rejected")


def check_data():
    pieces = load("pieces.json")
    films = load("films.json")
    works = 0
    for piece in pieces:
        label = piece.get("slug") or "(piece without slug)"
        reason = bad_href(piece.get("href"))
        if reason:
            fail(f"{label}: {reason}")
        else:
            works += 1
        if piece.get("page_status") != "live":
            fail(f"{label}: page_status must be live")
        if piece.get("future_href", "MISSING") is not None:
            fail(f"{label}: future_href must be null")
    for film in films:
        label = film.get("slug") or "(film without slug)"
        reason = bad_href(film.get("href"))
        if reason:
            fail(f"{label}: {reason}")
        else:
            works += 1
        if film.get("page_status") != "live":
            fail(f"{label}: film page_status must be live")
    print(f"pieces {len(pieces)}, films {len(films)}")
    print(f"href: {works} individual piece pages")
    if len(pieces) != EXPECT["pieces"] or len(films) != EXPECT["films"] or works != EXPECT["works"]:
        fail(f"expected {EXPECT['pieces']} pieces, {EXPECT['films']} films, {EXPECT['works']} piece pages")
    return pieces, films


def strip_comparisons(script):
    return re.sub(
        r'(?:===|!==|==|!=)\s*"https://circularsurrealism\.com/?"',
        '""',
        script,
    )


def boot_script(html, page):
    marker = "function caption("
    start = html.find(marker)
    if start < 0:
        fail(f"{page}: caption() missing from built HTML")
        return ""
    script_start = html.rfind("<script>", 0, start)
    script_end = html.find("</script>", start)
    if script_start < 0 or script_end < 0:
        fail(f"{page}: caption() is not inside the inline boot script")
        return ""
    return html[script_start + len("<script>"):script_end]


def payload(script, var_name, page):
    token = f"var {var_name} = "
    idx = script.find(token)
    if idx < 0:
        fail(f"{page}: boot script has no {var_name} payload")
        return []
    try:
        data, _ = json.JSONDecoder().raw_decode(script, idx + len(token))
    except json.JSONDecodeError as exc:
        fail(f"{page}: could not read {var_name} payload ({exc})")
        return []
    return data


def check_boot(path):
    page = path.relative_to(ROOT).as_posix()
    if not path.exists():
        fail(f"{page}: missing, run build.py first")
        return
    html = path.read_text()
    if '<a href="https://circularsurrealism.com" rel="noopener">The site</a>' not in html:
        fail(f"{page}: nav The site homepage link is missing")
    if html.count('href="https://circularsurrealism.com"') < 3:
        fail(f"{page}: footer homepage credits look missing")
    if "About Slowfreeze" in html and 'href="https://circularsurrealism.com/about"' not in html:
        fail(f"{page}: About Slowfreeze link is missing")
    if 'id="lb-site"' not in html:
        fail(f"{page}: lightbox site link is missing")
    script = boot_script(html, page)
    if not script:
        return
    if re.search(r"""href=["']\s*\+\s*ART\b""", script) or "href=\"' + ART" in script:
        fail(f"{page}: a piece caption still builds its href from ART")
    leftover = BARE.findall(strip_comparisons(script))
    if leftover:
        fail(f"{page}: boot script still hardcodes the homepage as a piece target")
    for needle in ("onSite(p.href)", "onSite(f.href)", "onSite(endFilm.href)", "data-href", "hero.href"):
        if needle not in script:
            fail(f"{page}: boot script does not use {needle}")
    if "name.textContent = window.__heroName" in script:
        fail(f"{page}: hero name is still plain text")
    if "name.innerHTML = window.__heroName" not in script:
        fail(f"{page}: hero name is not written as a link")
    if "/collections/" in script:
        fail(f"{page}: boot script still has a collection URL")
    for kind, rows in (("piece", payload(script, "pieces", page)), ("film", payload(script, "films", page))):
        for row in rows:
            reason = bad_href(row.get("href"))
            if reason:
                fail(f"{page}: boot {kind} {row.get('s')}: {reason}")
    loupe = re.search(r'"loupe":"([^"]+)"', html)
    main = re.search(r'<script type="module" src="([^"]+)"', html)
    if not loupe or not main:
        fail(f"{page}: could not find loupe or main script")
        return
    check_loupe(ROOT / "docs" / loupe.group(1).lstrip("/"), page)
    check_main(ROOT / "docs" / main.group(1).lstrip("/"), page)


def check_loupe(path, page):
    if not path.exists():
        fail(f"{page}: loupe script missing at {path.name}")
        return
    text = path.read_text()
    if 'getElementById("lb-site")' not in text or "site.href = href" not in text:
        fail(f"{page}: lightbox does not set #lb-site from the piece href")
    if "/collections/" in text:
        fail(f"{page}: lightbox still accepts a collection page as a piece link")
    if BARE.findall(strip_comparisons(text)):
        fail(f"{page}: #lb-site update still hardcodes the homepage")


def check_main(path, page):
    if not path.exists():
        fail(f"{page}: main script missing at {path.name}")
        return
    text = path.read_text()
    if 'getAttribute("data-href")' not in text:
        fail(f"{page}: loupe open() is not passed data-href")
    if BARE.search(text):
        fail(f"{page}: main.js hardcodes the homepage as a piece target")


def page_text(body, pattern):
    match = re.search(pattern, body, re.I | re.S)
    if not match:
        return ""
    text = re.sub(r"<[^>]+>", "", match.group(1))
    return re.sub(r"\s+", " ", unescape(text)).strip()


def page_title(body):
    return page_text(body, r"<title[^>]*>(.*?)</title>")


def canonical_url(body):
    match = re.search(r'<link[^>]+rel="canonical"[^>]*>', body, re.I)
    if not match:
        return ""
    href = re.search(r'href="([^"]+)"', match.group(0))
    return href.group(1).strip() if href else ""


def check_network(pieces, films):
    urls = []
    seen = set()
    for item in list(pieces) + list(films):
        href = item.get("href")
        if isinstance(href, str) and href not in seen:
            seen.add(href)
            urls.append(href)
    print(f"network: checking {len(urls)} urls")
    offline = None
    for url in urls:
        req = urllib.request.Request(url, headers={"User-Agent": "guide-link-check/1.0"})
        try:
            with urllib.request.urlopen(req, timeout=20) as res:
                status = res.status
                final = res.geturl()
                body = res.read(200000).decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            fail(f"{url}: HTTP {exc.code}")
            continue
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            offline = exc
            break
        title = page_title(body)
        canonical = canonical_url(body)
        h1 = page_text(body, r"<h1[^>]*>(.*?)</h1>")
        print(f"{status}  {title or '(no title)'}  {url}")
        if status != 200 or final.split("#", 1)[0].rstrip("/") != url.rstrip("/"):
            fail(f"{url}: piece page did not load (HTTP {status}, final {final})")
        elif canonical != url:
            fail(f"{url}: canonical is {canonical or '(none)'}, not this piece")
        elif not h1 or "| Slowfreeze" not in title or title.startswith("Circular Surrealism"):
            fail(f"{url}: page is not the piece (title {title!r}, h1 {h1!r})")
    if offline is not None:
        print(f"network: skipped, offline ({offline})")


def main():
    self_check()
    pieces, films = check_data()
    pages = sorted((ROOT / "docs").rglob("*.html"))
    print(f"crawl: {len(pages)} built pages")
    if not pages:
        fail("docs: no built HTML, run build.py first")
    for path in pages:
        check_boot(path)
    if "--no-network" not in sys.argv:
        check_network(pieces, films)
    else:
        print("network: skipped (--no-network)")
    if failures:
        unique = list(dict.fromkeys(failures))
        print(f"FAIL {len(unique)}")
        for item in unique:
            print(" -", item)
        return 1
    print("OK")
    return 0


if __name__ == "__main__":
    sys.exit(main())
