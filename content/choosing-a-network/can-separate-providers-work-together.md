---
description: "Test whether common rules and a way to settle differences give traders enough freedom to choose their provider."
---

# Interoperability between providers

A town has two trading cooperatives. Bob likes the one that pays him promptly. His mill likes the one that accepts instructions over the phone. Both could join the larger cooperative and settle every purchase in the same accounts. It would also give that cooperative the power to set the price of reaching almost every supplier.

A second possibility is to agree what a payment means and let each cooperative keep its own accounts. Each member needs one provider. Each cooperative takes responsibility for reaching the other. The case for going further depends on which decisions remain in a single pair of hands.

## Which facts must the two sides agree on?

Bob tells his cooperative to pay the mill £200. It reserves £200 on his account and sends the amount, the intended recipient and an instruction number to the other cooperative. The receiving cooperative replies that it can credit the mill. Under one possible agreement, that reply commits the first cooperative to pay the second, even if Bob later disputes the purchase. The mill can now release the flour.

Consider three failures.

* **The reply goes missing.** Bob sees £200 unavailable. The mill sees £200 received. Sending a new payment risks paying twice. Both cooperatives need to recognise the original instruction on a second enquiry and return its status. Set a deadline for answering and agree who advances funds while the outcome is unclear.
* **The wrong mill receives the credit.** The instruction number lets the reviewer find the two records. Compare the amount, recipient and authorisation at each end. The reviewer still needs to determine whether the supplier gave the wrong details, Bob chose the wrong account or a cooperative misdirected the funds. Each possibility gives a different party the best opportunity to prevent a repeat.
* **The paying cooperative fails before settling.** The mill wants to know if it may keep the credit. Its cooperative needs the means to honour that promise. A common message format cannot fund a shortfall.

Agree on the identity of the recipient, the meaning of acceptance, what counts as a repeat instruction, deadlines, evidence for a dispute and the remedy when a participant cannot pay. An independent directory can translate a shop's familiar name into a destination. If one firm controls that directory, ask whether a shop can switch its entry in time and how a wrongful change is reversed.

## How much must change hands?

In a hypothetical day Bob's cooperative accepts £9,000 of payments to the other. Payments worth £8,000 go the opposite way. Settling the difference means the first cooperative transfers £1,000 at the end of the day. Its members still need enough money or credit to cover their individual purchases.

Now put the £9,000 of outgoing instructions in the morning and the £8,000 of incoming ones in the afternoon. If the first cooperative fails at noon, the second may already have made £9,000 available. Yesterday's small closing payment gives little reason to expect a small loss today.

| Arrangement | Who waits or supplies funds? | What can go wrong? |
| --- | --- | --- |
| 24/7 prefunded real-time settlement | Each cooperative keeps funds ready in a shared settlement account before sending | Ties up intraday liquidity; a small cooperative can run short during a morning surge |
| Settle each instruction first (scheduled hours) | The sender supplies funds throughout the day | The mill waits if the settlement service closes or runs short of capacity |
| Frequent intraday batching with liquidity-saving offsets | Cooperatives offset matching payments several times a day | Smaller exposure than end-of-day netting, but still requires cover between cycles |
| Advance against a deposit | The paying cooperative sets aside funds in advance | A £3,000 deposit leaves £6,000 exposed at noon unless someone limits the advances |
| Limit the outstanding amount to £3,000 | Later customers wait until funds arrive or the cooperative adds cover | £6,000 of morning business may miss its deadline |
| Guarantee the excess | A guarantor promises to cover up to £6,000 beyond the deposit | Several members may call on the same guarantor at once |

The calculation assumes the deposit is accessible on failure, the agreement permits opposite obligations to cancel and the credited amounts are owed in full. If a failed cooperative's creditors can demand the gross sums separately, examine each obligation on its own. A smaller final transfer saves funding only to the extent that someone can safely wait.

## Do all the providers need to connect to one another?

With six providers, a separate two-way connection for each pair means 6 × 5 ÷ 2 = 15 connections. Ten providers require 45. One shared service with ten connections can do the routing. At £1,000 per connection each year, it saves £35,000 before paying for the shared service, any backup and the work of agreeing the rules.

If common software cuts the cost per direct connection to £200, 45 direct connections cost £9,000. Ten connections at the same new price now leave only £7,000 for the shared service before its cost advantage disappears. At £12,000 for that service and its backup, the first comparison favours the hub and the second favours direct exchange. These figures assume every pair needs to exchange payments and each connection costs the same to maintain. Separate **technical routing** from **legal governance**: even when direct messaging is cheap, ten providers still struggle to negotiate and update 45 bilateral liability, dispute and settlement contracts, which is why interoperable systems usually combine direct or hub routing with one **multilateral rulebook**. A small provider may instead buy access through an existing member. Count the new dependence on that member.

