---
description: "Trace cloud outages, lost access and interrupted payments to the decisions that could have limited the harm."
---

# Network failures and recovery

A network can keep running while someone loses the ability to use it. Trace one missing result back to the first decision or service that prevented it. A second supplier helps only when it can act without the missing part.

## Can a failure spread between independent suppliers?

On 12 June 2025 a change to a quota policy spread to multiple Google Cloud regions. The regional services checking requests began to fail. In its [incident report](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW), Google describes how some customers also lost the monitoring they relied on to tell them what was happening.

Suppose two firms offer the bakery the same forecast. Their machines are in different cities. If both firms need permission from the same failing service to start a new job, switching firms will do little. A reservation on an already running machine might work if its authorisation survives. A second reporting channel outside the affected service can tell Bob when to use that reservation. Paying for two idle machines would be wasteful if bypassing a single broken booking system solves the problem.

That bakery example is hypothetical. The incident shows how a shared rule can interrupt services in different places. It gives no rate for [how often a replacement supplier would meet the bakery's deadline](../distributed-computing/can-a-different-provider-finish-the-job.md).

## Can a nearby copy survive when a distant one fails?

In [a separate incident reported in May 2024](https://cloud.google.com/blog/products/infrastructure/details-of-google-cloud-gcve-incident), a configuration error gave Australian pension fund UniSuper's private cloud an unintended expiry date. Because both of its geographically separated Google Cloud regions sat under the same subscription control plane, the deletion wiped out **both regions** simultaneously. In their joint statement, UniSuper and Google Cloud noted that recovery relied on **independent backups kept with an additional third-party service provider** outside Google Cloud alongside separate Google Cloud Storage backups. Restoring the applications, their access rules and the rest of the service still took work over several days.

Distance matters for a fire or flood. The authority to delete a copy matters for a mistaken instruction. A second copy nearby can survive that instruction if it has separate controls. Copies on other continents may all disappear if a single command can delete them. [Rehearse recovery](../distributed-storage/will-the-archive-be-there-when-i-need-it.md) with both failures separately. Check that protecting a copy from accidental deletion still lets the authorised person [end retention when required](../distributed-storage/can-i-afford-to-move-or-delete-my-records.md).

## What if the old provider disappears before the move?

Consider two further tests. Both are imagined failures. In each, compare a planned departure with an abrupt closure.

* **A social host shuts down.** The bakery has exported every post. Its old host used to tell readers where to send replies. If only that host can announce a new address, an archive alone will not get tomorrow's reply through. Give the bakery a separately recoverable address and test whether an impostor can take it over. Check that a reader's earlier block still works [after the move](../social-media-networks/can-i-change-apps-and-keep-my-audience.md).
* **A selling app closes.** The customer can show a receipt and the bank can confirm payment. The missing shop kept the only record of which parcel was returned. If the buyer's provider had acknowledged the return and reserved funds for refunds, it could resolve the complaint and recover its costs later. What was the price of that guarantee? Compare it with [the losses and work it prevents](../commerce-networks/who-refunds-the-buyer-when-an-order-fails.md).

A second app can also fail to solve a payment problem. Nobody processed an instruction, the operator was told to refuse it or nobody would redeem what arrived. A proposed replacement can cost years of work before it carries a single payment. Each failure calls for different evidence.

## Can a working day end successfully after an outage?

On 31 July 2024 settlement through CHAPS, the UK's high-value payment system, was interrupted for 91 minutes. The [Bank of England's 2024/25 report](https://www.bankofengland.co.uk/report/2025/rtgs-and-chaps-annual-report-2024-25) attributes the disruption to an expired certificate within the Bank's infrastructure. It extended settlement by about an hour. The Bank reports that across the incidents listed, it settled every instruction submitted to it by the end of the day.

Extending the day protected the payments. It tells us less about the people waiting for them. In [an earlier outage](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#what-can-we-learn-from-real-systems) every submitted payment also settled the same day, yet some house purchases were delayed. A buyer would want another measure. How long did it take to obtain the keys, and what did the delay cost?

The distinction matters for the alternatives. Extending hours may resolve the backlog at less cost than operating a second service year-round. An advance against a confirmed instruction might protect buyers who need to move before the backlog clears. Neither helps someone whose request never reached the system unless a provider takes responsibility earlier. Compare the [orders completed in time](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md), including refused and abandoned attempts.

## Can the record move while customers lose access?

In April 2018 TSB moved its customer and corporate data successfully to a new platform. According to the [Financial Conduct Authority](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings), failures immediately disrupted branch, telephone, internet and mobile banking. The records arrived and customers still could not use them. A [customer changing banks](../governance-and-exit/can-users-really-switch-providers.md#can-a-service-move-the-payments-for-bob) through the UK switching service faces a smaller, planned move that both banks have agreed to support.

Neither case measures the ability to leave a failed provider en masse. Before relying on an exit, [withdraw the largest supplier's support](../governance-and-exit/what-if-the-largest-operator-leaves.md) in a rehearsal. Pay a new customer, refund a former one, answer the telephone and settle a disputed fee while other businesses are still moving.

## Can many operators stop together?

On 6 February 2024 the Solana network stopped finalising blocks at 09.53 UTC. According to [Anza's incident report](https://solana.com/news/02-06-24-solana-mainnet-beta-outage-report), operators coordinated a restart from an agreed point with an updated software release. Progress resumed at 14.55 UTC. The incident stemmed from **single-client software monoculture**: almost every validator ran the same implementation, so one bug halted independent operators together—paralleling Google's shared policy fault. Subsequent work on independent validator clients (such as Firedancer) directly targets that vulnerability, and Solana operated without another full network halt through late 2026. Separate operators can cooperate on recovery, yet shared software can still stop them together.

Solana's [performance report](https://solana.com/news/network-performance-report-march-2024) gives 99.94% availability from 1 March 2023 to 29 February 2024. For scale, 366 × 24 hours × 0.0006 is about 5.27 hours. A rounded annual percentage can be consistent with hours of continuous disruption. Both accounts include the February incident. Counting them as independent observations would count the same interruption twice.

It would be misleading to compare those five hours directly with 91 minutes and infer a ranking. The systems offer different services, operate on different schedules and describe recovery differently. Neither report estimates the losses the same customers would have suffered on the other system. A useful comparison needs a common workload, time at risk, the proportion of orders affected and the cost of recovery.

For each candidate, rehearse the loss of its largest operator, the loss of a supplier shared by several apparently independent operators and a disagreement about which transactions were accepted. Record who can restart the service, how others can check the chosen point and what happens to instructions accepted on only one side of the interruption.

## What happens when a shared service is told to exclude a country's banks?

SWIFT carries payment instructions between banks around the world. Its member banks own it as a cooperative under Belgian law, so it must comply with decisions of the European Union. According to the [Banque de France](https://www.banque-france.fr/en/publications-and-statistics/publications/sanctions-against-russia-role-swift), it excluded Iranian banks in 2012 on that basis. After Russia invaded Ukraine it excluded seven Russian banks on 12 March 2022 and three Belarusian banks on 20 March, before the European Union expanded the ban in June 2022 to three more Russian banks (including Sberbank, Russia's largest) and another Belarusian bank.

The service itself kept working. What changed was who could use it. Belonging to a cooperative gave the excluded banks no protection from a government with authority over the operator. Their customers lost the same route whether or not they had anything to do with the war. The Banque de France describes the manual alternatives as slower and less efficient, and notes that a partner bank helping to get round the exclusion could itself breach the sanctions; affected countries responded by expanding domestic messaging systems (such as Russia's SPFS) and fragmented bilateral channels.

Supporters see the reach of a shared service as its strength. One decision can put pressure on a government without the use of force. Critics see a dependency. Countries that had no say in the decision can be cut off by it, and others may expect the same treatment one day. Both views describe the same concentration of control.

For a new network, list the governments able to instruct each operator, issuer and gateway. Then ask whether its users include people one of those governments may want to exclude. Connections under different laws reduce the risk of a single order closing every route only if at least one route can operate independently. A single authority may still be able to reach an institution that every route needs. An open network can keep recording transfers after one operator is told to stop, while an issuer or an exchange under orders can still refuse to pay out. [Whether a refusal is legitimate](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#when-is-a-refusal-legitimate) is a separate question from whether the network could resist it.

## Can the record work while the payment asset fails?

In March 2023 Circle reported that it could not withdraw 3.3 billion US dollars of **uninsured commercial bank cash deposits** backing USDC from Silicon Valley Bank, about 8% of the reserves at the time, while its short-term US Treasury bills remained intact. USDC traded below a dollar and recovered its peg only after US regulators stepped in to guarantee all uninsured Silicon Valley Bank depositors—showing that sovereign banking backstops, not ledger mechanics, rescued the asset. The networks carrying the token went on recording transfers. The trouble also reached Dai, a second token, because a [facility exchanged the two at a fixed rate](../web3-networks/division-of-responsibilities.md). Counting two tokens as two independent ways to pay would have missed that link.

Open networks also experience a failure mode rare in traditional payment rails: **irreversible smart-contract and cross-chain bridge exploits**, where a single coding flaw or compromised bridge multisig drains pooled user funds in seconds with no central issuer able to reverse the transfer. Compare operational resilience across both institutional freezes and code-level exploits.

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
| Extra operators or regions improve resilience | Remove a common control plane, client implementation or shared supplier while processing pending and new orders | Every operator or region fails together on one software bug, policy change or recovery decision |
| Independent payment assets isolate bank failure | Trace cash deposits, sovereign bills and cross-token conversion facilities under a major bank or bridge failure | An uninsured bank deposit, shared bridge or fixed-rate swap transmits the failure across assets |
| Charging holders keeps small payments affordable | Compare total user costs, entry and timely completion with subscriptions plus low fees, including people who leave | Recurring costs reappear in conversion terms or small traders lose their provider |
| Treasury spending disperses control | Trace recipients, subsequent sales, delegation and the minimum coalition able to block entry before and after spending | The largest group receives more than it pays and becomes harder to replace |

[Adoption figures and working services](what-working-networks-deliver.md) show what users can gain. The incidents identify ways a service can fail. They leave the relative frequency and the response to a new funding rule open. Compare [how a new service could attract its first users](how-can-an-open-network-get-started.md) with [the best change to the existing one](which-network-should-we-choose.md).
