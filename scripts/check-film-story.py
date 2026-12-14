#!/usr/bin/env python3
"""Fail if a film-story page contains guide sales blocks or refund copy.

Renders the sample fixtures in tests/fixtures/film-stories/ through the same
article helpers as build(). Also scans a built site (argv[1], or docs/) for
any page marked data-layout="film-story".
"""
import re
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))

import build  # noqa: E402
import hub_assets  # noqa: E402

FIXTURES = ROOT / "tests" / "fixtures" / "film-stories"
SAMPLE = "test-based-knights-sample-film"
OTHER = "test-based-knights-other-film"
SAMPLE_URL = "https://www.transient.xyz/example/test-fixture-based-knights-sample"

failures = []


def fail(message):
    failures.append(message)


def violations(page):
    """Sales blocks and refund copy that a film-story page must not contain."""
    found = []
    needles = (
        ('class="tier-bar"', "guides bar"),
        ('class="tiers"', "pricing cards"),
        ('class="tier', "pricing cards"),
        ('id="guides"', "pricing cards"),
        ("tier-float", "guides float"),
        ("Guides from $19", "guides float"),
        ("aria-label=\"The guides\"", "guides bar"),
        ("tb-label", "guides bar"),
        ("tb-item", "guides bar"),
        ("tier-price", "pricing cards"),
        ("tier-btn", "pricing cards"),
        ("Compare &darr;", "guides bar"),
        ("Case study: circularsurrealism.com", "case study label"),
        ("Related guides", "related guides heading"),
    )
    for needle, why in needles:
        if needle in page:
            found.append(f"{why}: {needle}")
    if re.search(r"\brefund", page, re.I):
        found.append("refund")
    if re.search(r"return\s+policy", page, re.I):
        found.append("return policy")
    return found


def stub_shell():
    names = ("motion", "film", "search", "sound", "loupe", "main")
    return {
        "lang": "en",
        "site": build.cfg["site_name"],
        "art": build.cfg["art_site_url"],
        "assets": {
            "js": {name: f"/{name}.js" for name in names},
            "fonts": {"syne": "/syne.woff2", "outfit": "/outfit.woff2"},
            "critical": "",
            "css": "/style.css",
        },
        "boot": "",
        "index": "/search.json",
        "footer": build.FOOT,
        "preload": "",
        "end": "",
        "sales": True,
    }


def require(page, needle, where):
    if needle not in page:
        fail(f"{where}: missing {needle!r}")


def check_clean(page, where):
    found = violations(page)
    if found:
        fail(f"{where}: " + "; ".join(found))


def check_detector():
    probes = [
        '<aside class="tier-bar"></aside>',
        '<section class="tiers" id="guides"></section>',
        '<div class="tier featured"></div>',
        '<a class="tier-float" href="#guides" hidden>Guides from $19</a>',
        "A full refund is available",
        "See the return policy",
        "Case study: circularsurrealism.com",
        "<h2>Related guides</h2>",
        '<span class="tb-label">The guides</span>',
    ]
    for probe in probes:
        if not violations(probe):
            fail(f"detector missed {probe!r}")
    if violations("return null; the function returns a value"):
        fail("detector flagged the word return outside return policy")