The [BIS Innovation Hub's 2024 Nexus design](https://www.bis.org/publications/nexus-enabling-instant-cross-border-payments) sets out how domestic instant payment systems could connect across borders under common rules. Crossing jurisdictions adds currency conversion, differing finality laws and separate sanctions regimes on top of domestic routing. Nexus addresses oversight, revenue and operations alongside technical compatibility. The design supports treating interconnection as a serious option. It supplies no estimate of the costs for these domestic cooperatives.

Interoperability also introduces a real trade-off in **fraud detection**. One integrated platform sees both buyer and seller histories across every transaction and can spot coordinated scams quickly. Separate providers see only their own customers unless they share risk signals under strict privacy limits—a design tension to weigh alongside the benefits of switching.

## Can all five bakeries pay after the mill moves?

Take the [mill with five customers](../understanding-networks/why-does-a-network-become-more-valuable.md). One bakery uses the new provider. The other four keep their accounts. Before the mill commits, ask each bakery to pay a separate invoice through its usual service. Count a success only when the mill can use the money by the agreed time and the payer owes nothing further. Test a refund in the opposite direction too.

On Friday one customer schedules a payment for Monday. The mill switches on Saturday. Ask the old provider to forward the instruction under a time-limited agreement. Then remove it from the exercise. If only the old provider knows the new destination, a move that succeeds with its cooperation still leaves four customers exposed. Compare an independently maintained directory with letting the mill notify each customer directly. Five regular customers might manage direct notice cheaply. A utility with thousands of occasional payers could gain much more from the directory.

A smaller provider might connect through a bank while it builds up volume. The [Bank of England's arrangements for non-bank payment providers](https://www.bankofengland.co.uk/payments/access-to-uk-payment-systems-for-non-bank-payment-service-providers) illustrate the operational obligations and funds some direct participants must set aside. Include those costs when comparing direct participation with a sponsor's fee. If the only sponsor also supplies the competing retail service, test [its terms for rivals](who-should-own-the-network.md#could-the-owner-afford-its-own-access-price) and the time needed to replace it.

## Who can still prevent the connection?

Suppose every pair of providers can exchange orders. Try the same purchase at three points in the journey.

| Where the buyer starts | What might still be controlled by one firm? | How to check whether another provider can compete |
| --- | --- | --- |
| The buyer asks for a bakery nearby | A search service ranks its own shops first and charges the others to appear | Search through an independently run app using the same public offers and compare which shops can be found |
| The buyer knows the bakery's name | A directory decides which service may receive orders for it | Change the destination after the old provider stops answering and check that orders still reach the bakery |
| The buyer has the correct destination | A gateway that passes orders between providers delays rivals' requests | Bypass the gateway and check whether the bakery still accepts the request and can issue a refund |

A search result is a recommendation. A directory entry for a known shop is a statement about where to send the order. Several search services can disagree usefully. Two directories sending payments to different owners for the same name need a way to settle the conflict. A backup gateway helps only if the other side recognises its authority. The best remedy can differ at each step.

Compare the cost of a second route with a right to use the first on equivalent terms. A rarely used backup can be too slow to take over and an appeal can come too late. Rehearse withdrawal of the largest supplier while a purchase is pending, including [the cost of keeping both routes available](../governance-and-exit/what-if-the-largest-operator-leaves.md).

## When does interconnection protect choice?

A common address may let the bakery reach another provider and still leave one directory able to refuse its instructions. [Test a rival's order and refund](who-should-own-the-network.md#what-if-the-owner-matches-its-own-price) under the same conditions as the owner's. If connecting the networks reduces the income that paid for a remote connection, [price its replacement](who-should-own-the-network.md#what-if-competition-removes-the-money-for-access) before relying on the change.

Suppose both cooperatives remain free to keep accounts, but the larger one can refuse every instruction from its rival. A member with customers on both sides has a reason to move to the larger one. Even a small difference in reach may grow as each departure makes the smaller service less useful.

A duty to carry eligible payments on equivalent terms can remove that advantage. Apply it to delays, fees and access to the directory as well as formal membership. Permit refusal for a defined risk with evidence, temporary limits and prompt independent review. Otherwise a weak provider can impose losses on the rest. [Brazil's experience with Pix](../evidence-and-adoption/what-working-networks-deliver.md) shows what broad participation can do for the reach of a service. Publish a test payment from a new member and measure the time until its customer can spend the funds.

Where refusal by all recognised providers is the very problem, compare [open entry for operators](who-should-keep-the-record.md) and a separate way to settle. Where they all use the same failing issuer, first test [another way to complete the sale](can-people-still-trade-when-a-provider-fails.md).
