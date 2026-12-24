---
description: "Compare fees, queues, reservations, quotas and extra capacity when more people want to use the network than it can serve."
---

# Capacity constraints and priority rules

A merchant has already paid the annual subscription. Can the operator still make the merchant wait? Yes, if several customers need the same scarce capacity at once. A service can be fully funded and still turn people away at the worst time.

Some tasks use more storage, checking or communication than others. Compare requests that consume the same amount of scarce capacity. Count a large request as several places if that is what it displaces.

## Who values the last place most?

Consider a hypothetical minute with 100 places and 130 requests. A wholesaler has 80 invoices to post. A delay costs it 10p per invoice. Fifty independent shops each have one delivery waiting for confirmation. A delay costs each shop £3. The network cannot tell which statements about urgency are true.

| How the network allocates places | What waits this minute? | Loss from waiting |
| --- | --- | ---: |
| The wholesaler arrives first and gets all 80 | 30 shops | 30 × £3 = £90 |
| Shops take 50 reserved places and the wholesaler takes the rest | 30 invoices | 30 × 10p = £3 |
| A fair draw gives every request the same chance | On average 30 out of 130 of each kind | 30 ÷ 130 × (£8 + £150) = £36.46 on average |
| Everyone bids up to the loss they avoid and can afford to pay | 30 invoices | £3 |

How the auction sets the price matters. Under a **pay-as-bid** rule, each winner pays its own offer, so shops try to guess the lowest winning bid and may shade too far. Under a **uniform clearing price** (or posted dynamic base fee), every winning order pays the same market-clearing price set by the first rejected bid—here **10p**, not £3—so shops have no reason to shade bids and pay just 10p each. Even a uniform auction breaks down in two opposite cases. First, if cash-constrained shops can pay at most 5p before delivery arrives, the wholesaler outbids them at 10p and 30 shops wait despite losing £3 each—unless credit or fee deduction from the delivery payment bridges the gap. Second, if **more than 100** high-value or speculative requests arrive at once (for instance, 110 urgent orders or arbitrage trades seeking to be **first in sequence** ahead of others), the uniform clearing price jumps from 10p to £3 or more, pricing out ordinary shops even if they have cash to spare.

