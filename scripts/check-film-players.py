#!/usr/bin/env python3
"""Fail the build when a player slot would load a silent scroll copy.

Article end figures and the Play with sound control must use the
original film. Scroll copy CIDs are only for the home scrub and the
muted hero. An end figure must not ship with autoplay and muted.
"""
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"

# slug: (original cid, scroll copy cid, Transient token page)
EXPECTED = {
    "mystic-orb-46-animation": (
        "bafybeigro4y274kakt3bb3k6j3ruashntur2hei6zi37wh5ieuqdy3khm4",
        "bafybeibw47vtxkz3qjng6uwzgywy7x36j3ledqakhcp7fubzxjfgj2c53q",
        "https://www.transient.xyz/nfts/ethereum/0x3dc066d50eb8e0a672b12dce9d0fec4738157558/4",
    ),
    "mystic-orb-49-animation": (
        "bafybeibfuekq66262cnzv5ylbunwuqc2rpd5ojg4sxwv5qbis6pvjqlzdm",
        "bafybeifj7lux3om3qisj3m6odbenmyi5tsx6pthotetqi7wmbzitgaefju",
        "https://www.transient.xyz/nfts/ethereum/0x3dc066d50eb8e0a672b12dce9d0fec4738157558/7",
    ),
    "mystic-orb-54-animation": (
        "bafybeieazdneaonshju76aywzr7tpinzlrvuurto34g4sesxtlty5xlxke",
        "bafybeiamn5asdj7wgoi6gwcpjjqvjgdmoqfpmxtxb3oh4s3y3sads4qqaa",
        "https://www.transient.xyz/nfts/ethereum/0x3dc066d50eb8e0a672b12dce9d0fec4738157558/12",
    ),
    "mystic-orb-43-animation": (
        "bafybeicmkq2sxj73zpc5vgzynn3u5yniafvf46luqor6byd4m2ia7z44qm",
        "bafybeibubajpptcto6ibiftcs2cojff7jdrshve2g4rhg5zuwv4bsfe7tu",
        "https://www.transient.xyz/nfts/ethereum/0x3dc066d50eb8e0a672b12dce9d0fec4738157558/3",
    ),
    "aurelion-celestial-knight-5-animation": (
        "QmUSpAW5wyrsHjYnFwxfKCtK44c25MvhFG9Jh9ToT5JDLL",
        "bafybeigy3bpit3zuaj2putgfuetfohfns2yttrghi3by4qfi3zj36s6sh4",
        "https://www.transient.xyz/nfts/base/0x9dc92e993f3c9fa58f6ae8ddd251ff93d5cea01b/6",
    ),
    "slowfreeze-celestial-knight-7-animation": (
        "bafybeifljft5hqk2dfzsa3cm7znhnuol3kno23dl5p4qr5mvm7ju2j6tvi",
        "bafybeiafffpflyo7nhpzwwkupcah6i5bbkqvyhx3vr3zukgxulx4hrbvxm",
        "https://www.transient.xyz/nfts/base/0x9dc92e993f3c9fa58f6ae8ddd251ff93d5cea01b/13",
    ),
    "mystic-orb-50-animation": (
        "bafybeigihdk66q64e5hxciwwrmompgcdkpvhgdqzhdeq23zvwb6swsbunq",
        "bafybeiawh3rmfhqaobwjxgp6wtt4leo547eesrhn25c5rpsf6y67vy4vq4",
        "https://www.transient.xyz/nfts/ethereum/0x3dc066d50eb8e0a672b12dce9d0fec4738157558/8",
    ),
    "mystic-orb-55-animation": (
        "bafybeihqs4z5gqyd7ybf3srz364lxni2hepf34ft3uhrzmgstschwhremm",
        "bafybeiayaicnwe2avmwyrb3jv6vwovkrttef2dfipiy3rubnw6iknoabrm",
        "https://www.transient.xyz/nfts/ethereum/0x3dc066d50eb8e0a672b12dce9d0fec4738157558/14",
    ),
    "dravion-dragon-knight-1-animation": (
        "QmTvNKGAdpsh31kusjxgv9ovBsg8XhHcecgba9rvnB1hei",
        "bafybeif6ge3dcqgbfwncxil3uxzh6mwtmuwo7duwk45agi34cr6wmeqdhq",
        "https://www.transient.xyz/nfts/base/0x9dc92e993f3c9fa58f6ae8ddd251ff93d5cea01b/8",
    ),
}

