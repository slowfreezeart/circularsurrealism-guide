---
title: "My Site Said $145. The Collector Had Paid 0.07 ETH."
h1: "My Site Said $145. The Collector Had Paid 0.07 ETH."
slug: site-said-145-collector-paid-eth
description: "Olimpo showed $145, but the collector had paid 0.07 ETH. Six settled auction sales stored as dollars left 0.169392 ETH out of The Circle of Collectors."
canonical: "https://guide.circularsurrealism.com/site-said-145-collector-paid-eth/"
og_image: "visuals/cover-site-said-145-collector-paid-eth-1600x900.jpg"
status: published
suggested_publish: "2026-12-19"
sources_checked: "2026-11-25"
sources:
  - "/workspace/site-audit/usd-eth/ranking-impact.md (6 auction sales; 0.169392 ETH missing from the ranking; Olimpo stored as $145, paid 0.07 ETH)"
  - "Live Mystic Orb #55 on 25 November 2026, Central Time (America/Chicago): 0.004092 ETH and $10 at sale"
  - "Live Circle of Collectors on 25 November 2026: GuitarFsh7 0.1487 Ξ given to the pieces"
published: "2026-12-19T13:16:38-06:00"
updated: "2026-12-19T13:16:38-06:00"
---

A sale on my AI Art site can look finished in dollars and still be wrong in ETH.

On 24 November 2026 I found that [Olimpo](https://circularsurrealism.com/works/olimpo) was showing **$145** as the record of the sale. The collector had paid **0.07 ETH**. The dollar figure was not invented, but it was the wrong number to lead with, and it was the wrong number to feed into The Circle of Collectors.

The ranking on [The Circle of Collectors](https://circularsurrealism.com/collectors) counts ETH given to the pieces, primary and secondary. It does not invent an ETH amount. Six settled auction sales had been stored as dollars, because the last settlement step on the chain carries 0 ETH. The buyer's ETH had moved earlier, at the bid. From the ranking's point of view, those sales looked like they had given nothing to the pieces.

![Cover: My Site Said $145. The Collector Had Paid 0.07 ETH. Six settled auction sales stored as dollars.](visuals/cover-site-said-145-collector-paid-eth-1600x900.jpg)

Those six sales were five Foundation reserve auctions (Olimpo, Kether, Misterio I, Misterio IV, and Misterio V) and one networked.art auction, Mystic Orb #55. Together they added up to **0.169392 ETH** that the ranking was not counting. Collectors who had paid real ETH were sitting too low.

![Six settled auction sales stored as dollars: Olimpo showed $145, found 24 November 2026, and the collector had paid 0.07 ETH. Five Foundation reserve auctions and one networked.art auction: Olimpo, Kether, Misterio I, Misterio IV, Misterio V and Mystic Orb #55, adding up to 0.169392 ETH the ranking was not counting.](visuals/inline-01-six-auction-sales.jpg)

That is the opposite of a bug that flatters me. This one shortchanged the people who collected the work.

The fix went live on 24 November 2026. The pages now show the ETH that was paid, with the USD at sale beside it. Rechecked on 25 November 2026, [Mystic Orb #55](https://circularsurrealism.com/works/mystic-orb-55) shows **0.004092 ETH** and **$10 at sale**. The large price on that page rounds the ETH to **0.0041 Ξ**. On The Circle, GuitarFsh7 still led Top Collectors that day, now with **0.1487 Ξ** given to the pieces, because the ETH from those auctions finally counted.

The honesty rule did not change. If the record has no ETH amount, the site should not invent one. If the ETH that was paid is known, the site should show it.

If you want the whole build of the site rather than this story, the guides are on Gumroad. No coding experience necessary.

- [Free Performance Checklist](https://slowfreezebuilds.gumroad.com/l/svpmd)
- [Quick Start, $19](https://slowfreezebuilds.gumroad.com/l/kslwf)
- [The House Guide, $39](https://slowfreezebuilds.gumroad.com/l/sjvavd): the whole build, 21 modules, 115 lessons, a 152-page PDF ($29 founding price with code FOUNDING50 for the first 50 buyers)

*Built with Grok. The case-study site was built with Grok Build by SpaceXSI. This article and the guides are independent and are not made, endorsed or sponsored by SpaceXSI.*