def check_fixtures():
    paths = sorted(FIXTURES.glob("*.md"))
    if len(paths) < 2:
        fail(f"expected at least two film-story fixtures in {FIXTURES}")
        return
    metas = []
    for path in paths:
        text = path.read_text()
        if "\u2014" in text or "\u2013" in text:
            fail(f"{path.name}: em or en dash in fixture copy")
        if re.search(r"\bGrok\b", text):
            fail(f"{path.name}: fixture copy contains Grok")
        if re.search(r"\brefund|return\s+policy", text, re.I):
            fail(f"{path.name}: fixture copy contains refund or return policy")
        if "TEST FIXTURE" not in text:
            fail(f"{path.name}: fixture is not marked TEST FIXTURE")
        if "AI Art" not in text:
            fail(f"{path.name}: fixture copy should say AI Art")
        metas.append(build.parse(path))
    arts = {meta["slug"]: meta for meta in metas}
    if SAMPLE not in arts or OTHER not in arts:
        fail("sample film-story fixtures are missing")
        return
    shell = stub_shell()
    sample = arts[SAMPLE]
    page = build.render_article_page(sample, arts, shell)
    check_clean(page, SAMPLE)
    require(page, 'data-layout="film-story"', SAMPLE)
    require(page, "Based Knights short film", SAMPLE)
    require(page, SAMPLE_URL, SAMPLE)
    require(page, "Watch the film on Transient Labs", SAMPLE)
    require(page, "More Based Knights short films", SAMPLE)
    require(page, f"/{OTHER}/", SAMPLE)
    require(page, "Written with Grok.", SAMPLE)
    require(page, "About the author", SAMPLE)
    if "Case study: circularsurrealism.com" in page:
        fail(f"{SAMPLE}: still shows the case study label")
    if "Related guides" in page:
        fail(f"{SAMPLE}: still shows Related guides")

    alone = build.render_article_page(sample, {SAMPLE: sample}, shell)
    check_clean(alone, SAMPLE + " alone")
    if "More Based Knights short films" in alone:
        fail(f"{SAMPLE}: series cards rendered with no other film in the series")
    if OTHER in alone:
        fail(f"{SAMPLE}: linked another film that was not in the build")

    guide_path = ROOT / "content" / "how-to-build-a-website-with-ai.md"
    guide = build.parse(guide_path)
    guide_html = build.render_article_page(
        guide,
        {guide["slug"]: guide},
        shell,
        neighbors=[("make-ai-built-website-load-faster", "A neighboring guide")],
    )
    guide_hits = violations(guide_html)
    if not any("guides bar" in hit for hit in guide_hits):
        fail("control guide page did not contain the guides bar")
    if not any("pricing cards" in hit for hit in guide_hits):
        fail("control guide page did not contain the pricing cards")
    if "Related guides" not in guide_html:
        fail("control guide page lost Related guides")
    if "Case study: circularsurrealism.com" not in guide_html:
        fail("control guide page lost the case study label")

    guides, films = build.split_order([guide["slug"], SAMPLE], {guide["slug"]: guide, SAMPLE: sample})
    if guides != [guide["slug"]] or films != [SAMPLE]:
        fail(f"split_order put film stories in the guide list: {guides} {films}")
    if build.film_index_section([]) != "":
        fail("empty film index section must be empty so existing home pages stay unchanged")
    section = build.film_index_section(['<li class="card dock">sample</li>'])
    if not section.startswith('<h2 class="list-h">Short films</h2>'):
        fail("film index section heading is wrong")
    if "The articles" in section:
        fail("film index section must not reuse the articles heading")


def check_content_dir():
    for path in (ROOT / "content").glob("*.md"):
        text = path.read_text()
        if "TEST FIXTURE" in text:
            fail(f"test fixture must stay out of content/: {path.name}")


def check_built(scan_root):
    if not scan_root.is_dir():
        fail(f"build output missing: {scan_root}")
        return
    index_path = scan_root / "index.html"
    index_text = index_path.read_text() if index_path.exists() else ""
    film_pages = []
    for path in sorted(scan_root.rglob("index.html")):
        text = path.read_text()
        if 'data-layout="film-story"' not in text:
            continue
        film_pages.append(path)
        check_clean(text, path.relative_to(scan_root).as_posix())
        require(text, "Watch the film on Transient Labs", path.name)
        if "Related guides" in text:
            fail(f"{path}: Related guides on a film story")
        if "Case study: circularsurrealism.com" in text:
            fail(f"{path}: case study label on a film story")
    guide = scan_root / "how-to-build-a-website-with-ai" / "index.html"
    if index_path.exists() and not guide.exists():
        fail("built guide page missing")
    if guide.exists():
        guide_text = guide.read_text()
        if 'class="tier-bar"' not in guide_text:
            fail("built guide page lost the guides bar")
        if 'class="tiers"' not in guide_text or 'id="guides"' not in guide_text:
            fail("built guide page lost the pricing cards")
    if not film_pages:
        if "Short films" in index_text:
            fail("index has a Short films section but no film-story pages were built")
        if "test-based-knights" in index_text or "TEST FIXTURE" in index_text:
            fail("test fixture leaked onto the index")
        sitemap = scan_root / "sitemap.xml"
        if sitemap.exists() and "test-based-knights" in sitemap.read_text():
            fail("test fixture leaked into the sitemap")
        return
    if "<h2 class=\"list-h\">Short films</h2>" not in index_text:
        fail("film stories were built but the index has no Short films section")
        return
    before, after = index_text.split("<h2 class=\"list-h\">Short films</h2>", 1)
    if "<h2 class=\"list-h\">The articles</h2>" not in before:
        fail("index is missing The articles list")
        return
    articles = before.split("<h2 class=\"list-h\">The articles</h2>", 1)[1]
    for path in film_pages:
        slug = path.parent.name
        href = f'href="/{slug}/"'
        if href in articles:
            fail(f"{slug} is listed under The articles; film stories belong under Short films")
        if href not in after:
            fail(f"{slug} is missing from the Short films section")


def main():
    scan_root = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "docs"
    check_detector()
    check_content_dir()
    tmp = Path(tempfile.mkdtemp(prefix="film-story-check-"))
    hub_assets.begin(tmp)
    check_fixtures()
    check_built(scan_root)
    if failures:
        print(f"Film story check failed ({len(failures)}):")
        for message in failures:
            print("FAIL", message)
        sys.exit(1)
    print("Film story check ok")


if __name__ == "__main__":
    main()