The fee a shop actually pays is a cost to that shop. The table measures lost work and missed opportunities. For the shop's choice, add what it pays. For the network's funding, include only what actually reaches its budget. In the [Ethereum fee design](https://eips.ethereum.org/EIPS/eip-1559) the base fee is destroyed rather than paid to the block producer: if an operator pockets congestion charges, it profits from scarcity and gains a perverse incentive to under-invest in capacity or manufacture queues. Routing peak surcharges to fee burning or a ring-fenced capacity-expansion fund removes that incentive. The two calculations—what users pay and what operators keep—can differ substantially.

## What does a protected allowance cost?

Reserve one place per eligible shop until ten seconds before the end of the minute. Release any unused places to the queue. With only 20 shops requesting service, 80 places can go to the wholesaler. If the wholesaler needs 20 seconds to complete an instruction, releasing spare capacity ten seconds before the end may still waste it.

Give each account a free place instead and the wholesaler can open many accounts. A rule per person or business requires some means of establishing eligibility. A federation of shop associations could distribute allowances, provided each accepts equivalent shops from the others. Check the cost of membership, the treatment of new or unregistered sellers and whether the association can exclude its rivals. A non-transferable allowance can still be rented indirectly if a recipient sends instructions for someone else.

First come, first served is attractive where urgency is similar and access to the queue is broadly equal. It can pay participants to spend money on faster access, repeated submissions or reserved connections. A draw can avoid that race when repeated entries are limited. A predictable advance booking is often worth more than either outcome to a firm that must arrange a driver.

## When should the network expand?

Suppose the same peak occurs 200 times a year. Adding 30 places costs £1,200 a year, including the extra work needed to check the record. With the wholesaler always first, the change prevents £18,000 of delay. If a workable reservation already reduces delay to £3 per peak, expansion now saves £600. Calculate both choices from the same starting point.

A reservation system costing £400 a year plus £600 of residual delay costs £1,000. Expansion costs £1,200 and eliminates this delay. An extra £200 of verification or appeal costs erases the reservation's advantage. Where membership checks intrude on privacy or inevitably exclude some shops, expansion may be preferable even at a higher price.

Keep £400 of fixed annual reservation costs and £3 of waiting at each peak. At 266 peaks the total is £1,198. At 267 it is £1,201. Beyond that point permanent expansion is cheaper if the extra places still meet demand, leave no waiting and cost the same £1,200. Also test **elastic burst capacity**: when peaks occur for only 200 minutes a year (under 0.04% of the year), hiring short-term surge capacity—or allowing temporary block-size expansion for brief bursts as in Ethereum's EIP-1559—can clear short spikes without paying for permanent idle equipment year-round. If more capacity attracts new requests, run the queue again before relying on that result.

A different answer is to change what the network records. If 80 invoices need only one net settlement, both groups fit comfortably. Keep itemised evidence with the firms. Determine whether the mill can dispute individual deliveries and [who carries the unpaid balance](can-separate-providers-work-together.md) before treating this as an equivalent service.

## Is every scarce place alike?

The payment example assumes a request uses one place and the cost of delay is known to the person making it. Changing either assumption changes the choice.

**A job with a deadline.** A bakery needs [a forecast](../distributed-computing/can-a-different-provider-finish-the-job.md) by 5 am. It takes three uninterrupted hours on a particular machine and ten minutes to check the result. At midnight the supplier has five hours free before the deadline. A queue could give the first two hours to customers running short jobs that could have waited until morning. Three hours remain. Even if the bakery pays for those three, the checked forecast arrives ten minutes late.

If the short jobs can move, let them run until 1.50 am and reserve the next three hours for the bakery. A second machine could be useful if the bakery can split the work or the shorter jobs can run there instead. Include the time to transfer inputs and combine the results. Compare the price of an advance reservation with the cost of losing occasional forecasts. A blanket priority for bakeries could displace a job with a greater cost of delay.

**A place in a feed.** A relay may have enough capacity to deliver every public post. A reader may have time for only ten. Extra machines can relieve the first constraint while doing little about the second. An auction for the ten places would favour those able to pay for attention. A guaranteed place for every author could crowd out the very people the reader came to hear.

Give the reader a choice of [how to select posts](../social-media-networks/who-decides-what-people-see.md), including how much space to give to paid recommendations. Test whether competing services can deliver posts that a reader has requested. A fair chance to reach willing readers can coexist with each reader ignoring almost every post.

For the transfer, protect timely use where a missed delivery would cause serious harm. For the forecast, sell a reservation that can complete the job. For the feed, ask whose judgement the ranking should serve. Counting places alone hides all three differences.

## What if software places the orders?

An automated buyer may reserve every cheap slot, abandon most of them and still save its owner money. A booking deposit refundable on use can make abandonment costly. It can also shut out a shop with a tight cash balance. Compare short reservations, cancellation deadlines and a small guaranteed allocation before requiring every customer to tie up funds.

If the same supplier schedules thousands of otherwise independent agents, their errors can arrive together. [Repeat the contest for 100 places](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md#what-if-every-agent-chooses-the-same-minute) with late cancellations and a manual order.

If [more capable systems](what-could-superintelligence-change.md#can-the-network-handle-the-questions-as-well-as-the-orders) make scheduling cheaper, test whether they actually reduce waiting or help the best-equipped buyers move ahead. Let customers set spending and delay limits, withdraw the instruction and obtain the reason for a refusal. Keep a route for people unable to run an automated bidder. [Who can change these rules](../governance-and-exit/who-can-change-the-rules.md) matters as much as who operates the queue.
