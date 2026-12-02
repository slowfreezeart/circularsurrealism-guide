---
title: "From the Reel to a Pear-Style Plan for a Homepage"
h1: "From the Reel to a Pear-style plan: write the homepage first, then build"
slug: from-the-reel-to-a-pear-style-plan
description: "How an AI Art homepage redesign started with a Pear reference reel, a homepage-only written plan, and a bar: match the reference or keep the live page."
target_keyword: "pear style scroll homepage plan"
secondary_keywords:
  - "scroll scrubbed film homepage"
  - "vibe coding a homepage redesign"
  - "product page style artist website"
canonical: "https://guide.circularsurrealism.com/from-the-reel-to-a-pear-style-plan/"
og_image: "visuals/cover-reel-to-pear-plan.jpg"
status: ready
series: "Homepage redesign"
series_part: 1
suggested_publish: "2026-12-01"
sources_checked: "2026-11-21"
sources_file: "/workspace/content/redesign-week/notes.md"
sources:
  - "/workspace/site-redesign/blueprint.md (Pear-style homepage-only plan, recreated 15 Nov 2026; 15 landscape and 18 portrait films; 72-piece hero later moves off the homepage)"
  - "/workspace/site-redesign/reference.mov (the Pear reference reel)"
  - "/workspace/site-redesign/test-previews/prompt-2d/inventory.md and prompt-2e/pear-vs-ours.jpg (Pear reference compared with the prototype)"
  - "/workspace/content/redesign-week/notes.md (15 local test rounds; published 16 Nov 2026 ~10:50 PM CT)"
  - "/workspace/site-redesign/move-plan.md (The Stage at /stage; do not change og:image or twitter:image)"
published: "2026-12-01T10:18:28-06:00"
updated: "2026-12-01T10:18:28-06:00"
---

Most homepage rebuilds start in the builder. This one started with a reference reel and a written plan, before a single prompt was pasted into Grok Build.

