---
title: "Walking Around the Earth Knight v2: How Gemini 4 Neon XHigh Rebuilt slowfreeze's Floating Island"
h1: "Walking around the Earth knight v2, built by Gemini 4 Neon XHigh"
slug: earth-knight-v2-gemini
description: "On Dec 31, 2026, slowfreeze walked around his own Earth knight v2 in real time. Gemini 4 Neon XHigh built it on Dec 30: 162,000 knight particles that morph into a floating island with waterfalls, in 23,973 bytes gzip."
target_keyword: "Gemini 4 Neon XHigh 3D particle knight"
canonical: "https://guide.circularsurrealism.com/earth-knight-v2-gemini/"
og_image: "visuals/cover-earth-knight-v2-1600x900-v4.jpg"
status: ready
sources_checked: "2026-12-31"
sources:
  - "/workspace/onchain-knights/engine3d-earth-v2/earth-v2-prompt.txt (Jesús's Dec 30, 11:29 AM CT review notes)"
  - "/workspace/earth-v2-gemini-dec30/runner.log (model gemini-4-neon-xhigh, launch 11:42 AM CT, final DONE 4:49 PM CT, gzip 23973)"
  - "/workspace/earth-v2-gemini-dec30/followup-earth-pass1.txt and followup-earth.txt (island QA passes)"
  - "/workspace/onchain-knights/engine3d-earth-v2/previews/earth/EARTH-V2-REPORT.md (particles, sizes, checks, media specs)"
  - "/workspace/onchain-knights/engine3d-earth-v2/codex-final-pass-brief.md (approval Dec 30, 5:37 PM and 5:41 PM CT, his words)"
  - "/workspace/onchain-knights/engine3d-earth-v2/previews/earth/knight.html.gz (checked Dec 31: 23,973 bytes, same SHA-256 as the report)"
  - "/workspace/catchup-dec31/full-chat.md (Dec 31, 1:13 PM CT walk-around message; play mode fixes)"
  - "/workspace/mission-control-v2/shots-playmode-qa-dec31/ (play mode screenshots and audit-after.json)"
  - "Live X check Dec 31, 2026: @Slowfreeze98 post 2138758871531610493 (4:07 PM CT) already covers the walk-around in short form"
published: "2027-01-01T09:40:54-06:00"
updated: "2027-01-01T09:40:54-06:00"
---


![Walking Around the Earth Knight v2 cover: the Earth knight v2 and its floating island, black with dark gold.](visuals/cover-earth-knight-v2-1600x900-v4.jpg)

On Dec 31, 2026, at 1:13 PM CT, slowfreeze wrote that he loved "being able to experience it for the first time in real time my own knights". He had walked around the Earth knight so far, and called it amazing.

The knight he walked around is the Earth knight v2, built by Gemini 4 Neon XHigh on Dec 30. It is a real-time 3D particle knight on the Slowfreeze Engine. The knight is made of 162,000 particles, and it morphs into a floating mountain island with waterfalls. The whole piece is 23,973 bytes gzip, which fits in 1 SSTORE2 chunk.

This is how that v2 was built, what slowfreeze asked for, and what play mode lets him do around it.

## Dec 30: the body was better, the colors were darker

On Dec 30 at 11:29 AM CT, slowfreeze reviewed a before and after board of the Earth knight. His notes set the whole v2 job:

- The body in the cleanup version was better, so it had to stay.
- The colors were too dark. He liked the shining, glowing colors of the earlier version much more.
- He still did not like the symbol, including how the roots looked at the bottom. If it was an island, "it should be 1000 times better".
- If there were going to be waterfalls and details like that, "they have to be the best of the best created".

The Gemini session started at 11:42 AM CT, running gemini-4-neon-xhigh. Its first build finished at 12:13 PM CT at 23,831 bytes gzip. Two follow-up passes then focused on the island alone.

## What stayed locked

The v2 keeps the cleanup body exactly. The build report checked all 162,000 knight particles against the cleanup version: positions, sizes and normals all matched, with a maximum difference of 0. That keeps the pose, the helm, the full depth of the 90 degree side profile, and the sabatons.