SCROLL_CIDS = {row[1] for row in EXPECTED.values()}
MINT_LINK = re.compile(r"""href="' \+ esc\(([^)]+)\) \+ '">Watch the mint""")

failures = []


def fail(message):
    failures.append(message)


def cid_of(url):
    match = re.search(r"/ipfs/([^/]+)/", url or "")
    return match.group(1) if match else ""


def function_body(source, name):
    token = f"function {name}("
    start = source.find(token)
    if start < 0:
        return ""
    brace = source.find("{", start)
    if brace < 0:
        return ""
    depth = 0
    for i in range(brace, len(source)):
        if source[i] == "{":
            depth += 1
        elif source[i] == "}":
            depth -= 1
            if depth == 0:
                return source[brace:i + 1]
    return ""


def video_tag_problems(tag):
    problems = []
    low = tag.lower()
    if "autoplay" in low and "muted" in low:
        problems.append("autoplay muted")
    elif "autoplay" in low:
        problems.append("autoplay")
    elif "muted" in low:
        problems.append("muted")
    if re.search(r"\ssrc=", low):
        problems.append("src set in markup")
    for cid in SCROLL_CIDS:
        if cid in tag:
            problems.append(f"scroll copy {cid}")
    if "preload=\"none\"" not in low and "preload='none'" not in low:
        problems.append("missing preload none")
    if "playsinline" not in low:
        problems.append("missing playsinline")
    return problems


def play_original_problems(body):
    problems = []
    if not body:
        return ["playOriginal missing"]
    if "video.src = film.src" not in body:
        problems.append("does not assign film.src")
    if "film.scroll" in body:
        problems.append("assigns a scroll copy")
    if "video.muted = false" not in body:
        problems.append("does not unmute")
    if "video.play()" not in body:
        problems.append("does not play inside the tap")
    if "video.controls = true" not in body:
        problems.append("does not add controls")
    if '=== "hero") return' not in body:
        problems.append("hero can leave the muted scroll copy")
    if "autoplay" in body.lower():
        problems.append("autoplay")
    for cid in SCROLL_CIDS:
        if cid in body:
            problems.append(f"scroll copy {cid}")
    return problems


def self_check():
    bad_tag = (
        '<video class="film-video" muted autoplay playsinline '
        'src="https://ipfs.transientusercontent.xyz/ipfs/'
        'bafybeibw47vtxkz3qjng6uwzgywy7x36j3ledqakhcp7fubzxjfgj2c53q/media">'
    )
    bad = video_tag_problems(bad_tag)
    for needle in ("autoplay muted", "src set in markup", "scroll copy bafybeibw47"):
        if not any(needle in item for item in bad):
            fail(f"self-check: video tag checker missed {needle}")
    good_tag = '<video class="film-video" playsinline preload="none" aria-label="x"></video>'
    if video_tag_problems(good_tag):
        fail(f"self-check: clean video tag was rejected ({video_tag_problems(good_tag)})")
    bad_play = "function playOriginal(slot) { video.src = film.scroll; video.muted = true; video.play(); }"
    bad_play_problems = play_original_problems(function_body(bad_play, "playOriginal"))
    for needle in ("assigns a scroll copy", "does not assign film.src", "does not unmute", "scroll copy bafy"):
        # scroll cid is not in this sample, so the literal cid check stays quiet
        if needle == "scroll copy bafy":
            continue
        if not any(needle in item for item in bad_play_problems):
            fail(f"self-check: playOriginal checker missed {needle} ({bad_play_problems})")
    if "assigns a scroll copy" not in " ".join(bad_play_problems):
        fail("self-check: film.scroll assignment was accepted")


