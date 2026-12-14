/* Runs in the head, before first paint. Picks the theme, hero, and films.
   The hero image is always a local still so a minted video can never be LCP. */
(function () {
  var pieces = __PIECES__;
  var films = __FILMS__;
  var HERO_SIZES = "(max-width: 700px) 42vw, 62vw";
  var THEMES = ["lagoon", "aureole", "noir"];
  var ORB = { lagoon: "mystic-orb-46", aureole: "mystic-orb-43", noir: "mystic-orb-50" };
  var root = document.documentElement;
  var page = root.getAttribute("data-page") || "home";
  var params;
  try { params = new URLSearchParams(location.search); } catch (e) { params = { get: function () { return null; } }; }

  function storeGet(k) { try { return sessionStorage.getItem(k); } catch (e) { return null; } }
  function storeSet(k, v) { try { sessionStorage.setItem(k, v); } catch (e) {} }
  function esc(s) {
    return String(s == null ? "" : s)
      .replace(/&/g, "&amp;").replace(/</g, "&lt;").replace(/>/g, "&gt;").replace(/"/g, "&quot;");
  }
  function find(list, slug) {
    for (var i = 0; i < list.length; i++) if (list[i].s === slug) return list[i];
    return null;
  }
  function pool(theme) {
    var out = [];
    for (var i = 0; i < pieces.length; i++) if (pieces[i].t === theme) out.push(pieces[i]);
    return out;
  }
  function themeFilms(theme) {
    var out = [];
    for (var i = 0; i < films.length; i++) if (films[i].t === theme) out.push(films[i]);
    return out;
  }
  function hash(s) {
    var h = 2166136261;
    for (var i = 0; i < s.length; i++) { h ^= s.charCodeAt(i); h = Math.imul(h, 16777619); }
    return h >>> 0;
  }
  function pickSaved(list, key) {
    var saved = storeGet(key);
    var hit = saved ? find(list, saved) : null;
    if (hit) return hit;
    if (!list.length) return null;
    var item = list[Math.floor(Math.random() * list.length)];
    storeSet(key, item.s);
    return item;
  }
  function picture(p, o) {
    if (!p) return "";
    o = o || {};
    var sizes = o.sizes || "(max-width: 800px) 100vw, 62vw";
    var lazy = o.eager ? ' fetchpriority="high" decoding="sync"' : ' loading="lazy" decoding="async"';
    var cls = o.cls ? ' class="' + o.cls + '"' : "";
    var vt = o.vt ? ' style="view-transition-name:guide-cover"' : "";
    var alt = esc(o.alt != null ? o.alt : p.a);
    return '<picture><source type="image/avif" srcset="' + p.av + '" sizes="' + sizes + '">'
      + '<source type="image/webp" srcset="' + p.wv + '" sizes="' + sizes + '">'
      + '<img' + cls + ' src="' + p.j + '" alt="' + alt + '" width="' + p.w + '" height="' + p.h + '"' + lazy + vt + '></picture>';
  }
  function usableHref(href) {
    if (!href || href.indexOf("https://circularsurrealism.com/works/") !== 0) return "";
    var slug = href.slice("https://circularsurrealism.com/works/".length).split(/[?#]/)[0];
    if (!slug || slug.indexOf("/") !== -1) return "";
    return href;
  }
  function onSite(href) {
    var url = usableHref(href);
    if (!url) return "";
    return '<a href="' + esc(url) + '">On the site</a>';
  }
  function heroLabel(hero) {
    if (!hero) return "";
    var name = esc(hero.a || "");
    var href = usableHref(hero.href);
    if (!href) return name;
    return '<a href="' + esc(href) + '">' + name + '</a>';
  }
  function caption(p) {
    var link = onSite(p.href);
    return '<figcaption>' + esc(p.a) + (link ? ' · ' + link : '') + '</figcaption>';
  }
  function filmVisual(f, withSound) {
    if (!f) return "";
    var button = withSound
      ? '<button type="button" class="film-sound" aria-pressed="false">Play with sound</button>'
      : "";
    return '<div class="film-visual" style="aspect-ratio:' + f.w + ' / ' + f.h + '">'
      + '<img class="film-poster" alt="' + esc(f.title) + '" width="' + f.w + '" height="' + f.h + '" decoding="async" loading="lazy" src="' + esc(f.poster) + '">'
      + '<video class="film-video" playsinline preload="none" aria-label="' + esc(f.title) + '"></video>'
      + button + '</div>';
  }
  function filmStage(f) {
    if (!f) return "";
    var site = onSite(f.href);
    return filmVisual(f)
      + '<div class="film-copy"><p class="eyebrow">From the collection</p><h2 class="film-title">' + esc(f.title) + '</h2>'
      + '<p class="film-links"><a class="film-link" href="' + esc(f.mint) + '">Watch the mint</a>'
      + (site ? ' · ' + site : '') + '</p>'
      + '<div class="film-actions"><button type="button" class="film-toggle" aria-pressed="false">Play</button>'
      + '<button type="button" class="film-sound" aria-pressed="false">Play with sound</button></div></div>';
  }
  function thumbs(list) {
    var html = "";
    for (var i = 0; i < list.length; i++) {
      var p = list[i];
      var href = usableHref(p.href);
      var site = onSite(p.href);
      html += '<li><button type="button" class="thumb" data-loupe data-src="' + p.full + '" data-alt="' + esc(p.a) + '"'
        + (href ? ' data-href="' + esc(href) + '"' : '') + '>'
        + picture(p, { sizes: "160px", alt: p.a })
        + '</button>' + site + '</li>';
    }
    return html;
  }

  var reduce = false;
  var lite = false;
  try {
    reduce = matchMedia("(prefers-reduced-motion: reduce)").matches;
    var conn = navigator.connection || {};
    lite = (navigator.hardwareConcurrency || 8) <= 4 || !!conn.saveData
      || conn.effectiveType === "2g" || conn.effectiveType === "slow-2g" || conn.effectiveType === "3g"
      || matchMedia("(prefers-reduced-data: reduce)").matches;
  } catch (e) {}
  if (reduce) root.classList.add("is-still", "is-open");
  if (lite) root.classList.add("is-lite");

  var theme = "aureole";
  var asked = params.get("theme");
  if (THEMES.indexOf(asked) >= 0) {
    theme = asked;
    storeSet("sfb-theme", theme);
  } else {
    var savedTheme = storeGet("sfb-theme");
    if (THEMES.indexOf(savedTheme) >= 0) theme = savedTheme;
    else {
      theme = THEMES[Math.floor(Math.random() * THEMES.length)];
      storeSet("sfb-theme", theme);
    }
  }

  var filmRoll = false;
  if (params.get("film") === "0" || params.get("hero")) filmRoll = false;
  else if (params.get("film") === "1") filmRoll = true;
  else if (storeGet("sfb-film") === "1") filmRoll = true;
  else if (storeGet("sfb-film") === "0") filmRoll = false;
  else {
    filmRoll = Math.random() < 0.34;
    storeSet("sfb-film", filmRoll ? "1" : "0");
  }

  function chooseHero(next) {
    var forced = params.get("hero");
    if (forced && find(pieces, forced)) return find(pieces, forced);
    return pickSaved(pool(next), "sfb-hero-" + next) || pieces[0];
  }
  function chooseMoments(next, hero) {
    var list = pool(next).filter(function (p) { return !hero || p.s !== hero.s; });
    var saved = storeGet("sfb-moments-" + next);
    if (saved) {
      var ids = saved.split(",");
      var found = [];
      for (var i = 0; i < ids.length; i++) {
        var hit = find(list, ids[i]);
        if (hit) found.push(hit);
      }
      if (found.length >= 2) return found.slice(0, 2);
    }
    var copy = list.slice();
    for (var j = copy.length - 1; j > 0; j--) {
      var k = Math.floor(Math.random() * (j + 1));
      var tmp = copy[j]; copy[j] = copy[k]; copy[k] = tmp;
    }
    var picked = copy.slice(0, 2);
    storeSet("sfb-moments-" + next, picked.map(function (p) { return p.s; }).join(","));
    return picked;
  }
  function chooseThumbs(next) {
    var saved = storeGet("sfb-thumbs-" + next);
    var list = pool(next);
    if (saved) {
      var ids = saved.split(",");
      var found = [];
      for (var i = 0; i < ids.length; i++) {
        var hit = find(list, ids[i]);
        if (hit) found.push(hit);
      }
      if (found.length >= 6) return found.slice(0, 6);
    }
    var copy = list.slice();
    for (var j = copy.length - 1; j > 0; j--) {
      var k = Math.floor(Math.random() * (j + 1));
      var tmp = copy[j]; copy[j] = copy[k]; copy[k] = tmp;
    }
    var picked = copy.slice(0, 6);
    storeSet("sfb-thumbs-" + next, picked.map(function (p) { return p.s; }).join(","));
    return picked;
  }
  function chooseNamed(list, key) {
    return pickSaved(list, key);
  }
  function otherFilm(list, avoid) {
    for (var i = 0; i < list.length; i++) if (!avoid || list[i].s !== avoid.s) return list[i];
    return list[0] || null;
  }

  function apply(next, live) {
    theme = next;
    root.setAttribute("data-theme", theme);
    root.setAttribute("data-opening", theme);
    storeSet("sfb-theme", theme);
    var hero = chooseHero(theme);
    var moments = chooseMoments(theme, hero);
    var strip = chooseThumbs(theme);
    var filmsHere = themeFilms(theme);
    var momentFilm = chooseNamed(filmsHere, "sfb-film-moment-" + theme);
    var heroFilm = otherFilm(filmsHere, momentFilm);
    if (heroFilm && momentFilm && heroFilm.s === momentFilm.s) heroFilm = otherFilm(filmsHere, momentFilm);
    var useHeroFilm = filmRoll && !lite && !reduce && page === "home";
    if (useHeroFilm) root.setAttribute("data-hero-film", "1");
    else root.removeAttribute("data-hero-film");

    window.__heroHTML = picture(hero, { sizes: HERO_SIZES, eager: true, cls: "hero-still" });
    window.__heroName = heroLabel(hero);
    window.__momentHTML = [picture(moments[0], { sizes: "(max-width: 800px) 100vw, 1200px" }) + (moments[0] ? caption(moments[0]) : ""),
      picture(moments[1], { sizes: "(max-width: 800px) 100vw, 1200px" }) + (moments[1] ? caption(moments[1]) : "")];
    window.__filmStageHTML = filmStage(momentFilm);
    window.__thumbsHTML = thumbs(strip);
    window.__heroFilm = useHeroFilm ? heroFilm : null;
    window.__filmChoice = momentFilm;
    window.__pieces = pieces;
    window.__films = films;

    if (hero) {
      root.style.setProperty("--hero-ar", hero.w + " / " + hero.h);
      if (hero.b) root.style.setProperty("--hero-blur", 'url("' + hero.b + '")');
    }
    if (page === "home" && hero && !live) {
      document.write('<link rel="preload" as="image" type="image/avif" imagesrcset="' + hero.av + '" imagesizes="' + HERO_SIZES + '" fetchpriority="high">');
    }

    var list = pool(theme);
    var chapter = list[hash(location.pathname + "|chapter") % list.length];
    var endStill = list[hash(location.pathname + "|end") % list.length];
    if (endStill && chapter && endStill.s === chapter.s && list.length > 1) {
      endStill = list[(hash(location.pathname + "|end") + 1) % list.length];
    }
    var endFilm = filmsHere[hash(location.pathname + "|endfilm") % Math.max(filmsHere.length, 1)] || null;
    if (momentFilm && endFilm && endFilm.s === momentFilm.s) endFilm = otherFilm(filmsHere, momentFilm);
    window.__chapterHTML = picture(chapter, { sizes: "(max-width: 820px) 100vw, 820px" }) + (chapter ? caption(chapter) : "");
    if (root.getAttribute("data-end") === "film" && endFilm) {
      var endSite = onSite(endFilm.href);
      window.__endHTML = filmVisual(endFilm, true) + '<figcaption>' + esc(endFilm.title) + ' · <a href="' + esc(endFilm.mint) + '">Watch the mint</a>'
        + (endSite ? ' · ' + endSite : '') + '</figcaption>';
      window.__articleFilm = endFilm;
    } else {
      window.__endHTML = picture(endStill, { sizes: "(max-width: 820px) 100vw, 820px" }) + (endStill ? caption(endStill) : "");
      window.__articleFilm = null;
    }
    var orb = find(pieces, ORB[theme]) || pool(theme).filter(function (p) { return p.k === "orb"; })[0];
    window.__orbHTML = picture(orb, { sizes: "(max-width: 800px) 100vw, 640px" }) + (orb ? caption(orb) : "");
    var cardPiece = list[hash("card|" + theme) % list.length];
    window.__cardFallback = picture(cardPiece, { sizes: "(max-width: 719px) calc(100vw - 34px), calc((min(1180px, 100vw - 32px) - 26px) / 2)" });

    if (live) {
      var map = {
        "hero-shift": window.__heroHTML,
        "moment-0": window.__momentHTML[0],
        "moment-1": window.__momentHTML[1],
        "film-stage": window.__filmStageHTML,
        "strip-row": window.__thumbsHTML,
        "chapter": window.__chapterHTML,
        "end-piece": window.__endHTML,
        "lone-orb": window.__orbHTML
      };
      Object.keys(map).forEach(function (id) {
        var el = document.getElementById(id);
        if (el && map[id]) el.innerHTML = map[id];
      });
      var name = document.getElementById("hero-piece");
      if (name) name.innerHTML = window.__heroName || "";
      markThemes();
      document.dispatchEvent(new Event("sfb-theme"));
    }
  }

  function markThemes() {
    var buttons = document.querySelectorAll("[data-theme-set]");
    for (var i = 0; i < buttons.length; i++) {
      buttons[i].setAttribute("aria-pressed", buttons[i].getAttribute("data-theme-set") === theme ? "true" : "false");
    }
  }
  window.__markThemes = markThemes;
  window.__retile = function (next) {
    if (THEMES.indexOf(next) < 0) return;
    apply(next, true);
  };
  apply(theme, false);
})();
