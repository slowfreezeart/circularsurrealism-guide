---
title: "Reading Solana Holdings for Free After Mallow Needed a Key"
h1: "Reading Solana holdings for free: 18 editions, a public network, and why Mallow needed a key"
slug: solana-holdings-for-free
description: "How 18 Solana NFT editions on an AI Art site were checked through Solana's public network, for free, after Mallow's holder list needed an API key."
target_keyword: "read solana nft holders without api key"
secondary_keywords:
  - "mallow api key holders"
  - "solana nft current holders public rpc"
  - "check solana nft editions for free"
canonical: "https://guide.circularsurrealism.com/solana-holdings-for-free/"
og_image: "visuals/cover-solana-holdings-for-free.jpg"
status: ready
series: "The Circle of Collectors"
series_part: 2
suggested_publish: "2026-12-16"
sources_checked: "2026-11-21"
sources_file: "/workspace/site-redesign/collectors/notes.md"
sources:
  - "/workspace/site-redesign/collectors/notes.md, Solana holders section (checked 19 November 2026, 4:43 PM Central Time, America/Chicago)"
  - "/workspace/site-redesign/collectors/data/solana-balances.json (checkedAt 2026-11-19T16:43:00-06:00; 18 editions; 7 Turquoise days at NYC, 11 Uninterrupted Frequency)"
  - "Live page https://circularsurrealism.com/collectors checked 21 November 2026 (The Circle of Collectors is live; Solana is one of the four chain filters)"
published: "2026-12-16T10:30:16-06:00"
updated: "2026-12-16T10:30:16-06:00"
---

A collectors page is only as honest as who still holds a piece. For Ethereum, Base and Tezos, that question had a public path. For Solana, the marketplace did not.

