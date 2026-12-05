---
title: "The Local Test Copy, a Backup Tag, and a 4-Prompt Move"
h1: "The local test copy, a backup tag, and the 4-prompt Grok Build move"
slug: local-test-copy-4-prompt-grok-build-move
description: "How a homepage redesign was proven on a local branch with a backup tag, then moved in four Grok Build prompts plus a hydration fix."
target_keyword: "test a vibe coded redesign before publishing"
secondary_keywords:
  - "grok build hydration fix"
  - "backup tag before website redesign"
  - "move a local site into grok build"
canonical: "https://guide.circularsurrealism.com/local-test-copy-4-prompt-grok-build-move/"
og_image: "visuals/cover-4-prompt-move.jpg"
status: ready
series: "Homepage redesign"
series_part: 3
suggested_publish: "2026-12-05"
sources_checked: "2026-11-21"
sources_file: "/workspace/content/redesign-week/notes.md"
sources:
  - "/workspace/content/redesign-week/notes.md (15 test rounds on redesign-test, tag before-redesign-nov-2026, 3 verification rounds, 4 prompts plus hydration fix with mint-sync kept server-only, published 16 Nov 2026 ~10:50 PM CT, usage 89% then 90% then 96% left as the user's figures)"
  - "/workspace/site-redesign/move-plan.md and move-plan/prompt-1-films.md through prompt-4-hero-room.md (four paste-in prompts, do not upload mp4 files, old index backup, The Stage at /stage)"
  - "/workspace/site-redesign/test-previews/grokbuild-preview/report.md (blank #241c13 stage, client never loaded the split chunk, mint-sync node:fs on the client, do not run Prompt 3 yet)"
  - "/workspace/site-redesign/blueprint.md (GitHub repo is a backup only; snapshot tagged before-redesign-nov-2026)"
published: "2026-12-05T10:26:54-06:00"
updated: "2026-12-05T10:26:54-06:00"
---

The films were ready. The 33 scroll copies were minted and verified. The remaining risk was the move itself. He needed a way back, and he needed to know the preview was real before the live homepage changed.

This article is how that move was done. The redesign was proven first on a local test branch, with a backup tag, then pasted into Grok Build in four prompts, plus one fix. The new homepage published on 16 November 2026, at about 10:50 PM Central Time (America/Chicago).

