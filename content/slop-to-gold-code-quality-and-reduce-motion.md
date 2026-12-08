---
title: "Slop to Gold: A Code-Quality Pass and the Reduce Motion Lesson from a Mac"
h1: "Slop to Gold: a code-quality pass, Transient-first loading, and the Reduce motion lesson from Juan's Mac"
slug: slop-to-gold-code-quality-and-reduce-motion
description: "After the new AI Art homepage went live, a code-quality pass cleaned film loading, and a Reduce motion setting on a Mac showed why accessibility testing belongs next to browser checks."
target_keyword: "reduce motion website testing"
secondary_keywords:
  - "prefers reduced motion homepage"
  - "code quality pass vibe coding"
  - "ipfs gateway fallback website video"
canonical: "https://guide.circularsurrealism.com/slop-to-gold-code-quality-and-reduce-motion/"
og_image: "visuals/cover-slop-to-gold-reduce-motion.jpg"
status: ready
series: "Homepage redesign"
series_part: 4
suggested_publish: "2026-12-08"
sources_checked: "2026-11-21"
sources_file: "/workspace/content/redesign-week/notes.md"
sources:
  - "/workspace/content/redesign-week/notes.md (Nov 16 publish ~10:50 PM CT; Nov 17 Slop to Gold follow-ups: catch comments, abort/revoke film memory, Transient-first with Filebase as backup; Reduce motion bug on Juan's Mac in Chrome and Opera; still-mode fix in 1 Grok Build prompt)"
  - "/workspace/audits/circularsurrealism-audit-2026-11-17.md (Slop to Gold audit, 17 Nov 2026; addendum after review: empty catches are intentional, comment only; prefetch abort and revoke are the safe memory improvements)"
  - "/workspace/audits/grok-build-prompt-FINAL.md and grok-build-prompt-catch-comments-and-film-memory.md (the two shipped hygiene changes, homepage only)"
  - "Live site check, 21 Nov 2026, America/Chicago, via curl of https://circularsurrealism.com and its homepage JavaScript: films list the Transient IPFS gateway first and Filebase second; leaving the homepage aborts unfinished fetches and revokes film object URLs; still mode uses a normal page flow, the theme background, no scrubbing films, and a Stage banner to /stage"
published: "2026-12-08T10:39:28-06:00"
updated: "2026-12-08T10:39:28-06:00"
---