On that same body, the shining emerald, teal and gold glow came back. The palette stays at those three hues. A color check across the loop and the fly-through found no rainbow or multicolor pixels.

## The island, rebuilt

The first v2 symbol read as a glass temple with column-like supports, with gold bands that looked like rings and a crystal spike underneath. The follow-up passes asked for an opaque island of sculpted rock, moss and stone, taken from slowfreeze's own Earth AI Art references.

What the island pass changed:

- **Rock:** diagonal cliff layers and fractured cliff ribs replaced smooth cone peaks and stacked slabs. No rings, halos or circular bands.
- **Plants:** windswept canopy trees, arching ferns and cliff vines. No dangling roots under the island.
- **Small islands:** the 4 rocks floating around the island were rebuilt with layered rock, small trees and ferns.
- **Underside:** a carved rocky base with glowing emerald and teal cracks, in place of the crystal spike.
- **Waterfalls:** three cascades come out of carved rock springs and follow the cliff down, then settle into soft mist pools.
- **Morph:** the knight's particles move through an eased swirl and settle into the island, with no abrupt jumps.

![The Earth v2 floating island with three waterfalls and small floating rocks, from the full-resolution fly-through.](visuals/inline-02-island-1600x900-v4.jpg)

## The numbers

| Item | Value |
| --- | --- |
| Knight particles | 162,000 |
| Particles in the whole piece | 184,000 |
| knight.html raw size | 54,713 bytes |
| knight.html gzip size | 23,973 bytes (limit 24,000, 27 bytes to spare) |
| SSTORE2 chunks | 1 |
| Loop | 1080x1350, 30 fps, 540 frames, 18.00 seconds |
| Fly-through | 1280x720, 30 fps, 900 frames, 30.00 seconds |

The build passed its checks: the build script, 4 of 4 tests, the verify script, the navigation check on a 390x844 phone screen, and a full decode of both videos with 0 errors.

The final island pass finished at 4:49 PM CT on Dec 30. slowfreeze approved it that evening, at 5:37 PM CT and again at 5:41 PM CT, saying "the island was done very well", with perfect waterfalls and very good work. On Dec 31, the saved file is still 23,973 bytes, with the same checksum as the report.

## Play mode: walking around the knight

Play mode is part of mission control, slowfreeze's private studio dashboard. It shows the knight live in the browser. The screen says how to move: drag to orbit, pinch to zoom.

The controls on screen:

- **Camera views:** HERO, FEET, SIDE / HANDS, SYMBOL and RESET.
- **Movement:** a thumbstick marked IN, OUT, L and R, plus up and down buttons.
- **Form and time:** MORPH, PAUSE, and a speed button that cycles through 1x, 0.5x and 0.25x.
- **Form label:** the top of the screen says KNIGHT FORM or SYMBOL FORM, so it is always clear which form is showing.

![Play mode on the Earth knight v2, on a phone-sized screen.](visuals/inline-03-play-mode-1200x1800-v2.jpg)

On Dec 31, after slowfreeze asked for a deep test of every control, a test pass found and fixed several play mode bugs, and the fixes went live the same day:

- FEET showed the full body on every clan. It now zooms in on the sabatons.
- Every camera tap reloaded the whole knight, with a 3 to 7 second freeze. The camera now glides.
- The movement buttons missed quick taps on phones, so play mode now has the thumbstick plus up and down buttons.
- HERO could open on the island, because the knight's own 18 second loop switched forms by itself. HERO, FEET, SIDE and RESET now always show the knight, and SYMBOL or MORPH turns it into the island.

## What to take from it

When an AI model rebuilds a piece of AI Art, slowfreeze's notes split the job: keep what already works, and name exactly what falls short. Here the body stayed locked to the particle, the colors went back to the earlier glow, and only the island was rebuilt. Then the result was checked against numbers, and looked at closely, before he gave his yes.

slowfreeze, AI Art by Circular Surrealism.

*Written with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
