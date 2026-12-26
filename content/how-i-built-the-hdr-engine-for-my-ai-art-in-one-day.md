---
title: "How I built the HDR engine for my AI Art in one day"
h1: "How I built the HDR engine for my AI Art in one day"
slug: how-i-built-the-hdr-engine-for-my-ai-art-in-one-day
description: "How I vibe coded the HDR engine behind HDR Grade from my phone in one day, for my AI Art, with the real numbers and the honest scores."
canonical: "https://guide.circularsurrealism.com/how-i-built-the-hdr-engine-for-my-ai-art-in-one-day/"
og_image: "visuals/cover-how-i-built-the-hdr-engine-for-my-ai-art-in-one-day.jpg"
status: ready
suggested_publish: "2026-12-26"
sources_checked: "2026-12-06"
sources:
  - "/workspace/content/december/drafts/hdr-grade-article/hub-article.md, approved Dec 6, 2026 3:28 PM CT (t6538u)"
published: "2026-12-26T10:38:18-06:00"
updated: "2026-12-26T10:38:18-06:00"
---

![Cover: How I built the HDR engine for my AI Art in one day.](visuals/cover-how-i-built-the-hdr-engine-for-my-ai-art-in-one-day.jpg)

This is the free hub reading of the same piece as the X Article. The words are the same. Nothing here is a store page.

I was tired of finishing my AI Art 1/1s in a monthly photo app that was built for cameras, not for the last pass on a Midjourney file. I wanted one tool that could take a flat 2K original to an HDR master, a feed file, and a print file, in one pass, without smearing the grain or the linework.

On Friday, Nov 27, 2026, I vibe coded that tool from my phone.

![HDR Grade by Slowfreeze lockup, official v2 mark](visuals/hdrflag-XB-HDRIDEA-0128-lockup-v2.jpg)

By the end of the day, two pull requests were on main, 61 tests were passing, and I had a master of Vintage Knight #8 that round tripped within 0.34 nits. That engine is HDR Grade. The hosted Studio is live at hdrgrade.com.

This is the real build, with the real numbers. It is not a sales page.

## The itch

A monthly photo subscription was the wrong tool for my 1/1s. Those apps are great at catalogs, masks, and camera RAW. That is not the job I had.

The job is HDR mastering, upscaling, and print, in one pass, on clean AI Art. The highlights already sit close to white when the file leaves the generator. If you push them in a space that cannot go above white, the glow turns to chalk, and the texture goes with it. I needed a focused studio that would keep the texture and still let the light go up.

## Three layers, from a phone

I did not type the engine at a laptop all day. I steered it from my phone.

I sent Lightroom references and said yes or no on the look, often at max zoom. Grok Bot turned that direction into specs, ran ffprobe and round trip checks, and would not let an untagged or over-hot master through. Two cloud agents wrote the grader, the Studio, the upscaler, Auto-Grade, and the tests, in isolated machines.

That is the vibe coding I actually used: I stayed in charge of taste, and the agents did the volume.

![Three layers of the build: me on the phone, Grok Bot, and two cloud agents](visuals/hdrflag-TH-HDRIDEA-0127-three-layer-v2.jpg)

Pull request #1 merged at 12:15 PM CT. Pull request #2 merged at 2:29 PM CT, with 61 tests passing on main.

## Matching my Lightroom look

The first serious plate was Vintage Knight #8, the piece I still calibrate against.

The first pass was off. The average error against my Lightroom reference was 169.7 nits, and the median was 17.8 against Lightroom's 32.1. The v2 tone pass cut that error 3.5 times, down to 48.4 nits.