The new homepage on [circularsurrealism.com](https://circularsurrealism.com) went live on 16 November 2026, at about 10:50 PM Central Time (America/Chicago). The scroll-scrubbed films were playing. The old 72-piece hero had its own room at [/stage](https://circularsurrealism.com/stage). The work was not quite finished.

The next day brought two follow-ups. A teammate bot named Slop to Gold ran a code-quality pass on the new page. Then Slowfreeze's brother, Juan, opened the site on a Mac with Reduce motion turned on, and the homepage came apart.

This article is that day: the hygiene fixes that shipped, the Transient-first loading fix, and the accessibility lesson. It follows the [Pear-style plan](https://guide.circularsurrealism.com/from-the-reel-to-a-pear-style-plan/), the [33 scroll-copy mints](https://guide.circularsurrealism.com/scroll-scrubbed-films-33-mints-transient-labs/), and the [local test copy and four-prompt move](https://guide.circularsurrealism.com/local-test-copy-4-prompt-grok-build-move/). It does not retell those stories.

![Cover: A code-quality pass, then a Reduce motion lesson from a Mac.](visuals/cover-slop-to-gold-reduce-motion.jpg)

## What was the code-quality pass?

Slop to Gold is a code-quality bot on Slowfreeze's team. On 17 November 2026 it read the live homepage export and wrote an audit, then a short Grok Build prompt. This was not a redesign. The page visitors already saw, and the way the films scrub with the scroll, had to stay the same.

The audit was honest about what it could and could not see, and Consu reviewed the findings before anything was pasted. Some patterns that look messy in a scan were intentional. A few empty `catch` blocks exist because setting a film's playhead can throw while the file is still loading. The next frame retries, so those errors are safe to ignore. The fix was a one-line comment on each catch, with no logging and no new error handling.

The useful change was about memory and unfinished work. The homepage fetches a film as a blob so it can scrub smoothly. That fetch already had a 90-second timeout. What it did not do, until this pass, was cancel an unfinished download when the visitor left the page, or release the film from memory when the homepage unmounted. The quality prompt added both: abort the in-flight fetch on cleanup, and revoke the object URLs only when the page actually goes away, so a film that is still playing is never cut off.

Slowfreeze felt the quality improved. The films themselves were not re-encoded, resized, or replaced.

![Two hygiene fixes: comment the empty catches, then cancel unfinished film downloads and release memory when the page closes.](visuals/01-hygiene-fixes.png)

## What does Transient-first actually mean?

The [minting article](https://guide.circularsurrealism.com/scroll-scrubbed-films-33-mints-transient-labs/) already covered why the scroll copies live on Transient Labs, and why Filebase is the backup gateway. The quality pass added a follow-up so that each visit really does start there.

On the live homepage, a film's source list begins with Transient Labs' IPFS gateway, `ipfs.transientusercontent.xyz`. If that request does not serve the file, the same path is tried on Filebase. Filebase is the backup, not the first hop. A live check of the homepage on 21 November 2026 confirmed that order is what the site ships, and that both gateways are preconnected in the page.

The visitor should not have to think about gateways. They should just get the film.

## What broke on Juan's Mac?

On 17 November, Juan opened the new homepage on his Mac, in Chrome and in Opera. Every section was stacked at the top of the page, over black.

The cause was not a broken browser. macOS had Reduce motion turned on. The site already listens for that setting (`prefers-reduced-motion`) and switches into still mode, so the scroll-scrubbed films do not run. In the first version of still mode, each section's text box was fixed at the top of the viewport, at full opacity. That is fine when only one section is on screen and the film is doing the motion. When the films are gone and every box stays pinned and visible, the sections land on top of each other.

It was a real bug, and it only showed up because someone used the site the way a lot of people actually use a computer: with an accessibility setting already on.

## What was the fix?

One Grok Build prompt. In still mode, the sections now sit in normal page flow. There is no scrubbing film, and film posters are not used as backgrounds (Slowfreeze's call: those posters were not made to be backgrounds). The theme background shows behind the page. A Stage banner at the top links to [/stage](https://circularsurrealism.com/stage), the room that keeps the original 72-piece hero. Motion mode, for visitors who have not asked the system to reduce motion, is unchanged.

Slowfreeze and Juan checked it both ways, with Reduce motion on and off. It works. A 21 November 2026 check of the live homepage code matches that fix: still mode no longer pins every section to the top of the window.

![Still mode: sections in normal page flow, theme background, no film, and a link to The Stage.](visuals/02-still-mode-fix.png)

## What is the lesson?

Test with accessibility settings, not just with different browsers and devices.

Chrome and Opera on Juan's Mac were both fine. The setting was the difference. A page can look finished in a default browser window and still fail for someone who has Reduce motion, increased contrast, or a larger text size already turned on.

For anyone vibe coding a motion-heavy page, the practical habit is small:

1. Build the motion you want, then turn Reduce motion on and walk the same page.
2. In still mode, put content in normal document flow. Do not leave boxes absolutely or fixedly stacked as if a film were still moving underneath them.
3. Give still-mode visitors a clear next step. Here, that step is The Stage, not a blank or a pile of overlapping titles.
4. Check the same setting after later changes. A new animation can quietly undo the still path.

![Test Reduce motion, not only browsers and screen sizes.](visuals/03-test-reduce-motion.png)

## What can you take from this?

If you have just shipped a motion-heavy page, these are the steps that held up:

1. **Do a quality pass that is not a redesign.** Comment the exceptions you meant to keep. Cancel work the visitor has already left behind. Do not "clean up" intentional guards.
2. **Make the first hop the one you trust.** The plan was already Transient first, Filebase second. The follow-up made each visit start there.
3. **Treat Reduce motion as a first-class view, not an afterthought.** If your page depends on scroll-linked motion, still mode needs its own layout.
4. **Have someone else open it.** The stacked-section bug was found on a family Mac, not in the original test pass.

## What comes next?

The next article, planned for 10 December, is about the piece pages: on-chain activity, large ETH prices with USD beside them, and links that open the source explorer. A short post on the Ledger's explorer links is planned for 11 December.

If you want the whole build of the site rather than this redesign story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 115 lessons ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Built with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
