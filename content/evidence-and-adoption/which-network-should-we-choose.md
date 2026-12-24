---
description: "Choose how to reach people, trade, pay, hire computers and keep records, including when to keep the present provider."
---

# Which network should we choose?

Keep a service that people can use on fair terms and replace when it fails. When one firm controls access to a whole market, first give customers and rivals a way to reach one another without asking that firm's permission every time. Enforce common terms where that is credible. If enforcement fails, [change who controls the indispensable part](../choosing-a-network/who-should-own-the-network.md) or enable independent operators to act without it. Pay for that change only if it solves the problem for the people affected.

## What must people be able to count on?

A network can perform well on average and still fail the person who needs it most. Before choosing an architecture, publish [open-source reference software and patent-free protocol rules](../understanding-networks/what-should-a-public-protocol-guarantee.md) so independent teams can build compatible services. Take five promises in the payment and ordering service as a starting point.

| Promise | Why a weaker promise falls short |
| --- | --- |
| An eligible shop can confirm a delivery before eight even if its usual provider refuses | A reversal at midday cannot save the morning's baking |
| A customer who leaves can still collect a refund | The old provider could hold the money to discourage others from leaving |
| A supplier knows when an accepted payment can fund the next delivery | A record marked paid may be a claim nobody will honour in time |
| A reviewer can [correct a mistake privately](../how-transfers-work/who-needs-to-see-a-payment.md) | People may accept an error to avoid exposing unrelated purchases |
| Someone who stops an agent knows what they can [safely spend](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md) | Another provider that cannot reply may still commit the rest |

