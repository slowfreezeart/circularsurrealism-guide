---
title: "Wallet Connect Meets The Circle of Collectors, Read Only"
h1: "Wallet Connect meets The Circle of Collectors: how a read-only connect finds your place on an AI Art site"
slug: wallet-connect-circle-of-collectors
description: "How a read-only wallet connect on an AI Art site finds your place in The Circle of Collectors across Ethereum, Base, Tezos and Solana, with no signing."
target_keyword: "wallet connect collectors page nft artist site"
secondary_keywords:
  - "show collector rank when wallet connects"
  - "read only wallet connect nft holdings"
  - "connect wallet see which nfts you hold from an artist"
canonical: "https://guide.circularsurrealism.com/wallet-connect-circle-of-collectors/"
og_image: "visuals/cover-wallet-connect-circle-of-collectors.jpg"
status: ready
series: "The Circle of Collectors"
series_part: 3
suggested_publish: "2026-12-17"
sources_checked: "2026-12-17"
sources:
  - "Live https://circularsurrealism.com/hold, HTTP 200, checked 17 December 2026 about 11:40 AM Central Time (America/Chicago). Live bundle hold-Bmt27hcX.js contains 'Your place in The Circle of Collectors', 'See them in The Circle' and 'never asks to send, transfer, approve, or sign'."
  - "Live https://circularsurrealism.com/collectors, checked 17 December 2026: 197 collectors, 186 hold a piece today, 4 chains."
  - "Live https://circularsurrealism.com/api/holdings?eth=0x...dEaD, checked 17 December 2026: HTTP 200, {\"works\":[]}, about 6.6 s on that call."
  - "Site source /workspace/cs-flows (origin slowfreezeart/circularsurrealism): src/routes/hold.tsx, src/lib/hold-circle.ts, src/lib/wallet.ts, src/lib/holdings.ts, src/routes/api/holdings.ts, src/components/collected-by-you.tsx, src/routes/collectors.tsx."
  - "Workstream memory circularsurrealism-com-redesign: Y1 (You hold restyle plus Circle panel) and Y2 (Collected by you pill) published 21 November 2026; live Circle of Collectors published 25 November 2026."
published: "2026-12-17T13:03:10-06:00"
updated: "2026-12-17T13:03:10-06:00"
---

