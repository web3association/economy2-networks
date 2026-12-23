---
description: "Trace a payment delay, a network restart, a loss of confidence in a token and a costly replacement project to the decisions each can inform."
---

# What happens when a network fails?

A payment can fail because nobody processed it, nobody would redeem what arrived or a new system never entered service. Adding another operator can help with the first failure if the additional operator can continue independently. The other two call for different evidence.

## Can a working day end successfully after an outage?

On 31 July 2024 settlement through CHAPS, the UK's high-value payment system, was interrupted for 91 minutes. The [Bank of England's 2024/25 report](https://www.bankofengland.co.uk/report/2025/rtgs-and-chaps-annual-report-2024-25) attributes the disruption to an expired certificate within the Bank's infrastructure. It extended settlement by about an hour. The Bank reports that across the incidents listed, it settled every instruction submitted to it by the end of the day.

An earlier [review of the October 2014 outage](https://www.bankofengland.co.uk/news/2015/march/boe-publishes-independent-review-of-rtgs-outage) described delays to house purchases even though the extended day allowed the submitted payments to settle. The two episodes show the value of being able to extend operations. They also show why a buyer would want another measure. How long did it take to obtain the keys, and what did the delay cost?

The distinction matters for the alternatives. Extending hours may resolve the backlog at less cost than operating a second service year-round. An advance against a confirmed instruction might protect buyers who need to move before the backlog clears. Neither helps someone whose request never reached the system unless a provider takes responsibility earlier. Compare the [orders completed in time](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md), including refused and abandoned attempts.

## Can the record move while customers lose access?

The [UK switching service](https://www.currentaccountswitch.co.uk/media/verb2etj/cass-dashboard-q3-2026.pdf) reports that 99% of switches in the third quarter of 2026 finished within seven working days. It coordinates a planned change between participating providers. Check separately who could open a replacement account and [which claims survived](../governance-and-exit/can-users-really-switch-providers.md#which-claims-survive-the-move).

In April 2018 TSB moved its customer and corporate data successfully to a new platform. According to the [Financial Conduct Authority](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings), failures immediately disrupted branch, telephone, internet and mobile banking. A bank replacing its own systems faces a different task from a customer changing banks. Both illustrate the importance of checking what customers can actually do once the records have moved.

Neither case measures the ability to leave a failed provider en masse. Before relying on an exit, [withdraw the largest supplier's support](../governance-and-exit/what-if-the-largest-operator-leaves.md) in a rehearsal. Pay a new customer, refund a former one, answer the telephone and settle a disputed fee while other businesses are still moving.

## Can many operators stop together?

On 6 February 2024 the Solana network stopped finalising blocks at 09.53 UTC. According to [Anza's incident report](https://solana.com/news/02-06-24-solana-mainnet-beta-outage-report), operators coordinated a restart from an agreed point with an updated software release. Progress resumed at 14.55 UTC. Separate operators could cooperate on recovery. A software fault could still prevent them from completing transfers for roughly five hours.

Solana's [performance report](https://solana.com/news/network-performance-report-march-2024) gives 99.94% availability from 1 March 2023 to 29 February 2024. For scale, 366 × 24 hours × 0.0006 is about 5.27 hours. A rounded annual percentage can be consistent with hours of continuous disruption. Both accounts include the February incident. Counting them as independent observations would count the same interruption twice.

It would be misleading to compare those five hours directly with 91 minutes and infer a ranking. The systems offer different services, operate on different schedules and describe recovery differently. Neither report estimates the losses the same customers would have suffered on the other system. A useful comparison needs a common workload, time at risk, the proportion of orders affected and the cost of recovery.

For each candidate, rehearse the loss of its largest operator, the loss of a supplier shared by several apparently independent operators and a disagreement about which transactions were accepted. Record who can restart the service, how others can check the chosen point and what happens to instructions accepted on only one side of the interruption.

## Can the record work while the payment asset fails?

In March 2023 Circle reported that it could not withdraw 3.3 billion US dollars of reserves backing USDC from Silicon Valley Bank, about 8% of the reserves at the time. USDC traded below a dollar. [Federal Reserve researchers](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) reconstructed requests to issue and redeem USDC, trading in secondary markets and movements through a facility that exchanged USDC and Dai at a fixed rate.

That facility had helped people exchange two assets near their intended dollar value. When one came under pressure, it also offered a route out of that asset into the other. Counting two tokens as two independent ways to pay would have missed a link. The events occurred during a bank failure and a disruption to redemption. They do not isolate how much a particular design would lose during the next disruption.

Ask the mill which asset it can turn into wages today. Follow its answer through the issuer, the markets in which the asset can be sold and the institutions holding the backing. A second network carrying a claim on the same reserves may widen access to buyers. It cannot restore missing reserves by recording the transfer twice.

## How much of the replacement has actually been proved?

In November 2022 the Australian Securities Exchange [paused work and reassessed its proposed replacement for CHESS](https://announcements.asx.com.au/asxpdf/20221117/pdf/45hpl05h1dvvjn.pdf), its clearing and settlement system. Its account of an independent review describes the interaction between the application and the underlying ledger, performance requirements and problems coordinating delivery. ASX expected a non-cash pre-tax accounting charge of 245 million to 255 million Australian dollars for software developed on the project.

That figure describes an accounting decision. It cannot be used as the total cost of migration or the price of distributed ledgers generally. The important distinction is between completing parts of a system and demonstrating that the assembled service works for all the participants who have to change together.

The [Project Hamilton prototypes](../choosing-a-network/who-should-keep-the-record.md#what-do-existing-systems-demonstrate) illustrate what to ask before accepting a speed comparison. A design that dispenses with a single ordered history of all payments may serve a shop that only needs confirmation of its own sales. In an auction for the last item, the order can be the very service being purchased. Test that requirement before relying on a faster prototype.

## What evidence would change the recommendation?

| Claim to test | Comparison that would be informative | Reason to reconsider |
| --- | --- | --- |
| Open participation protects excluded users | The same eligible traders attempt the same purchase through an open network and a provider with a funded independent appeal | Both routes depend on one gateway or the appeal completes more purchases at lower cost |
| Extra operators improve resilience | Remove a common dependency while processing a realistic mix of pending and new orders | Every operator waits for the same recovery decision |
| Charging holders keeps small payments affordable | Compare total user costs, entry and timely completion with subscriptions plus low fees, including people who leave | Recurring costs reappear in conversion terms or small traders lose their provider |
| Treasury spending disperses control | Trace recipients, subsequent sales, delegation and the minimum coalition able to block entry before and after spending | The largest group receives more than it pays and becomes harder to replace |

[Adoption figures and working services](what-working-networks-deliver.md) show what users can gain. These incidents identify failure mechanisms. They leave the relative frequency and the response to a new funding rule open. A service considering a change can start by [measuring its present performance and testing one proposed improvement](which-network-should-we-choose.md).
