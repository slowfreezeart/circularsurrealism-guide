---
title: "Piece Pages with On-Chain Activity: Big ETH Prices and Source Explorer Links"
h1: "Piece pages with on-chain activity: a large ETH price, USD beside it, and every link going to its source explorer"
slug: piece-pages-on-chain-activity
description: "How the AI Art piece pages on circularsurrealism.com show on-chain activity, a large ETH price with USD beside it, and links that open Etherscan, Basescan, tzkt or Solscan."
target_keyword: "on-chain activity on nft piece page"
secondary_keywords:
  - "show eth and usd price on nft page"
  - "etherscan links on artist website"
  - "nft piece page transaction history"
canonical: "https://guide.circularsurrealism.com/piece-pages-on-chain-activity/"
og_image: "visuals/cover-piece-pages-on-chain-activity.jpg"
status: ready
suggested_publish: "2026-12-10"
sources_checked: "2026-11-21, rechecked 2026-11-25 (Mystic Orb #55)"
sources_file: "/workspace/site-redesign/piece-activity/notes.md"
sources:
  - "/workspace/site-redesign/piece-activity/notes.md and prompts.md (prompts 1 to 11: explorer token pages, Ledger source links, NativePrice, Sold for / Listed for, piece history, Ledger prices in ETH and USD; prompt 12 optional card marks was not required)"
  - "Live site check, 21 Nov 2026, America/Chicago, via curl: https://circularsurrealism.com/works/yellow-gold, /works/mystic-orb-55, /works/rodeo-118-alive-42, /works/celestial, /works/uninterrupted-frequency, and https://circularsurrealism.com/activity. /ledger returns 404; the Ledger lives at /activity."
  - "Live Yellow Gold: Sold for 0.0333 ETH and $115 at sale (2 Jul 2024), Collected by 0x046e...1f17, activity rows for Sold, Transferred and Minted, Full history on Etherscan, transaction links on etherscan.io/tx/..."
  - "Live Mystic Orb #55, rechecked 25 Nov 2026, America/Chicago: Sold 0.004092 ETH and $10 (sold 2 Sep 2026). The large price on the page shows 0.0041 Ξ ETH and $10 at sale. Last sale line shows $10 · 0.004092 ETH. History row shows 0.0041 Ξ ETH · $10. Full history on Etherscan. /api/listings settled sale for token 28 carries amount 0.004092103439051851 ETH and priceUsd 10."
  - "Live Alive #42 (Rodeo OEs, Base): View on Basescan, Full history on Basescan, Sold 7 editions for $1.75 in the activity list"
  - "Live Celestial (Tezos): sold mark 5 XTZ and $2, activity in XTZ and USD, View on tzkt and Full history on tzkt"
  - "Live Uninterrupted Frequency (Solana): View on Solscan and Full history on Solscan"
  - "Live Ledger JavaScript: a row opens the transaction on the explorer when a hash exists, or the token page (etherscan.io/nft, basescan.org/nft, tzkt.io/.../tokens/.../transfers, solscan.io/token) when it does not. Marketplace URLs are no longer the fallback."
  - "Live You hold and piece-page JavaScript, 21 Nov 2026: Your place in The Circle of Collectors panel; Collected by you pill linking to /hold; /api/holdings returns Base works for a public collector address"
published: "2026-12-10T10:34:27-06:00"
updated: "2026-12-10T10:34:27-06:00"
---

