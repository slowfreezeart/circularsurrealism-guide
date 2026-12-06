#!/usr/bin/env python3
"""Check collection piece and film links, then the built pages.

Fails when a still or film is missing a real piece or collection URL,
when an after-sync still has no future /works/ URL, or when the built
boot script still sends a piece caption or the lightbox at the homepage.

Nav, footer, and the no-JS lightbox fallback may keep the homepage.
Network title checks are skipped when this machine is offline.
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
WORKS = HOME + "/works/"
COLLECTIONS = HOME + "/collections/"
BARE = re.compile(r"https://circularsurrealism\.com/?(?![\w/])")
EXPECT = {"pieces": 40, "films": 9, "works": 28, "collections": 21, "after_sync": 18}

failures = []


def fail(message):
    failures.append(message)


def load(name):
    return json.loads((ROOT / "collection" / name).read_text())


def bad_href(href):
    if not isinstance(href, str) or not href:
        return "missing href"
    if href in (HOME, HOME_SLASH) or href.rstrip("/") == HOME:
        return "href is the homepage"
    if not (href.startswith(WORKS) or href.startswith(COLLECTIONS)):
        return "href is not under /works/ or /collections/"
    return ""


def check_data():
    pieces = load("pieces.json")
    films = load("films.json")
    works = collections = after_sync = 0
    for piece in pieces:
        label = piece.get("slug") or "(piece without slug)"
        reason = bad_href(piece.get("href"))
        if reason:
            fail(f"{label}: {reason}")
        elif piece["href"].startswith(WORKS):
            works += 1
        else:
            collections += 1
        status = piece.get("page_status")
        if status not in ("live", "after-sync", "unminted"):
            fail(f"{label}: page_status must be live, after-sync, or unminted")
        future = piece.get("future_href", "MISSING")
        if status == "after-sync":
            after_sync += 1
            if not isinstance(future, str) or not future.startswith(WORKS):
                fail(f"{label}: after-sync piece needs future_href under /works/")
        elif future is not None:
            fail(f"{label}: future_href must be null")
    for film in films:
        label = film.get("slug") or "(film without slug)"
        reason = bad_href(film.get("href"))
        if reason:
            fail(f"{label}: {reason}")
        elif film["href"].startswith(WORKS):
            works += 1
        else:
            collections += 1
        if film.get("page_status") != "live":
            fail(f"{label}: film page_status must be live")
    print(f"pieces {len(pieces)}, films {len(films)}")
    print(f"href: {works} /works, {collections} /collections, {after_sync} after-sync")
    if len(pieces) != EXPECT["pieces"] or len(films) != EXPECT["films"]:
        fail(f"expected {EXPECT['pieces']} pieces and {EXPECT['films']} films")
    if works != EXPECT["works"] or collections != EXPECT["collections"] or after_sync != EXPECT["after_sync"]:
        fail(
            f"expected {EXPECT['works']} /works, {EXPECT['collections']} collections, "
            f"{EXPECT['after_sync']} after-sync"
        )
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


def page_title(body):
    match = re.search(r"<title[^>]*>(.*?)</title>", body, re.I | re.S)
    if not match:
        return ""
    return re.sub(r"\s+", " ", unescape(match.group(1))).strip()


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
                body = res.read(200000).decode("utf-8", "replace")
        except urllib.error.HTTPError as exc:
            fail(f"{url}: HTTP {exc.code}")
            continue
        except (urllib.error.URLError, TimeoutError, OSError) as exc:
            offline = exc
            break
        title = page_title(body)
        good = status == 200 and "| Slowfreeze" in title and title != "Circular Surrealism"
        print(f"{status}  {title or '(no title)'}  {url}")
        if not good:
            if url.startswith(WORKS):
                fail(f"{url}: /works/ page is not the piece (HTTP {status}, title {title!r})")
            else:
                fail(f"{url}: collection page is not live (HTTP {status}, title {title!r})")
    if offline is not None:
        print(f"network: skipped, offline ({offline})")


def main():
    pieces, films = check_data()
    check_boot(ROOT / "docs" / "index.html")
    check_boot(ROOT / "docs" / "how-to-build-a-website-with-ai" / "index.html")
    check_boot(ROOT / "docs" / "404.html")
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