![Vintage Knight #8 calibration v2, three panels: before, Lightroom After, and hdr-grade v2](visuals/hdrflag-vk8-calibration-sdr-v2.jpg)

![Vintage Knight #8, red marks the area above SDR white in Lightroom After and in hdr-grade v2](visuals/hdrflag-vk8-calibration-hdr-clip-v2.jpg)

The overlap of the bright areas rose from 0.744 to 0.866, and the median moved to 28.2, much closer to Lightroom.

The grade was getting there. The file still was not.

## The bug was in the tags

The color tags inside the file were wrong. ffmpeg had left the container at CICP 2/2/6. My own inspect tool read the master as sRGB. A forced HDR decode pushed a 3,248 nit peak to about 6,453.

The grade was right. The container was lying.

We patched the tags to CICP 12/16/6, full range. ffprobe now reads the file as full range 10-bit 4:4:4 PQ Display P3. The 100% Vintage Knight #8 master is 38.96 MiB, with MaxCLL 3,248 and MaxFALL 199, and it round trips at 0.34 nits MAE.

If you are vibe coding an image tool, check the tags in the file, not only the picture.

![Real hdr-grade inspect output on Vintage Knight #8, CICP 2/2/6 before and CICP 12/16/6 after](visuals/hdrflag-X98-HDRIDEA-0124-inspect-before-after-v2.jpg)

## Upscale first, then Auto-Grade

The finishing order matters. Upscale first, 2x per side, so the canvas has 4x the pixels. HDR and the color grade go last, on the full size file.

![Finishing order: Midjourney 2K, upscale 2x per side, then HDR and color grade](visuals/hdrflag-TH-HDRIDEA-0117-order-v2.jpg)

On a new 1952 x 2480 raw, that produced a 3904 x 4960 master, 19.36 megapixels. The upscaler is plain Lanczos math in linear light, with anti-ringing. It does not invent micro-detail. On clean 2K AI Art, that is the feature. A neural model can smear grain and redraw linework. HDR Grade has neural models now, for weak or compressed JPEGs. They are not the default for my finals.

![100% crop of the flat 1952 x 2480 raw next to a 2x Lanczos from the same file](visuals/hdrflag-X98-HDRIDEA-0126-lanczos-crop-v2.jpg)

Then Auto-Grade took a first pass at exposure +0.28, highlights +39, whites +40, and a 700 nit peak. A softer pass, exposure +0.08, highlights +22, whites +32, peaked at 553 nits. I picked 553. The glow stayed, and the concentric circles on the robe stayed readable. That same day I folded the softer rule into Auto-Grade. Moody frames still get the full punch.

![Same robe crop at 700 nits and at 553 nits. The 553 pass keeps the circles readable](visuals/hdrflag-XB-HDRIDEA-0125-robe-700-vs-553-v2.jpg)

Water Dame was the first 1/1 I finished through the whole pipeline. Midjourney 2K, upscaled to 3904 x 4960, then graded last. The HDR master peaks at 555 nits. The finals set also has a print file in Adobe RGB, one in sRGB, and a Post to X file at 4096 px.

![Water Dame, the official Post to X file, the first 1/1 through the whole pipeline](visuals/hdrflag-X98-HDRIDEA-0121-water-dame.jpg)

## Honest scores, no hype

I asked for a humble readout, and I am keeping it.

HDR mastering and 10-bit 4:4:4 PQ export: 9 out of 10. This part holds up. Most indie tools, and even some paid ones, get the color tags or the chroma wrong.

Lanczos on clean 2K AI Art: 8.5 to 9 out of 10. It keeps grain, texture, and linework.

Rescue upscaling of tiny, soft, or blocky files: 5 out of 10 without a neural model, because math cannot invent detail that is not there. The optional neural models are how that gap closes for other people's files, and for my older or softer ones.

HDR Grade is not a Lightroom replacement for photographers. It has no catalog, no local masks, no spot healing, and no camera RAW. It is a focused HDR mastering, upscaling, and print studio, purpose built for AI Art 1/1s. That is enough.

![Honest scores from the Nov 27 readout: 9 out of 10, 8.5 to 9 out of 10, and 5 out of 10](visuals/hdrflag-honest-scores-v2.jpg)

## How it is shared now

The core is free, with no watermark. You get the full Studio, the True HDR and Gallery Neutral presets, a web 10-bit HDR file, an sRGB JPG, a Post to X JPG, and peak nits inspect.

Pro is a one-time key, not a monthly bill, for up to three browsers. It adds the archival 4:4:4 PQ masters, Super Resolution, Smart Auto-Grade, print JPGs, batch export, and the Midnight Chrome and Liquid Gold presets.

One mention is enough. This article is the build, not a store page.

The hosted Studio lives at hdrgrade.com.

![Public hdrgrade.com/healthz reply captured Dec 6, 2026, status ok, version 0.4.0, public mode on](visuals/hdrflag-XB-HDRIDEA-0123-healthz-v2.jpg)

![Official v2 logo, original Midjourney mark next to the grade from HDR Grade](visuals/hdrflag-XB-HDRIDEA-0120-logo-before-after-v2.jpg)

As of Dec 6, 2026, /healthz answered with status ok, version 0.4.0, public mode on. Recheck that if you are reading this later. The machine has 8 GB, so the hosted cap is 30 megapixels in and out, and batches are 24 images and 200 MB, done one after another. I would rather write the limits down than let someone find them halfway.

![Hosted Studio caps: 8 GB, 30 megapixels, 24 images, 200 MB](visuals/hdrflag-XB-HDRIDEA-0118-cap-card-v2.jpg)

## The point

The point is not that a tool appeared overnight. The point is that I stayed in charge of the look, a lead bot refused to ship a master with the wrong tags, and two cloud agents did the heavy engineering in public quality tests, 41 in the first phase and 61 on main, in a single day.

If you finish AI Art for a living, this is the last pass I wanted and did not have. If you are vibe coding your own tools, check the tags, keep the artist in charge of taste, and write the limits down.

hdrgrade.com