def check_record(label, row, where):
    slug = row.get("slug") or row.get("s") or label
    expected = EXPECTED.get(slug)
    if not expected:
        fail(f"{where}: unknown film {slug}")
        return
    original, scroll, mint = expected
    src = row.get("src") or ""
    scroll_url = row.get("scroll") or ""
    poster = row.get("poster") or ""
    mint_url = row.get("mint") or ""
    if cid_of(src) != original:
        fail(f"{where}: {slug} src is not the original")
    if cid_of(src) in SCROLL_CIDS:
        fail(f"{where}: {slug} player src points at a scroll copy")
    if cid_of(scroll_url) != scroll:
        fail(f"{where}: {slug} scroll field is not the scroll copy")
    if cid_of(src) == cid_of(scroll_url):
        fail(f"{where}: {slug} src and scroll are the same file")
    if not poster.startswith("https://img.transient.xyz/?"):
        fail(f"{where}: {slug} poster is not the Transient resizer")
    if "output=webp" not in poster or "w=1200" not in poster:
        fail(f"{where}: {slug} poster is not a 1200px webp")
    if original not in poster:
        fail(f"{where}: {slug} poster is not the original frame")
    if any(cid in poster for cid in SCROLL_CIDS):
        fail(f"{where}: {slug} poster uses a scroll copy")
    if "/thumbnail" in poster.split("?", 1)[0]:
        fail(f"{where}: {slug} poster is a raw thumbnail")
    if mint_url != mint:
        fail(f"{where}: {slug} mint link is not the original token page")


def check_films_json():
    films = json.loads((ROOT / "collection" / "films.json").read_text())
    if len(films) != len(EXPECTED):
        fail(f"films.json has {len(films)} records, expected {len(EXPECTED)}")
    seen = set()
    for film in films:
        slug = film.get("slug") or "(film without slug)"
        seen.add(slug)
        check_record(slug, film, "films.json")
    missing = set(EXPECTED) - seen
    if missing:
        fail(f"films.json missing {', '.join(sorted(missing))}")


def boot_script(html, page):
    marker = "function filmVisual("
    start = html.find(marker)
    if start < 0:
        fail(f"{page}: filmVisual() missing from built HTML")
        return ""
    script_start = html.rfind("<script>", 0, start)
    script_end = html.find("</script>", start)
    if script_start < 0 or script_end < 0:
        fail(f"{page}: filmVisual() is not inside the inline boot script")
        return ""
    return html[script_start + len("<script>"):script_end]


def payload(script, page):
    token = "var films = "
    idx = script.find(token)
    if idx < 0:
        fail(f"{page}: boot script has no films payload")
        return []
    try:
        data, _ = json.JSONDecoder().raw_decode(script, idx + len(token))
    except json.JSONDecodeError as exc:
        fail(f"{page}: could not read films payload ({exc})")
        return []
    return data