Most connect buttons stop at an address and a balance. On [circularsurrealism.com](https://circularsurrealism.com), the AI Art site Slowfreeze vibe coded in Grok Build, a connected wallet also finds its owner's place in [The Circle of Collectors](https://circularsurrealism.com/collectors): their rank, what they gave to the pieces, and how many pieces they still hold.

The tie-in has been live since 21 November 2026. It was checked again on the live site on 17 December 2026: the [You hold](https://circularsurrealism.com/hold) page answers, its live code carries the "Your place in The Circle of Collectors" panel, and the collectors page shows 197 collectors, 186 who hold a piece today, across 4 chains. Those totals move as new sales land, so re-read the page on the day you cite them.

It stays read only. Connect shares a public address and nothing else. It can look. It cannot take.

![Cover: Wallet Connect meets The Circle of Collectors, read only.](visuals/cover-wallet-connect-circle-of-collectors.jpg)

## What happens when a collector connects?

You hold has three cards, one per chain family:

- **Ethereum / Base:** WalletConnect, Rabby, MetaMask, Coinbase, or paste an address. The WalletConnect session covers Ethereum mainnet and Base (eip155:1 and eip155:8453).
- **Tezos:** Temple, Kukai, Beacon, or a tz1 / tz2 address.
- **Solana:** WalletConnect, Phantom, Backpack, or paste.

Once an address is known, by connect or by paste, two things happen at the same time.

1. The house asks its own holdings route which works from this museum sit in that wallet, and hangs them under "In this house."
2. The page checks the address against The Circle of Collectors. If it belongs to a ranked collector, a panel opens above the wall: "Your place in The Circle of Collectors."

That panel shows three numbers and a link:

- **Top Collectors:** the collector's number in the default ranking, ETH given to the pieces, primary and secondary.
- **Given to the pieces:** the amount, in its own unit when the record is in XTZ or SOL.
- **Pieces held:** how many they hold today.
- **See them in The Circle:** opens that collector inside the live collectors page.

![You hold with a ranked wallet: the place panel above the wall. Address cropped.](visuals/01-you-hold-place-panel.png)

## Why is it safe to connect?

The page says it in plain words before anyone taps Connect: "Read only. Connect only shares the public address so the museum can hang what you hold. It never asks to send, transfer, approve, or sign."

The code backs that up. Across the site source, there is no call that asks a wallet to sign a message, sign a transaction, or send one. The connect step only asks the wallet for its account. Everything after that is a public read:

| What is read | Where it comes from | Key needed? |
| --- | --- | --- |
| Ethereum pieces | eth.blockscout.com token instances, only for the site's own contracts | No |
| Base pieces | Base public RPC (mainnet.base.org) | No |
| Tezos pieces | api.tzkt.io token balances | No |
| Solana editions | Solana public RPC (api.mainnet-beta.solana.com), both token programs | No |
| ENS names | api.ensideas.com | No |

The address itself stays in the visitor's own browser storage, one slot per chain, so a return visit remembers it. Clearing a card forgets it.

You can also skip connect entirely. Paste any address and press Look. The result is the same, because the house never needed anything more than a public address.

![The three chain cards with the read-only line above them.](visuals/02-three-chain-cards-read-only.png)

## How does the page know which collector you are?

The Circle of Collectors already keeps each collector's wallets. When an address arrives, the page builds three lookups from that list and matches against them:

- **Ethereum and Base addresses** are matched in lowercase, so a checksummed address and a lowercase one land on the same collector.
- **Tezos and Solana addresses** are matched case exact, because those formats are case sensitive.
- **An .eth name** is matched to the collector who goes by that name.
- **The artist's own wallets** never open a panel. Slowfreeze is not ranked in his own circle.

If a collector connects on two chains, they still get one panel, not two. The lookup removes repeats by collector.

The ranking under the panel is the live one. The Circle of Collectors adds new Ethereum, Base and Tezos sales as they land, through a live route cached for 10 minutes, so a new collector can find their place without anyone editing the page by hand.

## Does the tie-in reach other pages?

Yes, in two quiet places.

**On a piece page,** a visitor whose saved address holds that piece sees a small pill: "Collected by you." It links back to You hold. It does not open a wallet window. For that owner, the ordinary "Collected by [buyer]" line is hidden so the page does not say the same thing twice. Everyone else still sees the buyer line.

**On the collectors page,** the search box reads "Find a collector by name or wallet," so anyone can find a collector by a piece of their address, without connecting anything.

![A piece page with the Collected by you pill. Address and buyer line cropped.](visuals/03-collected-by-you-pill.png)

## How fast is it, and what keeps it from hammering the chains?

The holdings route keeps each answer for 30 seconds and shares one request when the same address is asked for twice at once. Piece pages use the same 30 second rule in the browser, so moving from piece to piece does not ask the chains again each time.

A live check on 17 December 2026 with a dead Ethereum address came back with HTTP 200 and an empty wall in about 6.6 seconds on that call. Empty is the correct answer: a wallet that holds nothing from this museum should show nothing, not an error.

## What can you take from this?

1. A connect button is more useful when it answers a collector's real question: "where do I stand with this artist?"
2. Ask the wallet for the account and nothing else. Everything after that can be public reads.
3. Match addresses the way each chain writes them: lowercase for Ethereum and Base, exact for Tezos and Solana.
4. Keep the artist out of their own ranking.
5. Always offer paste. A collector should never need to connect just to look.

## What comes next?

The connect button itself has its own article: [How to add a Connect Wallet button to your website](https://guide.circularsurrealism.com/add-connect-wallet-button-to-website/). The live collectors room is in [The Circle of Collectors](https://guide.circularsurrealism.com/circle-of-collectors/), and the Solana side is in [Reading Solana holdings for free](https://guide.circularsurrealism.com/solana-holdings-for-free/).

If you hold a piece of Slowfreeze's AI Art, open [You hold](https://circularsurrealism.com/hold), connect or paste, and see your place.

If you want the whole build of the site, including the You hold room, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf): the foundations, performance and publishing
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build
- [You Hold, $39](https://slowfreezebuilds.gumroad.com/l/menlpe): the add-on pack for the You hold room, where a pasted address or a connected wallet sees which of your pieces it holds

*Built with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
