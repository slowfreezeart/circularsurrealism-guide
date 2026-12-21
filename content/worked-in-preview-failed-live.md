---
title: "It Worked in the Preview. It Failed on the Live Site. Four Times."
h1: "It Worked in the Preview. It Failed on the Live Site. Four Times."
slug: worked-in-preview-failed-live
description: "A change to my AI Art site worked in the preview four times and failed on the live site four times on 25 November 2026. Each publish taught us one thing."
canonical: "https://guide.circularsurrealism.com/worked-in-preview-failed-live/"
og_image: "visuals/cover-worked-in-preview-failed-live-1600x900.jpg"
status: ready
suggested_publish: "2026-12-21"
sources_checked: "2026-11-25"
sources:
  - "/workspace/course/marketing/content-gap-review-2026-11-25.md, learning 4 and 6"
  - "/workspace/site-audit/usd-eth/fix-journey-log.md (four live failures on 25 November 2026; live checks later answered in about 0.2 seconds)"
published: "2026-12-21T13:41:57-06:00"
updated: "2026-12-21T13:41:57-06:00"
---

On 25 November 2026, a change to my AI Art site worked in the preview four times, and failed on the live site four times.

The work was for [The Circle of Collectors](https://circularsurrealism.com/collectors): I wanted a new sale to join its collector's profile on its own, without a full rebuild of the page. In the preview, that looked done. After I published, the live site told a different story.

![Cover: It Worked in the Preview. It Failed on the Live Site. Four Times. Four live failures on 25 November 2026.](visuals/cover-worked-in-preview-failed-live-1600x900.jpg)

Each publish taught us one thing.

First, a setup step sent two instructions to the live database together. The preview accepted that. The live database refused it.

Second, when something failed, the live response said only that the room was unavailable. The useful error had been thrown away. We asked for a short, safe reason instead: a phrase a person can read, with no passwords, keys, hosts, or wallets in it. That reason is what made the next rounds possible.

Third, the reason said a request had failed, and one failed request was enough to blank every chain on the page. Ethereum, Base, and Tezos went down together. The fix was to let each source stand on its own, so one quiet failure could not erase the rest.

Fourth, the reason pointed at the database. The published server was reading an empty, browser-style copy of its settings, so it never saw the real database address. It fell back to a preview-only database that does not exist on the live site. That is why the preview had kept looking fine.

![It worked in the preview. It failed on the live site. Four times, on 25 November 2026. Each publish taught us one thing. 1: Two instructions sent together. The preview accepted that. The live database refused it. 2: The real error thrown away. The live response said only that the room was unavailable. We asked for a short, safe reason instead. 3: One failed request blanked every chain. Ethereum, Base, and Tezos went down together. Each source had to stand on its own. 4: An empty, browser-style copy of its settings. The published server never saw the real database address. It fell back to a preview-only database. After the fourth fix, a live check answered in about 0.2 seconds.](visuals/inline-01-four-preview-live-failures.jpg)

After that fourth fix, a live check answered in about 0.2 seconds, and The Circle was reading Ethereum, Base, Tezos, and the ETH price as expected.

The habit that got us there is simple, and I will keep it. I paste a change, I look at the preview, I publish, and then the live site gets a fresh check, not a cached one. Preview and live are different places. We only move on when the live site matches what the preview promised.

If you want the whole build of the site rather than this story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf)
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 21 modules, 115 lessons, a 152-page PDF ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Built with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
