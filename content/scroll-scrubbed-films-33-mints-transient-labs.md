---
title: "Scroll-Scrubbed Films and 33 Mints on Transient Labs"
h1: "Scroll-scrubbed films and 33 mints: lighter copies, then IPFS hosting"
slug: scroll-scrubbed-films-33-mints-transient-labs
description: "How 33 scroll-scrubbed AI Art films, 745.8 MB in all, were minted on Transient Labs so a new homepage could stream them from IPFS."
target_keyword: "mint videos on transient labs for ipfs"
secondary_keywords:
  - "scroll scrubbed video homepage"
  - "host website video on ipfs"
  - "transient labs ipfs video"
canonical: "https://guide.circularsurrealism.com/scroll-scrubbed-films-33-mints-transient-labs/"
og_image: "visuals/cover-scroll-films-33-mints.jpg"
status: ready
series: "Homepage redesign"
series_part: 2
suggested_publish: "2026-12-03"
sources_checked: "2026-11-21"
sources_file: "/workspace/content/redesign-week/notes.md"
sources:
  - "/workspace/content/redesign-week/notes.md (33 films, 782,067,656 bytes, H.264 all-intra, moov at the start, Aetherion 9.3 MB, Mystic Orb #57 51.9 MB, separate wallet, contract 0xe3e15020e33961e7060bca554f3e659953217e9b, all 33 SHA-256 verified)"
  - "/workspace/site-redesign/test-previews/mint-all/verification.md (33 of 33 OK, 745.8 MB, BK • Scroll Copies)"
  - "/workspace/site-redesign/test-previews/mint-test/report.md (V3rtex token 1 test, Range streaming, poster until first frame, Fast 4G 11-14 s to first frame, Filebase backup)"
  - "/workspace/site-redesign/move-plan.md (one film per load, do not upload the 746 MB folder, no 4K original as fallback)"
published: "2026-12-03T10:19:31-06:00"
updated: "2026-12-03T10:19:31-06:00"
---

A scroll-scrubbed homepage depends on the file behind the scroll. If that file is a 4K original, a phone can wait a long time for the first frame. If it is a tiny card loop, the picture is too light for a full-screen stage.