It follows the [Pear-style plan](https://guide.circularsurrealism.com/from-the-reel-to-a-pear-style-plan/) and the [33 scroll-copy mints](https://guide.circularsurrealism.com/scroll-scrubbed-films-33-mints-transient-labs/). It does not retell an earlier story about a lost Grok Build preview in September. That recovery is already in [its own article](https://guide.circularsurrealism.com/grok-build-lost-preview-recovery/). This move used a planned test copy and a tag, on purpose, before anything went live.

![Cover: a local test copy, a backup tag, and a four-prompt move into Grok Build.](visuals/cover-4-prompt-move.jpg)

## What was the local test copy?

The 15 design rounds, prompts 1, 2, and 2b through 2n, ran on a local branch named `redesign-test`. They were not pasted into the live circularsurrealism.com project as they happened. The new page lived at an unlinked `/experience` route on that branch, so the live homepage, including its 72-piece hero, stayed as visitors already knew it.

A backup tag, `before-redesign-nov-2026`, marked the project as it stood before the redesign was applied. A read-only snapshot of the GitHub backup, which is a backup only and does not feed the live site, was kept under that same tag. The move plan also said to snapshot or tag the live project under that name before any Grok Build prompt, and to restore that snapshot if a prompt went wrong, rather than patch a half-applied move.

Three verification rounds sat between the local tests and the live switch: the V3rtex test mint, the check of all 33 mints, and a Grok Build preview of the new page. The first two belong to the films article. The third is the one that almost stopped the move.

![A local branch for the 15 test rounds, a backup tag before the move, then four paste-in prompts.](visuals/01-test-branch-and-tag.png)

## What were the four prompts?

Once the local page looked right, the move into Grok Build was written as four paste-in prompts, not as one long rebuild.

**Prompt 1** added the 33-film catalog and the verified minted IPFS URLs. It did not switch the homepage. It did not upload any `.mp4` files. Those 745.8 MB already lived on IPFS.

**Prompt 2** added the new scroll homepage on a hidden route, `/home-redesign`, still leaving `/` as the live 72-piece hero. The live header and footer stayed. Social images on existing pages were not to change.

**Prompt 3** was the switch. It would keep a copy of the old `index.tsx` in the repo, move the new page onto `/`, keep the existing homepage SEO title and description, and add a door for The Stage next to The Wall. It would run only after the hidden route already worked in the preview.

**Prompt 4** created that room at `/stage`. It reuses the existing 72-piece hero as it is, in a room that feels like the other rooms, especially The Wall. It does not redesign that hero. The heading is "The 72-piece hero," with the line that it is the original homepage hero, kept as a room.

The minted films stay on Transient Labs no matter what happens to the site. Rolling back the site does not affect the tokens.

## Why was the first Grok Build preview a blank stage?

After Prompts 1 and 2, the hidden route existed, but the page never came to life in the Grok Build preview. Visitors would have seen the live header and footer around a blank earth-colored stage, with no film, no typography, and no sections. The document title was right. The server was rendering a "not ready yet" placeholder. The client never loaded the split component chunk for that page, so the ready gate never ran and the scroll page never appeared.

The same page hydrated on the local test. A manual import of the chunk even succeeded. The likely cause was that the large homepage module had been auto-split, and the preview's client never fetched that piece. This was not slow-card lag. The main content was not late. It was not mounting.

A second console error showed up on both the new route and the still-live homepage: `mint-sync` was pulling `node:fs` into client code. That error was already present on the live homepage, which still rendered, so it was not the main reason the new page was blank. It still had to be kept off the client before going live. Server-only code belongs on the server.

The preview report's verdict was direct: do not run Prompt 3 yet. Switching `/` while the hidden route was a blank stage would have risked a blank live homepage. `/` in that same preview still showed the 72-piece hero, which was the one thing that was still fine.

![The first Grok Build preview of the new page was a blank earth-colored stage. The switch waited for a hydration fix.](visuals/02-blank-stage-hydration.png)

## What was the fix, and what happened to usage?

A short fix prompt ran on `/home-redesign` only. It had to make the page hydrate in the browser, resolve the ready gate, and leave typography, doors, credits, and the minted film sources alone. It also had to leave `mint-sync` as a server-only import, so `node:fs` never ran in client code.

Only after that preview showed the film, the typography boxes, the sections, and the credit labels did Prompt 3 run, with an extra guard at the top: if the hidden route was still a blank stage, stop, and do not switch `/`. When the new page moved onto `index.tsx`, the old homepage was kept in the repo at `src/routes/-index.before-redesign-nov-2026.tsx`, not registered as a public route.

Prompt 4 then gave the 72-piece hero its room at [The Stage](https://circularsurrealism.com/stage). The site published the same evening, 16 November 2026, at about 10:50 PM Central Time (America/Chicago).

The move used much less of the monthly usage than expected. Slowfreeze's own figures, recorded after the publish, went 89 percent left, then 90 percent, then 96 percent left. Those are his numbers, not a billing dashboard export.

![After the fix and the switch, usage was lighter than expected: 89 percent, then 90 percent, then 96 percent left, by Slowfreeze's own figures.](visuals/03-usage-after-the-move.png)

## What can you take from this?

If you are vibe coding a redesign onto a live project, these are the steps that held up:

1. **Prove it on a test copy first.** Fifteen rounds on `redesign-test` kept the live homepage unchanged while the new page was still finding its bar.
2. **Tag a backup before the move.** `before-redesign-nov-2026` was the named restore point. If a prompt went wrong, the plan was to restore, not to patch a half-applied switch.
3. **Move in small, named prompts.** Films, hidden route, switch, then the old hero's room. One prompt that did all four would have been harder to roll back.
4. **Do not switch `/` on a blank preview.** The hidden route has to hydrate, play a film, and show its sections first.
5. **Keep server-only code off the client.** `mint-sync` stays on the server. A hydration bug and a `node:fs` leak are different problems, and both needed to be clean before publish.

## What comes next?

The old 72-piece hero is in its own room at [/stage](https://circularsurrealism.com/stage), next to The Wall. A short post on that room is planned for 6 December.

The next article in this series, planned for 8 December, is the code-quality pass that followed, and a Reduce motion lesson from a Mac, where an accessibility setting stacked the homepage sections. That work is not covered here.

If you want the whole build of the site rather than this redesign story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 115 lessons ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Written with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