For any new payment balance redeemable on demand at face value, keep an [equal amount of accessible settlement backing](../how-transfers-work/when-can-the-baker-spend-the-money.md#what-backs-a-payment-balance) separate from loans and the provider's own assets, while avoiding duplicating cover for an existing bank deposit when a wallet merely forwards payment instructions.

Across all five network uses covered here, the right starting point depends on what participants must share and where bottlenecks re-emerge:

| Network use | What must be shared | Default starting point | When an open ledger or coin earns its cost | Next bottleneck to watch |
| --- | --- | --- | --- | --- |
| [Social media](../social-media-networks/can-i-change-apps-and-keep-my-audience.md) | Account identity, post delivery and follow/block consent | Public protocol, portable identity, competing apps and ordinary subscriptions or grants | Rarely needs a coin; open protocols suffice without adding a fee to speak | Default relays, search indexes and moderation/legal compliance |
| [Commerce](../commerce-networks/can-one-listing-reach-many-shopfronts.md) | Product offers, stock reservations, fulfilment evidence and one refund route | Open listings and order confirmation alongside integrated shops where consolidated fulfilment wins | Only if incumbents block independent shopfronts or shared guarantees | Search ranking, buyer-app acquisition costs and multi-seller logistics |
| [Payments and rights](../how-transfers-work/when-can-the-baker-spend-the-money.md) | Valid instructions, consistent ordering of conflicting claims and settlement rules | Connected providers, enforceable credit or shared register | When incumbents or issuers can exclude eligible traders or block composable exchanges | Issuers, fiat on/off-ramps, directories and commercial de-risking |
| [Computing](../distributed-computing/can-a-different-provider-finish-the-job.md) | Job specs, deadlines, acceptance tests and checkpointed state | Managed service for stateful/private/tight-deadline work; competing pools or markets for portable batch jobs | Where verifiable work and open supplier deposits widen access beyond one broker | Scarce specialist chips, data gravity and non-deterministic verification |
| [Storage](../distributed-storage/will-the-archive-be-there-when-i-need-it.md) | Version manifests, independent copies and timed restore procedures | Managed backup with tested export where legal erasure dominates; independent copies or erasure coding for resilience | Where open storage rewards and pledges sustain long-term independent copies | Gateways, egress fees, retrieval speed and key/deletion governance |

Communities can reasonably differ on how firmly each must hold. One may insist on a working route for every eligible member because losing access can cost a livelihood. Another may accept occasional delays to keep costs low and pay for a dependable alternative in urgent cases. That second choice still needs an answer for someone who cannot afford to wait. An arrangement that misses the agreed minimum drops out however cheap it is. If every arrangement misses it, a change to the service or a paid fallback has to come first.

The quickest test of fair access is the owner's own price. If an independent firm could not make a living on the [terms offered to newcomers](../choosing-a-network/who-should-own-the-network.md#could-the-owner-afford-its-own-access-price), an open invitation to rivals means little. If the owner can also ignore a binding decision, better terms will not help. Control over admissions or the shared facility has to move.

## Which arrangement fits?

| Situation | Where to start | What would justify a change? |
| --- | --- | --- |
| Two parties need evidence of a delivery | Keep signed receipts and agree who decides a dispute | Several people need to know whether the same right has already been exercised |
| One provider can deliver and be held to account | Buy the service with independent review and a tested replacement | Its control over entry, cost or data persists when it breaches its duties |
| A new service must combine several rights in one exchange | Compare escrow and open interfaces with a [programmable shared register](../web3-networks/introduction-to-web3.md#can-a-new-service-combine-existing-rights) | Each incumbent can bar new applications or one party must pay before the others are committed |
| Separate groups value different terms but need to trade | Connect them under common rules for routing, settlement and liability | The common intermediary can obstruct a participant or the guarantees cost more than a joint register |
| Known operators need one dependable record | Share operation under enforceable membership and replacement rules | The members can jointly exclude eligible rivals or cannot agree on a credible adjudicator |
| New operators must be able to enter without incumbent approval | Test open participation with independent routes to submit, process and settle | A shared issuer, gateway or concentrated group still blocks the outcome, or the extra cost and exposure outweigh the protection |

These are alternative starting points. A single provider can run a confidential customer service while several institutions settle balances together. An open network can carry a claim issued by one cooperative. [Test the combination](../web3-networks/division-of-responsibilities.md) by removing each component in turn. If conventional interconnection keeps the benefit at lower cost, retain it.

## Which budget would survive?

Recurring work needs income that lasts as long as the work does. The best source depends on who benefits, whether they can be identified and what would make them stop paying.

| Source | Where it is strongest | What could end it |
| --- | --- | --- |
| Subscriptions and reserved capacity | Known businesses that value a dependable service | Small members decline or a few large ones leave |
| Fees for each order, transfer or job | Steady demand where use reflects cost | Customers combine orders or activity falls |
| Independent sponsors | Early years and assisted access | The sponsor leaves or asks for a veto |
| New coins paid to operators | Common rules for paying operators, with contracts able to adjust to a larger supply | Buyers no longer pay enough for the coins |
| A charge on coins held | Holders who depend on a standby service they do not otherwise pay for | Balances move elsewhere or intermediaries pass on the cost |

Among known members, subscriptions with an affordable usage price for occasional customers are usually the simplest choice. They cover standing costs and need no coin. Where there is no membership list to bill, begin with fees for work and independent sponsors. Compare [how much of a reward operators can spend](../web3-network-coins/can-a-coin-keep-the-service-running.md) with the bills they must meet. What pays the annual bill can still differ from [what allocates a place when the network is busy](../choosing-a-network/who-gets-the-next-place.md).

A [native coin](../web3-network-coins/role-and-necessity-of-the-network-coin.md) has a strong case when independent operators need to be paid under common rules and an external payer could otherwise exclude them. The case depends on those operators being able to earn and use the reward through more than one route. Customers should be able to pay without carrying a speculative balance wherever the cost of offering that is justified.

A budget also has to survive people's choices. In the [two-tariff example](../web3-network-coins/can-a-coin-keep-the-service-running.md#what-if-everyone-can-choose-the-cheaper-tariff) either rule alone would cover the £10,000 bill, yet offering both raises only £7,000 because each customer picks the cheaper one. A [service with reserved capacity](../web3-network-coins/the-case-for-demurrage.md#can-a-voluntary-charge-pay-for-itself) could recover the shortfall, but a pair of subscriptions achieves the same result without measuring balances. A cheaper tariff has to bring in new business, lower costs or binding commitments.

An [optional trial](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md) can show how many people would choose a different price. It cannot show whether a common holding charge would serve the network better, because anyone with a large balance can decline to take part.

## Can ownership finance further acquisitions?

Paying the bill leaves a second question. First test [who controls supply, search and admission](../choosing-a-network/can-ownership-pay-for-more-ownership.md). Where the network also has a coin, two more advantages can survive even when every customer pays in pounds. Someone may be able to withhold coins that others cannot do without. Someone may earn [low-risk returns that buy a growing share](../choosing-a-network/can-ownership-pay-for-more-ownership.md) of the coins or the infrastructure. A competitive payment for work, time without access or a real risk of loss is different.

Start by ending automatic bonuses, capturing passive base fees and transaction-ordering rents at the protocol layer (through burning or treasury routing so stakers earn only competitive pay for work and genuine slashing risk), pricing guarantees properly and opening entry. **Where passive holders still earn real-valued fee or ordering rents, demurrage cannot stop new buyers from compounding in equilibrium**—it capitalises into a lower coin price and shrinks staked security instead ([see the capitalisation test](../choosing-a-network/can-ownership-pay-for-more-ownership.md#what-can-a-holding-charge-not-stop)).

If a lasting advantage survives after removing passive cash flows, compare **capped continuous issuance directed to the treasury** against **balance-deducting demurrage**. For a non-money network coin, [capped issuance](../web3-network-coins/the-case-for-demurrage.md#would-issuing-coins-achieve-as-much) achieves the same ownership-share dispersion without breaking smart-contract composability. **Use predictable balance-deducting [demurrage](../web3-network-coins/the-case-for-demurrage.md) chiefly where the coin serves as shared money** (requiring a stable unit of account) or where coin-capped passive advantages persist, set at the [lowest effective rate](../web3-network-coins/recommended-demurrage-implementation.md#set-the-rate-and-the-fees-together), charged once on actual balances and keeping payment and emergency reserves affordable.

Four limits keep any charge in proportion.

* **It cannot neutralise real-valued fee/MEV rents or outside income.** Remove passive fee/MEV cash flows directly; address outside income and takeovers with limits on votes, open entry and [review of acquisitions](../choosing-a-network/who-should-own-the-network.md#how-can-control-of-infrastructure-be-limited).
* **It can erode proof-of-stake security.** Compressing coin holding demand on a self-secured ledger can shrink staked market value below the value of external tokens riding on it ([the security-budget versus velocity trilemma](../web3-network-coins/responsibilities-goals-and-constraints.md#how-much-independence-does-committed-stake-buy)).
* **A discount or staking barrier can undo it.** A [lower rate](../web3-network-coins/recommended-demurrage-implementation.md#base-and-reduced-rates) is justified only if it buys extra service more cheaply than the alternatives and leaves no lasting low-risk gain (separating artificial barriers from genuine leveraged first-loss risk in [borrowing against a stake](../web3-network-coins/recommended-demurrage-implementation.md#can-two-losses-leave-a-gain)).
* **[Zero can be better](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md#should-a-common-charge-end-when-the-service-gets-cheaper).** That holds where another measure has removed the advantage for good or the charge does greater harm, such as driving small traders into centralised "0%-charge" custodians. Cheaper operation settles only the funding question.

## What if the network supplies the money too?

A coin that people use as money raises the stakes, since everyone who trades depends on it. When a low-risk position is as accessible as money and permanent retention confers power, a small net cost after all rewards is justified. The proceeds should pay first for operation, continuity reserves, maintenance and worthwhile improvements to the network and its ecosystem. Wider public goods need a separate mandate that cannot be captured solely by the largest coinholders, because holders accepted the charge to support the network. Fees remain useful where they help allocate capacity.

A new coin can state its terms before issue. An existing one has promises to keep, so a change needs authority, notice and the funds to meet them. Where no arrangement protects practical access, the better choice is to keep the service and settle in another asset. None of this requires a national currency reform. It does depend on which promises the parties can lawfully make and enforce where they operate.

## When is a better design worth adopting?

The bakery comparison reached its answer in three steps. Each step made a less disruptive option look better.

1. **Changing operator.** Start with the [flour orders before the mill offers credit](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md). The £6,000 service loses 300 orders. The £7,000 contract with a fallback and appeals recovers 90. The consortium saves £200 a year over that upgraded contract after allowing for lost production. If switching costs £1,200 and the service runs for four years, the group gives up £400 by moving. At seven years it gains £200 ignoring interest—or requires eight years once discounted at the 5.5% credit rate used elsewhere (where seven years of £200 has a present value of about £1,137). If each refusal costs £70 and both arrangements get faster independent review, the consortium saves £1,200 a year and the move pays for itself in one.
2. **Letting the mill give credit.** If the mill supplies flour while a payment is stuck, much of the value of switching disappears. In the [four-year comparison](a-decision-for-the-bakeries.md) a separate fallback with credit from the mill costs £36,800 (assuming no extra fixed standby fee for correlated issuer outages). The consortium with equivalent cover costs £40,800.
3. **Changing when the bakeries pay.** [Combining orders into invoices](a-decision-for-the-bakeries.md#does-the-mill-need-a-payment-for-every-order) cuts the cost to £34,800. [Paying on different days](when-should-the-bakeries-pay.md#which-schedule-should-they-choose) cuts it further—though the exact winner is highly sensitive to invoice fees, revolving-credit pricing and the bakeries' own working-capital savings.

| What the group can rely on | Best regular offer | Four-year cost |
| --- | --- | ---: |
| Bills paid on time, £10 invoices and a hard £20,000 peak credit line | Stagger bills seven working days apart for each bakery | £31,638, or £35,566.10 if the group replaces the network's lost fees |
| Same terms, but realistic £1 automated bank invoice fees | Stagger bills weekly (one bakery each weekday) | £24,044 |
| Bills five working days late, £38,400 of credit and no lost fees to replace | Stagger bills seven working days apart | £36,038 |
| Bills five working days late, credit fixed at £20,000 or lost fees to replace (without offsetting bakery savings) | Pay for each order, with a separate fallback and credit from the mill | £36,800 |

**Among these offers, changing the timetable can save more than changing the operator.** Check the sensitivities before picking an interval: under realistic daily revolving-credit pricing, staggering mainly solves a hard credit cap rather than saving large interest sums; under £1 automated invoices, simple staggered weekly settlement beats longer cycles; and counting the bakeries' offsetting working-capital savings reduces the true net cost of credit delays. A non-uniform [alternating seven-and-eight-day schedule](when-should-the-bakeries-pay.md#would-a-less-regular-schedule-help) can trim another £304 over four years on £4 million of flour (0.0076%) under £10 invoices and peak-limit pricing, which is rarely worth extra administrative complexity. With £24,000 available and £10 invoices, the ten-day interval is cheaper still. A new bakery with no record of payment can begin per order. Compare an improvement to the terms of trade before paying to replace the whole network.

As [superintelligence lowers the cost of integrating systems and switching providers](../choosing-a-network/what-could-superintelligence-change.md), upfront changeover costs like the £1,200 move fall—making open networks viable sooner, while raising new risks from automated micropayment congestion, synthetic scams on reimbursement funds and agent steering. Check [unified cross-provider spending limits](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md) alongside fees before adopting a service.

That result assumes the mill is free to deal with everyone. If the mill and its providers answer to the same rival, a refusal can still keep a newcomer out. [Independent operators can win](a-decision-for-the-bakeries.md#can-independent-operators-win-the-order) where another warehouse will honour a transferred receipt in time. At 100 rescues the open service costs an extra £1,400 a year against £1,800 for a binding independent agreement. At more than 200 the agreement wins if it can be enforced. If only a hostile mill can release flour, the supply arrangement has to change first.

## Could the service survive without its usual evidence of consent?

A network also has to cope if its [digital signatures stop being reliable](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md). The test is what a second operator can still do without the disputed record. It should be able to honour an outstanding refund, cancel an old instruction and pay for a month of work. If only the refund fails, an independent claims process is enough. If nobody can instruct the treasury, a service funded directly by its members and able to accept outside money is the stronger design. Set the cost of recovering authority against any saving from automated operation.

## How should a change begin?

Find [a group that can gain by moving together](how-can-an-open-network-get-started.md) and agree who pays for continuing service when introductory offers expire.

1. **Record the present service.** Count attempted, refused and abandoned requests alongside completed ones. Include people who could not obtain an account. Ask a sample what happened after an apparent success.
2. **Rehearse before transferring rights.** Run representative instructions through both arrangements. Use consented or artificial data, and budget early for payment-institution licensing, anti-money-laundering onboarding and data-protection rules that often bind small challengers before technical limits do. Designate only one record as authoritative so the mill cannot be paid twice.
3. **Start with a limited group.** Include a small seller, a new entrant, someone using assisted access and a provider outside the founding group. Keep the alternative funded. Assign the cost of errors in advance.
4. **Change one thing at a time.** Test a new operator with the old tariff and the proposed tariff on the existing service where possible. If a combination alone is feasible, compare the complete packages and leave separate effects uncertain.
5. **Attempt to leave.** Move open orders and complaints. Ask a trader to [cancel an agent's permission and order directly](../governance-and-exit/when-a-transfer-goes-wrong.md#can-bob-still-buy-flour-himself) while an earlier order remains unresolved. [Remove a major sponsor and the directory operator together](../governance-and-exit/what-if-the-largest-operator-leaves.md). Rehearse a shared outage, an adverse decision against the largest supplier and a [vote with disputed holdings](../governance-and-exit/who-can-change-the-rules.md). Resolve every unexplained balance before admitting more participants.
6. **Decide in public.** Report costs, outages, unmet needs, changes in control and important differences between groups. Give affected people a way to challenge the result. Continue only where the improvement survives a credible alternative explanation and the service can pay for the next stage.

A useful trial can establish that a process works at limited scale while leaving widespread adoption uncertain. Expand in stages. Pause new commitments if balances cannot be reconciled, a promised remedy fails or reserves no longer cover an orderly exit. Honour established commitments, preserve evidence for disputed instructions and maintain a funded route to a decision. The best result may be to keep the original service and adopt only the improvement that worked.

## Which service should the bakery choose?

The bakery can choose a different arrangement for each job. Start with the one that gives people a usable alternative at the lowest cost, including the cost of enforcing it. The answers below assume a working route to redress. If the person responsible can simply walk away, include the cost of a guarantee or choose another provider.

**Social media.** For public communication, use [a shared protocol and an address the bakery can take elsewhere](../social-media-networks/can-i-change-apps-and-keep-my-audience.md). Allow competing apps, hosts and ways to find posts. Keep the choice to follow or block with readers and give communities [control over what they accept](../social-media-networks/who-decides-what-people-see.md). Pay for hosting and safety directly or [fund shared distribution together](../social-media-networks/who-pays-to-keep-the-social-network-open.md). Requiring a coin to speak would add an obstacle without securing delivery. A confidential group can reasonably choose a closed service if connections to outsiders would defeat its purpose.

**Commerce.** Let the bakery [list once and take orders through several shops](../commerce-networks/can-one-listing-reach-many-shopfronts.md). Reserve stock at one recognised source and keep [evidence of performance](../commerce-networks/can-buyers-trust-a-seller-who-changes-apps.md) with a way to challenge it. Have the buyer's provider arrange a remedy and [settle costs with the other firms](../commerce-networks/who-refunds-the-buyer-when-an-order-fails.md). Keep an integrated shop where its guarantee and delivery save more than rivals can offer. Reopen the choice if it makes access to the customer conditional on using its own delivery service when others can honour the same guarantee.

**Payments and other rights.** For the bakeries that pay on time, [staggering the bills](when-should-the-bakeries-pay.md) beats replacing the network under the assumptions above. Start with connected providers and enforceable credit where that works. Where a rival can block payment, require an independent way to settle. For [claims on flour](../how-transfers-work/who-can-collect-the-flour.md), choose a record the warehouse and lender will both honour. Use open participation in maintaining a common record where it removes an exclusion they cannot otherwise prevent. Check who will actually release the goods.

**Computing.** Put repeatable work with clear acceptance tests out to [competing suppliers](../distributed-computing/can-a-different-provider-finish-the-job.md). Reserve machines where a deadline matters more than average cost. Buy an integrated service when protecting inputs, moving work or checking results would cost more than the saving. A coin can support [open rewards and supplier deposits](../distributed-computing/what-computing-work-should-earn-a-payment.md) where the work can be checked and dependence on one payment intermediary would otherwise bar suitable operators. A dispute about whether a forecast was useful still needs a decision.

**Storage.** Buy [recovery of usable records](../distributed-storage/will-the-archive-be-there-when-i-need-it.md) within a stated time. Use independently controlled copies where loss would be costly, with [a price and procedure for leaving](../distributed-storage/can-i-afford-to-move-or-delete-my-records.md). A managed backup can win on simplicity and enforceable deletion. A market of independent providers can win where it removes a shared point of failure and rewards continuing storage. If providers are paid in coins, fund the replacement of lost capacity even through a fall in the coin's value.

## Where will the next restriction appear?

Suppose every app is now replaceable. A single search service chooses which shops customers see. The cheapest remedy might be to let people select a competing search service. If every search service has to buy access from one directory, ask who can operate an alternative directory. If there can only be one, make its terms open to challenge and give users a way to replace its operator. Apply the same reasoning to computing brokers, storage gateways and issuers of payment claims.

Ask what the new business would have to buy to deny entry to the next one. Review that acquisition while there are still other routes. Compare small and large suppliers' actual ability to connect and the share of savings that reaches customers. A change that simply moves the right to charge for access has left the main problem intact.

## Which questions need a closer look?

| Remaining question | Where to test it |
| --- | --- |
| Can the parties trade with current money and enforceable promises? | [Verify the sale](../how-transfers-work/when-can-the-baker-spend-the-money.md), [fund delays](when-should-the-bakeries-pay.md) and [rehearse the move](../governance-and-exit/can-users-really-switch-providers.md) |
| Does independent entry require a shared record? | [Compare operators](../choosing-a-network/who-should-keep-the-record.md#three-ways-to-admit-a-new-bakery) and [identify what Web3 changes](../web3-networks/introduction-to-web3.md) |
| Does the service require a coin of its own? | [Try paying in existing money](../web3-network-coins/role-and-necessity-of-the-network-coin.md) and [trace who keeps the return](../choosing-a-network/can-ownership-pay-for-more-ownership.md) |
| Would a holding charge work in practice? | [Compare terms](../web3-network-coins/the-case-for-demurrage.md), [check the contracts](../web3-network-coins/recommended-demurrage-implementation.md) and [set the criteria for stopping](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md) |

For each choice, ask what people can still do the day after their usual provider leaves. A bakery that can publish, sell, pay, finish its work and recover its records has a reason to stay with a good provider and a practical way to leave a poor one.
