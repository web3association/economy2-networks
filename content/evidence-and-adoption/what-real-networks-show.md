---
description: "Trace a payment delay, a network restart, an order to exclude some banks, a loss of confidence in a token and a costly replacement to the decisions each can inform."
---

# What happens when a network fails?

A payment can fail because nobody processed it, the operator was told to refuse it or nobody would redeem what arrived. A replacement meant to prevent such failures can also cost years of work before it carries a single payment. Adding another operator can help with the first failure if the additional operator can continue independently. The others call for different evidence.

## Can a working day end successfully after an outage?

On 31 July 2024 settlement through CHAPS, the UK's high-value payment system, was interrupted for 91 minutes. The [Bank of England's 2024/25 report](https://www.bankofengland.co.uk/report/2025/rtgs-and-chaps-annual-report-2024-25) attributes the disruption to an expired certificate within the Bank's infrastructure. It extended settlement by about an hour. The Bank reports that across the incidents listed, it settled every instruction submitted to it by the end of the day.

Extending the day protected the payments. It tells us less about the people waiting for them. In [an earlier outage](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#what-can-we-learn-from-real-systems) every submitted payment also settled the same day, yet some house purchases were delayed. A buyer would want another measure. How long did it take to obtain the keys, and what did the delay cost?

The distinction matters for the alternatives. Extending hours may resolve the backlog at less cost than operating a second service year-round. An advance against a confirmed instruction might protect buyers who need to move before the backlog clears. Neither helps someone whose request never reached the system unless a provider takes responsibility earlier. Compare the [orders completed in time](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md), including refused and abandoned attempts.

## Can the record move while customers lose access?

In April 2018 TSB moved its customer and corporate data successfully to a new platform. According to the [Financial Conduct Authority](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings), failures immediately disrupted branch, telephone, internet and mobile banking. The records arrived and customers still could not use them. A [customer changing banks](../governance-and-exit/can-users-really-switch-providers.md#can-a-service-move-the-payments-for-bob) through the UK switching service faces a smaller, planned move that both banks have agreed to support.

Neither case measures the ability to leave a failed provider en masse. Before relying on an exit, [withdraw the largest supplier's support](../governance-and-exit/what-if-the-largest-operator-leaves.md) in a rehearsal. Pay a new customer, refund a former one, answer the telephone and settle a disputed fee while other businesses are still moving.

## Can many operators stop together?

On 6 February 2024 the Solana network stopped finalising blocks at 09.53 UTC. According to [Anza's incident report](https://solana.com/news/02-06-24-solana-mainnet-beta-outage-report), operators coordinated a restart from an agreed point with an updated software release. Progress resumed at 14.55 UTC. Separate operators could cooperate on recovery. A software fault could still prevent them from completing transfers for roughly five hours.

Solana's [performance report](https://solana.com/news/network-performance-report-march-2024) gives 99.94% availability from 1 March 2023 to 29 February 2024. For scale, 366 × 24 hours × 0.0006 is about 5.27 hours. A rounded annual percentage can be consistent with hours of continuous disruption. Both accounts include the February incident. Counting them as independent observations would count the same interruption twice.

It would be misleading to compare those five hours directly with 91 minutes and infer a ranking. The systems offer different services, operate on different schedules and describe recovery differently. Neither report estimates the losses the same customers would have suffered on the other system. A useful comparison needs a common workload, time at risk, the proportion of orders affected and the cost of recovery.

For each candidate, rehearse the loss of its largest operator, the loss of a supplier shared by several apparently independent operators and a disagreement about which transactions were accepted. Record who can restart the service, how others can check the chosen point and what happens to instructions accepted on only one side of the interruption.

## What happens when a shared service is told to exclude a country's banks?

SWIFT carries payment instructions between banks around the world. Its member banks own it as a cooperative under Belgian law, so it must comply with decisions of the European Union. According to the [Banque de France](https://www.banque-france.fr/en/publications-and-statistics/publications/sanctions-against-russia-role-swift), it excluded Iranian banks in 2012 on that basis. After Russia invaded Ukraine it excluded seven Russian banks on 12 March 2022 and three Belarusian banks on 20 March.

The service itself kept working. What changed was who could use it. Belonging to a cooperative gave the excluded banks no protection from a government with authority over the operator. Their customers lost the same route whether or not they had anything to do with the war. The Banque de France describes the manual alternatives as slower and less efficient, and notes that a partner bank helping to get round the exclusion could itself breach the sanctions.

Supporters see the reach of a shared service as its strength. One decision can put pressure on a government without the use of force. Critics see a dependency. Countries that had no say in the decision can be cut off by it, and others may expect the same treatment one day. Both views describe the same concentration of control.

For a new network, list the governments able to instruct each operator, issuer and gateway. Then ask whether its users include people one of those governments may want to exclude. Connecting several services under different laws means no single government can close every route. It still gives each a veto over its own. An open network can keep recording transfers after one operator is told to stop, while an issuer or an exchange under orders can still refuse to pay out. [Whether a refusal is legitimate](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#when-is-a-refusal-legitimate) is a separate question from whether the network could resist it.

## Can the record work while the payment asset fails?

In March 2023 Circle reported that it could not withdraw 3.3 billion US dollars of reserves backing USDC from Silicon Valley Bank, about 8% of the reserves at the time. USDC traded below a dollar. The networks carrying the token went on recording transfers. The trouble also reached Dai, a second token, because a [facility exchanged the two at a fixed rate](../web3-networks/division-of-responsibilities.md). Counting two tokens as two independent ways to pay would have missed that link.

Ask the mill which asset it can turn into wages today. Follow its answer through the issuer, the markets in which the asset can be sold and the institutions holding the backing. A second network carrying a claim on the same reserves may widen access to buyers. It cannot restore missing reserves by recording the transfer twice.

## How much of the replacement has actually been proved?

In November 2022 the Australian Securities Exchange [paused work and reassessed its proposed replacement for CHESS](https://announcements.asx.com.au/asxpdf/20221117/pdf/45hpl05h1dvvjn.pdf), its clearing and settlement system. Its account of an independent review describes the interaction between the application and the underlying ledger, performance requirements and problems coordinating delivery. ASX expected a non-cash pre-tax accounting charge of 245 million to 255 million Australian dollars for software developed on the project.

That figure describes an accounting decision. It cannot be used as the total cost of migration or the price of distributed ledgers generally. The important distinction is between completing parts of a system and demonstrating that the assembled service works for all the participants who have to change together.

ASX then [bought an existing supplier's product and split the change in two](https://www.asx.com.au/content/dam/asx/markets/clearing-and-settlement-services/chess-public-roadmap-update-report.pdf). The [clearing service went live on 20 April 2026](https://www.asx.com.au/markets/clearing-and-settlement-services/chess-project/release-1-clearing). Settlement and the register of holdings are planned to follow in 2029. Moving one service at a time lets customers rely on a proven part before the next begins. It also means running old and new systems side by side for about three years and paying for the connection between them. The later progress cannot tell us whether the first design would have worked with more time.

The [Project Hamilton prototypes](../choosing-a-network/who-should-keep-the-record.md#what-do-existing-systems-demonstrate) illustrate what to ask before accepting a speed comparison. A design that dispenses with a single ordered history of all payments may serve a shop that only needs confirmation of its own sales. In an auction for the last item, the order can be the very service being purchased. Test that requirement before relying on a faster prototype.

## What evidence would change the recommendation?

| Claim to test | Comparison that would be informative | Reason to reconsider |
| --- | --- | --- |
| Open participation protects excluded users | The same eligible traders attempt the same purchase through an open network and a provider with a funded independent appeal | Both routes depend on one gateway or the appeal completes more purchases at lower cost |
| Extra operators improve resilience | Remove a common dependency while processing a realistic mix of pending and new orders | Every operator waits for the same recovery decision |
| Charging holders keeps small payments affordable | Compare total user costs, entry and timely completion with subscriptions plus low fees, including people who leave | Recurring costs reappear in conversion terms or small traders lose their provider |
| Treasury spending disperses control | Trace recipients, subsequent sales, delegation and the minimum coalition able to block entry before and after spending | The largest group receives more than it pays and becomes harder to replace |

[Adoption figures and working services](what-working-networks-deliver.md) show what users can gain. These incidents identify failure mechanisms. They leave the relative frequency and the response to a new funding rule open. A service considering a change can start by [measuring its present performance and testing one proposed improvement](which-network-should-we-choose.md).