For the new [circularsurrealism.com](https://circularsurrealism.com) homepage, Slowfreeze needed a third kind of file: a lighter scroll copy of each short film, hosted in a way the live site could stream, without uploading hundreds of megabytes into Grok Build.

This article is that work. 33 scroll copies were made, checked, and minted on Transient Labs so they could play from IPFS. The [plan that led here](https://guide.circularsurrealism.com/from-the-reel-to-a-pear-style-plan/) is the first article in this series. The local test copy and the four-prompt move are next.

![Cover: 33 scroll-copy short films minted on Transient Labs for IPFS hosting.](visuals/cover-scroll-films-33-mints.jpg)

## Why not use the files the site already had?

The site already had two versions of these films, and neither was right for a full-viewport scroll.

Work pages already play the catalog originals, the 4K short films. Those files are the quality of the practice, and they stay on the work pages. They are too heavy to pull in as the entire homepage background, and some of them keep their metadata at the end of the file, which slows the first seek.

The small card loops under `/cards/` are the other extreme. An earlier hub article, [how an AI-built site was made lighter on phones](https://guide.circularsurrealism.com/make-ai-built-website-load-faster/), covers those 720p loops and the card-size images. That work stands. This step is different. A homepage film has to fill the screen and scrub as the visitor scrolls, so it needs more than a card preview and less than the 4K original.

The scroll copies were encoded as H.264, all-intra, with the `moov` atom at the start of the file. All-intra means every frame is a keyframe, so a mid-file scrub can land on an exact frame. Fast-start metadata means the browser can find the layout of the file before the whole download finishes.

There are 33 of those copies, one for each film in the homepage pools: 15 landscape films for desktop, 18 portrait films for phones. Together they weigh 782,067,656 bytes, which is 745.8 MB. The smallest is Aetherion • Celestial Knight #1, at 9.3 MB. The largest is Mystic Orb #57, at 51.9 MB. Mystic Orb #55 is also in that large group, at 47.9 MB.

![The 33 scroll copies: 745.8 MB in all, from 9.3 MB (Aetherion) to 51.9 MB (Mystic Orb #57).](visuals/01-33-films-size-range.png)

## Why mint them instead of uploading the folder?

The new homepage is built and hosted in Grok Build. Uploading a 745.8 MB folder of video, or the even larger local encode set around it, was the main way the move could fail. The written move plan said not to add those `.mp4` files to the project. The films needed a host that already supported byte-range requests, so the first frame could appear before the whole file arrived.

Transient Labs already hosts Slowfreeze's short films on IPFS. The idea was to mint a separate set of tokens, called scroll copies, on a contract that is only for this hosting job. The live homepage would then play each film from its minted URL:

`https://ipfs.transientusercontent.xyz/ipfs/<cid>/media`

The matching poster is the `/thumbnail` on the same CID. The same CID on Filebase is the backup gateway.

These tokens were minted from a separate wallet, so the scroll copies get IPFS hosting without showing in his collections. The contract is `0xe3e15020e33961e7060bca554f3e659953217e9b`, named "BK • Scroll Copies", on Ethereum. The collection is on Transient Labs at [this contract page](https://www.transient.xyz/nfts/ethereum/0xe3e15020e33961e7060bca554f3e659953217e9b).

## What did the first test mint prove?

Before minting the set, one film was minted and checked on its own. Token 1 is V3rtex • Glitched Knight #3 scroll copy, a 25,135,244 byte portrait file (about 24.0 MB). The check was read-only: no new mint, no wallet use, no change to the live homepage. Gateway probes were taken on 16 November 2026 at about 6:47 PM Central Time (America/Chicago).

The minted file matched the local scroll copy by size, SHA-256, codec, picture size, frame count, and fast-start layout. Downloads from Transient's gateway, Filebase, and Pinata all matched the local bytes. The minted copy is the scroll file, not the 4K original.

Gateway behavior mattered more than a raw speed score. Several public IPFS gateways were unusable at the time of the test. Transient's gateway and Filebase both answered with `Accept-Ranges: bytes` and served a partial request, which is what Range streaming needs. Pinata returned the correct bytes, but it was too slow for a first paint. The plan used Transient as the primary URL and Filebase as the backup.

Playback was checked on the local test page, on phone and desktop, including a Fast 4G throttle (9 Mbps down, 1.5 Mbps up, 60 ms RTT). On a normal connection, the minted film was as snappy as the local file once it was in, with the first frame in tens of milliseconds. On Fast 4G, Range plus fast-start showed the first frame in about 11 to 14 seconds, before the whole 24 MB file had arrived. Mid-file seeks stayed accurate, but they could take 1 to 3 seconds until the file was fully buffered. The video never went black.

That test also fixed how the page waits. An earlier stall timer had jumped to the local file even while a minted download was still moving. The wait is now progress-aware: it only falls back after 12 seconds with no bytes, no progress, and no frame. The poster stays visible until the first video frame is painted. Only the current film is prefetched, not all 33.

![First a single test mint (V3rtex, token 1), then all 33 copies, each SHA-256 matched to the local file.](visuals/02-test-mint-then-33.png)

## Did all 33 copies match?

Yes. After the set was minted, every token was read on-chain, the `/media` file was downloaded from Transient's gateway, and the bytes were SHA-256 matched to the local scroll copy. Every local 720intra file matched as well. `totalSupply()` was 33.

The result, recorded in the verification report, was 33 of 33 OK. No missing, duplicated, mismatched, or transcoded files. Combined size: 782,067,656 bytes (745.8 MB). Posters are the matching `/thumbnail` on the same CID, served as JPEG, with CORS open and byte-range support.

A few token names in the metadata omit the words "scroll copy," or spell An0malix without the zero. Those are naming notes, not file problems. The bytes still match.

The live homepage plays one of these films per load, from the orientation pool that fits the device. It shows the poster until the first frame, streams with Range requests, and uses Filebase only as a backup. It does not fall back to the 4K originals. Those are a different encode, and they are much heavier.

![How one film loads: poster until the first frame, Range streaming from Transient, Filebase as backup, one film per load.](visuals/03-how-one-film-loads.png)

## What can you take from this?

If you want full-screen, scroll-scrubbed film on a vibe coded site, these are the results that mattered here:

1. **Make a copy for the job.** The 4K original and the card loop were already doing other work. The scroll needed its own file.
2. **Test one mint before the set.** V3rtex proved the bytes, the gateway, and the first-frame behavior before the other 32 were minted.
3. **Host for Range requests, not as a folder in the builder.** The 745.8 MB set stays on IPFS. Grok Build never had to receive those files.
4. **Keep the copies out of the public collection.** A separate wallet and a contract used only for these scroll copies kept the hosting tokens off the artist's collection pages.
5. **Load one film, and keep the poster up until a frame is painted.** Prefetching all 33 would have asked a visitor for the whole set at once.

## What comes next?

Next in this series: **the local test copy and the four-prompt move**, how the redesign was proven on a local branch with a backup tag, then pasted into Grok Build in four prompts, plus the hydration fix that stopped a blank preview from going live.

If you want the whole build of the site rather than this redesign story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 115 lessons ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Written with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