Slowfreeze needed current holders for the 18 Solana NFT editions recorded in his Ledger, so [The Circle of Collectors](https://circularsurrealism.com/collectors) could show who still holds those editions, and who collected one that has since been burned or moved. The two editions are Turquoise days at NYC (7 editions) and Uninterrupted Frequency (11 editions). The marketplace for those editions is Mallow. A public holder list was not available there without an API key.

This article is how those 18 editions were checked through Solana's public network instead, for free, on 19 November 2026, at 4:43 PM Central Time (America/Chicago). The figures below come from that dated check, and they should be re-read before anyone treats them as today's holdings. The [Circle of Collectors article](https://guide.circularsurrealism.com/circle-of-collectors/) covers the live page itself.

![Cover: 18 Solana editions checked through the public network, after Mallow needed a key.](visuals/cover-solana-holdings-for-free.jpg)

## Why not read the holders from Mallow?

The first place to look was the public Mallow surface: the two edition pages, and Slowfreeze's public Mallow profile. Those pages load as a public site, but they are a JavaScript app and they do not include a holder list in the public HTML.

The documented API at api.mallow.art was tried next, without signing in and without creating a key. Artwork and edition reads returned 401 without an `x-api-key`. Only fee and staking reads were available without a key. That was enough to stop. A 401 is a boundary, not an invitation to work around it.

Mallow also has an "Export holders" tool. That tool is for a signed-in creator. It was not used. No sign-in and no API key were used for this check.

So the marketplace could show the editions, and it could not, from its public surface, answer who holds each edition today.

![Mallow's public pages have no holder list; artwork and edition API reads needed a key and returned 401.](visuals/01-mallow-needed-a-key.png)

## What was checked on Solana's public network?

The 18 Ledger NFT editions were then read from public, documented Solana RPC, with no key. The two master editions stay with the artist and are not ranked as collector holdings. The check was only the 18 editions that were sold.

The result, as of 19 November 2026, 4:43 PM Central Time (America/Chicago):

- All 18 editions were resolved.
- 15 of the 18 still exist. 3 were burned, and their supply is 0.
- 13 wallets hold the 15 remaining editions today. Two of those wallets hold 2 editions each.
- 11 of the 15 remaining editions are still in the original buyer's wallet.
- 3 of the 15 were transferred after the original sale.

Those numbers add up. 11 still with the original buyer, plus 3 transfers, is 15 living editions. 15 living editions held by 13 wallets, because two collectors hold two editions each. 16 original buyers plus the 2 new wallets that received a transfer is 18 Solana wallets on The Circle of Collectors. 13 of those 18 hold a Solana piece today. The buyers who no longer hold an edition stay on the list as collectors who have since passed it on, or whose edition was later burned.

![The 19 November 2026 check: 18 editions resolved, 15 still exist, 3 burned, 13 wallets hold them.](visuals/02-eighteen-prints-result.png)

## What happened to the three burned editions?

Both burned Turquoise editions were originally bought by the same wallet, `AiBWVkRx…qxvQ`. That wallet later burned them: one on 30 May 2024, at 2:02 AM Central Time (America/Chicago), and one on 9 July 2024, at 2:33 AM Central Time (America/Chicago).

One Uninterrupted Frequency edition was originally bought by `9ZBrm5Be…rhP3`. It was later moved, then burned by `46S5bgHq…H2Yg` on 5 June 2025, at 1:37 AM Central Time (America/Chicago).

Those original buyers stay in The Circle as collectors who no longer hold the piece. A burn is part of the record. It is not dropped from the circle just because the edition is gone.

## What happened to the three transfers?

The three editions that still exist, but are no longer in the original buyer's wallet, moved like this:

- One Turquoise edition went from `A61Be3Fk…kYSE` to `2Dwngbwh…SoD3u` on 5 April 2024, at 4:43 PM Central Time (America/Chicago). That second wallet already held an Uninterrupted Frequency edition, so it now holds 2.
- One Frequency edition went from `54CdDxLa…2ugpx` to a new collector, `CAcqSn3q…2AE9`, on 8 July 2024, at 11:58 PM Central Time (America/Chicago).
- One Frequency edition went from `GL2NMbzV…bi5ZC` to a new collector, `9SrioSEM…P3tg`, on 8 April 2026, at 11:09 AM Central Time (America/Chicago).

A received transfer counts as collected. If there was no price in the transaction, it is recorded as a received transfer with no price, the same way an unpaid transfer is treated on Ethereum or Base. The new holders join the circle. The original buyers stay on the list if they no longer hold that edition.

![11 editions still with the original buyer, 3 transferred, 3 burned, dated 19 November 2026.](visuals/03-still-held-transferred-burned.png)

## Why leave this on a snapshot?

A later prompt in the collectors build could have tried to refresh Solana holdings live, on the server, each time the page loaded. That path was left alone.

A live route would still have had to call public Solana RPC with no key. Public methods can be rate-limited. Some public endpoints block indexed lookups. Reading only the original token accounts would miss a later transfer, unless the route also walked later signatures. The live host may also be unable to reach those public endpoints reliably. None of that is a reason to add an API key or an environment variable to the site.

The safe path is the one that was used: a dated snapshot, plus a re-run of the same public check when the holdings need to be refreshed. The Circle of Collectors can stay live in the meantime, with Solana on that snapshot, and with an honest date on the check.

This article does not walk through request-by-request RPC calls. The useful lesson is smaller than a playbook. If a marketplace's public surface will not list holders, and its API asks for a key, a public network you already have the mints for may still answer the question, for free, if you are willing to date the result and re-check it later.

![A dated snapshot plus a later re-check, rather than a live refresh that needs a key.](visuals/04-snapshot-not-a-live-refresh.png)

## What can you take from this?

1. A public marketplace page can show the work and still not list current holders.
2. If artwork or edition API reads return 401 without a key, stop there. Do not sign in to use a creator export just to fill a public page.
3. If you already know the mints, Solana's public network can answer who holds them, with no key.
4. Burns and transfers belong in the record. Original buyers stay in the circle even when they no longer hold the edition.
5. A dated snapshot, plus a later re-check, can be more honest than a fragile live refresh.

On 21 November 2026, The Circle of Collectors was live, with Solana as one of the four chain filters. The Solana holder counts in this article are still the 19 November 2026 check. Re-read them before treating them as current.

## What comes next?

The Circle of Collectors is already live at [circularsurrealism.com/collectors](https://circularsurrealism.com/collectors). If you hold a Solana edition, or any other Slowfreeze piece, [You hold](https://circularsurrealism.com/hold) can show your place in the circle once an address is known.

A later stats post should re-read the live collectors totals on the day it goes out, rather than reuse the November figures in these articles.

If you want the whole build of the site rather than this Solana-holdings story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 115 lessons ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Built with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