On 15 November 2026, Slowfreeze, an AI artist who is not a developer, already had a live site at [circularsurrealism.com](https://circularsurrealism.com). The homepage hero was a curated 72-piece stage. He wanted a new homepage in the Pear style: full-screen AI Art films that play as the visitor scrolls, with typography that sits on the picture and never covers the knight or the orb.

This article is how that plan was written, what it decided to keep, and the bar he set before anyone touched the live site. The scroll-scrubbed films, the 33 mints, and the four-prompt move each get their own piece in this series.

![Cover: From a Pear reference reel to a written, homepage-only plan for Circular Surrealism.](visuals/cover-reel-to-pear-plan.jpg)

## What was the Reel?

The starting point was a local reference recording of a site called Pear. On that page, a film fills the screen, and typography sits on top of it as you scroll. Copy enters, holds, and exits with the motion. Slowfreeze wanted that same discipline for his own AI Art films, and typography that feels like an Apple product page: a clear hierarchy, generous margins, and calm motion synced to the film.

The redesign had to be as premium as that reference, or he would keep the live homepage. That bar is written into the later test prompts. If the new page missed it, especially on phones, the live homepage stayed.

## What did the plan actually decide?

The blueprint is a homepage-only plan. It was recreated on 15 November 2026, after a first save of the file failed and the text was lost. Collection rooms, work pages, and every other existing route would stay as they were. Social images on existing pages, the `og:image` and `twitter:image` tags, would not change.

On the homepage, the films would be how people move. Everything already there would stay, structured along that scroll: the hero copy and links, the artist intro, latest sales, latest prints, From the studio, You hold, the room doors, plus auto-mint display and the visit count in the shell.

Film order would shuffle on every load, drawn from the Based Knights and Mystic Orbs short-film pools, split by orientation. Desktop would use the 15 landscape films (Celestial Knight #7 and the 14 landscape Orbs, including #51). Phones would use the 18 portrait films (the other 17 Based Knights films and Mystic Orb #37). Landscape films would never be requested on phones. Portrait films would never be requested on desktop.

Each film would have a layout map of safe zones and timed beats, so whatever homepage content landed on it was placed and timed to that animation. Type would never cover the knight or the orb. A scrim would be used only where the map needed one.

The live 72-piece hero would not be deleted. It would later move to a new room next to The Wall. That room was not built in the first plan round. The new scroll would be prototyped on an unlinked page, not on the live homepage, until there was an explicit yes.

![Diagram of the homepage-only plan: existing sections stay, arranged along a scroll-scrubbed AI Art film, while collection rooms and work pages are left alone.](visuals/01-homepage-only-plan.png)

The typography brief was specific too. Headlines would use the site's existing display font, the current theme's display face (Syne on the default Aureole theme), not a new serif imported for the occasion. New surfaces would stay in the site's classical gold, sky blue, and earth tones. The aim was to make the existing site feel like a product page, not to dress it in someone else's type.

The blueprint also said how the work would be tried. Each prompt would be pasted one at a time into a test copy, then checked against that prompt's list before the next paste. Nothing would run against the live project until the test copy looked right and there was an explicit yes. Nothing in that file was approval to publish, to add the new page to the navigation, or to change the live homepage.

## How did the plan change once testing started?

The first plan imagined several film chapters on one load: six sections on desktop, four on phones, each with its own film from the right pool. During the local test rounds that followed, that slide between films got in the way. Titles glitched. Sections vanished and reappeared. Slowfreeze's review after those early recordings was blunt: the live homepage was still better.

The test then settled on one film for the whole homepage, still drawn from the same orientation pools, with the existing sections arranged over that single film. That is what later went live. The plan's other rules held: homepage only, maps so type stays off the subject, and the 72-piece hero waiting for its own room.

Those test rounds, 15 of them on a local branch, are part of the next articles. The point for this one is that the written plan gave the tests something to fail against. When a round missed the bar, the live homepage was still the one visitors saw.

![The 72-piece hero stays intact and later moves to The Stage, next to The Wall, instead of being rebuilt on the homepage.](visuals/02-72-piece-hero-moves.png)

## Why write the plan before pasting prompts?

circularsurrealism.com is hosted and built in Grok Build. A long live chat is a bad place to discover that you also wanted to restyle every collection room, or that the old hero had nowhere to go. The plan named the limits first.

It also named a quality bar in plain language. "AAA, as premium as the Pear reference, or keep the live homepage" is easier to use in a review than "make it nicer." Slowfreeze watched recordings of the test page against that sentence, including on a phone, and sent them back when the live page still won.

The new homepage published on 16 November 2026, at about 10:50 PM Central Time (America/Chicago). The live site now plays one scroll-scrubbed film per load. The old 72-piece hero lives at [/stage](https://circularsurrealism.com/stage), as The Stage, next to The Wall.

![The bar for the redesign: match the Pear-style reference, especially on phones, or keep the live homepage.](visuals/03-the-bar.png)

## What can you take from this?

If you want to rebuild a live homepage by vibe coding, these are the parts of the plan that held up:

1. **Start from a real reference, then write it down.** The reel made the feeling specific. The plan made the limits specific.
2. **Scope the change.** This redesign was for the homepage only. Other routes, and the social images on existing pages, stayed as they were.
3. **Name what must not disappear.** The 72-piece hero was planned as its own room, not as leftover code.
4. **Set a bar you will actually keep.** If the new page is not as good as the reference, especially on a phone, the live page stays.
5. **Prototype off the live route.** The new scroll started on an unlinked page, then on a local test branch, not on `/`.

## What comes next?

Next in this series: **scroll-scrubbed films and 33 mints**, how lighter copies of the short films were made for scrolling, then minted on Transient Labs so the new homepage could stream them from IPFS.

The article after that covers the local test copy, the backup tag, and the four-prompt move into Grok Build, including the hydration fix that stopped a blank preview from going live.

If you want the whole build of the site rather than this redesign story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 115 lessons ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Written with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