def check_boot(html, page, end_film):
    script = boot_script(html, page)
    if not script:
        return
    visual = function_body(script, "filmVisual")
    if not visual:
        fail(f"{page}: could not read filmVisual()")
        return
    tags = re.findall(r"<video\b[^>]*>", visual, re.I)
    if len(tags) != 1:
        fail(f"{page}: filmVisual() should build one video, found {len(tags)}")
    for tag in tags:
        for problem in video_tag_problems(tag):
            fail(f"{page}: end figure video {problem}")
    if "muted" in visual:
        fail(f"{page}: filmVisual() hardcodes muted")
    if "autoplay" in visual.lower():
        fail(f"{page}: filmVisual() has autoplay")
    if "filmVisual(endFilm, true)" not in script:
        fail(f"{page}: end figure does not build a player")
    links = MINT_LINK.findall(script)
    if links != ["f.mint", "endFilm.mint"]:
        fail(f"{page}: Watch the mint links are {links or 'missing'}")
    for expr in links:
        if expr.endswith(".src") or expr.endswith(".scroll") or ".src" in expr or ".scroll" in expr:
            fail(f"{page}: Watch the mint uses {expr}")
    rows = payload(script, page)
    if len(rows) != len(EXPECTED):
        fail(f"{page}: boot films payload has {len(rows)} records")
    for row in rows:
        check_record(row.get("s") or "?", row, page)
    if end_film:
        figure = re.search(r'<figure\b[^>]*id="end-piece"[^>]*>', html, re.I)
        if not figure:
            fail(f"{page}: film ending has no #end-piece")
        else:
            tag = figure.group(0).lower()
            if "autoplay" in tag or "muted" in tag:
                fail(f"{page}: end figure has autoplay muted")
            if 'data-film-slot="loop"' not in figure.group(0):
                fail(f"{page}: end figure is not a player slot")
        for tag in re.findall(r"<video\b[^>]*>", html, re.I):
            low = tag.lower()
            if "autoplay" in low and "muted" in low:
                fail(f"{page}: end figure has autoplay muted")
            for cid in SCROLL_CIDS:
                if cid in tag:
                    fail(f"{page}: end figure src points at a scroll copy")


def check_player_script():
    matches = sorted((DOCS / "assets" / "f").glob("film.*.js"))
    if len(matches) != 1:
        fail(f"built film.js count is {len(matches)}, expected 1")
        return
    source = matches[0].read_text()
    problems = play_original_problems(function_body(source, "playOriginal"))
    for problem in problems:
        fail(f"film.js playOriginal: {problem}")
    scrub = function_body(source, "armScroll")
    if "video.src = film.scroll" not in scrub:
        fail("film.js scrub does not use the scroll copy")
    if "video.muted = true" not in scrub:
        fail("film.js scrub is not muted")
    if "film.src" in scrub or "video.play()" in scrub:
        fail("film.js scrub loads the original or starts playback")
    if 'kind !== "scrub" && kind !== "hero"' not in scrub:
        fail("film.js scrub can attach to an end figure")
    if 'data-film-slot") === "loop") return' not in source:
        fail("film.js still autoloads end figures")
    if "video.loop = true" in source or "autoplay" in source.lower():
        fail("film.js still loops or autoplays an end figure")
    for cid in SCROLL_CIDS:
        if cid in source:
            fail(f"film.js embeds scroll copy {cid}")
    hero = function_body(source, "ensureHero")
    if "video.muted = true" not in hero:
        fail("film.js hero flourish is not muted")
    if "film.src" in hero:
        fail("film.js hero uses the original")
    print(f"player {matches[0].name}")


def main():
    self_check()
    check_films_json()
    pages = sorted(DOCS.rglob("*.html")) if DOCS.exists() else []
    if not pages:
        fail("docs: no built HTML, run build.py first")
    else:
        print(f"crawl: {len(pages)} built pages")
    end_pages = []
    home_ok = False
    for path in pages:
        html = path.read_text()
        page = path.relative_to(ROOT).as_posix()
        end_film = 'data-end="film"' in html
        if end_film:
            end_pages.append(page)
        if 'data-page="home"' in html:
            home_ok = 'id="film-moment"' in html and 'data-film-slot="scrub"' in html
            if not home_ok:
                fail("home: film stage scrub slot is missing")
        check_boot(html, page, end_film)
    if pages and not end_pages:
        fail("no article end figures were built")
    if pages and not home_ok:
        fail("home page was not built")
    if DOCS.exists():
        check_player_script()
    print(f"end figures: {len(end_pages)}")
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