A piece page used to be easy to undercook: a picture, a title, and a button that sent the collector back to a marketplace. On [circularsurrealism.com](https://circularsurrealism.com), Slowfreeze, an AI artist who is not a developer, wanted the page itself to read as a record of the work.

This article is what those pages show now. The first live check was 21 November 2026. Mystic Orb #55 was rechecked on 25 November 2026, after the page started showing the ETH that was paid for that sale. A large native price with USD beside it. A Collected by line. A history of the piece. And links that open the source explorer for that chain, not a generic marketplace profile.

![Cover: A piece page with a large ETH price, USD beside it, and a link to the source explorer.](visuals/cover-piece-pages-on-chain-activity.jpg)

## What does a live piece page show?

[Yellow Gold](https://circularsurrealism.com/works/yellow-gold), a 1/1 on Ethereum, is a clear example. The page carries a Sold mark. Under that mark it says "Sold for," with the date 2 July 2024, then a large **0.0333 Ξ**, the word ETH, and **$115 at sale** in a quieter size beside it. The collector line reads "Collected by 0x046e...1f17," and that name links into The Circle of Collectors.

Lower on the same page is an Activity section titled "History of this AI Art piece." It lists the sale, a transfer, and the mint, each with a date, the from and to addresses in short form, and the price where one exists. "Full history" opens the token page on Etherscan. The sale and mint rows also link to their Etherscan transactions.

That is the pattern the other chains follow, with their own explorers.

## Why show ETH large, and USD beside it?

Collectors think in the currency of the chain, and they also want a familiar dollar figure. The piece page leads with the native amount, then the USD at sale, so neither number has to do all the work.

The rule underneath is strict: do not invent an ETH amount if the record does not have one. When the ETH that was paid is known, the page should show it, with the USD at sale beside it.

[Mystic Orb #55](https://circularsurrealism.com/works/mystic-orb-55) is the live example. It sold on 2 September 2026, in a dollar-priced auction that was paid in ETH. A first check on 21 November 2026 still showed only **$10 at sale**. Rechecked on 25 November 2026, the live page shows **0.004092 ETH** and **$10 at sale**. The large price on the page rounds that ETH to **0.0041 Ξ**. The history still lists the sale and the mint, and "Full history" still opens Etherscan.

On Tezos, the same idea uses XTZ. [Celestial](https://circularsurrealism.com/works/celestial) carries a Sold mark with **5 XTZ** and **$2**, and the activity list keeps both the XTZ amount and the USD beside it.

![Yellow Gold: a large 0.0333 ETH, $115 at sale, and a Collected by line.](visuals/01-yellow-gold-sold-for.png)

## What is in the activity list?

The history is a short timeline of the piece, not a marketplace feed. On the live pages it includes kinds such as Minted, Transferred, and Sold. Each row has a date, a from and to, and a price when the sale is known. A transfer without a known price is shown honestly, as a transfer.

Open editions are called out as editions. On [Alive #42](https://circularsurrealism.com/works/rodeo-118-alive-42), a Rodeo open edition on Base, the activity line reads "Sold · 7 eds" and **$1.75**, and the page notes that 7 of 7 editions sold. "View on" and "Full history" both open [Basescan](https://basescan.org), not a Rodeo profile.

While the page is reading the chain it may show a short "Reading the chain..." note, then fill in any later rows it finds. The catalog history is already on the page, so a slow explorer does not leave the visitor with a blank record.

## Where do the links go?

Every source link is supposed to open the explorer for that chain.

On the live site, that is already how the piece pages and the Ledger behave:

| Chain | Explorer the links open |
|---|---|
| Ethereum | Etherscan, the transaction when a hash exists, or the token page at `/nft/<contract>/<id>` |
| Base | Basescan, in the same way, at `basescan.org` |
| Tezos | tzkt, including `/tokens/<id>/transfers` for the token's history |
| Solana | Solscan, the transaction or the token page |

[Uninterrupted Frequency](https://circularsurrealism.com/works/uninterrupted-frequency), a Solana edition, shows the pattern on that chain: "View on Solscan" and "Full history: Solscan."

This was a deliberate change. The Ledger, at [circularsurrealism.com/activity](https://circularsurrealism.com/activity) (the page is titled Ledger; `/ledger` itself is not a route), used to fall back to a marketplace page when a row had no transaction hash: Transient Labs, Rodeo, OpenSea, and similar. Those are fine collect links. They are not the record of the transfer. Now a Ledger row opens the transaction when the hash is known, or the explorer's token page when it is not. A short post on that before and after is planned for 11 December.

![Four explorers: Etherscan, Basescan, tzkt, and Solscan.](visuals/02-source-explorers.png)

## What does "Collected by you" add?

The "Collected by" line is for everyone. It names the collector of the piece, in short form, and can lead to their place in The Circle.

If the visitor already has a saved address that holds that piece, the page can also show a quiet pill: **Collected by you**. The words are sentence case, so the pill does not compete with the uppercase Sold or Listed marks. It links to [You hold](https://circularsurrealism.com/hold), the room that already shows a collector their wall. It does not open a Connect prompt. The header already has that button.

For the person who owns the piece, that pill takes the place of the "Collected by [buyer]" line, so the two labels are not stacked. Everyone else still sees the collector line. A visitor with no saved address sees the page the usual way.

This is live as of 21 November 2026, in the same week as two related rooms. You hold now includes a panel titled **Your place in The Circle of Collectors**, with a Top Collectors rank and a line for what was "given to the pieces." Collector walls also read Base holdings from the public Base network, so a collector who holds Base pieces, including Rodeo editions, sees those works on their wall. Those rooms have more of their own story later in December. They belong here only as the last step of the piece page: if the work is yours, the site should say so, quietly, and show you where you stand.

![Collected by you on a piece page, linking to You hold.](visuals/03-collected-by-you.png)

## What can you take from this?

If you are vibe coding piece pages for your own AI Art site, these are the rules that held up:

1. **Lead with the native price, then the USD.** A large ETH (or XTZ, or SOL) amount, with the dollar figure beside it, is easier to read than a single mixed line.
2. **Do not invent a number.** If a sale is USD only, show USD only. If the ETH that was paid is known, show that ETH with the USD beside it, as Mystic Orb #55 now does.
3. **Put a short history on the page.** Mint, transfer, and sale belong with the work, not only on a marketplace.
4. **Link to the source explorer, not a fallback store.** Etherscan, Basescan, tzkt, and Solscan are the record. Collect buttons can still go to the marketplace.
5. **Tell the owner the piece is theirs, without adding noise for everyone else.**

## What comes next?

A short post on 11 December will show the Ledger links before and after: they now open Etherscan, Basescan, Solscan, and tzkt. The next article, planned for 13 December, is The Circle of Collectors: portraits, orbs, and the rankings.

If you want the whole build of the site rather than this feature story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 115 lessons ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Built with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*

