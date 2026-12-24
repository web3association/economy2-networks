---
description: "Set one limit across providers, count orders on credit and work out what remains safe to spend after revocation."
---

# Delegating and revoking spending authority

Bob allows two services to order flour for his bakery. One buys his usual flour each Sunday. A second can replace a missed delivery at short notice. Each can use a different provider. Bob wants to owe at most £200 in total at any time and to be able to buy flour himself.

Giving each service permission to spend £200 could leave him owing £400. A £150 purchase on credit counts as soon as the supplier can require payment. Waiting for the bank debit could give the other service time to commit another £150. This problem already arises with standing orders and purchasing staff. A more capable agent can reach more suppliers before anyone notices.

## What does the limit cover?

Choose the supplier, goods, quantity, maximum price including fees, frequency, deadline, expiry and who may amend or renew the instruction. Decide whether an agent may delegate and whether it can arrange credit. Include any new agent in the same total. Give Bob a record he can understand and the mill evidence of the authority that covered its particular order.

| Rule with a £200 ceiling | A £150 order accepted on Sunday, still unpaid on Monday |
| --- | --- |
| New orders each calendar week | Monday allows another £200. The two bills could total £350 |
| All unpaid commitments | Only £50 remains until payment or release |
| Money leaving the account this week | If both bills fall due this week only £200 can leave. A debt may go unpaid |

Agree the time zone, how recurring orders use later allowances and whether refunds restore room to spend. Apply more than one limit if needed. A weekly cap can stop repeated small purchases even after each bill has been paid. An outstanding limit protects the total still owed across weeks.

[Open Banking's variable recurring payments proposal, section 3.2](https://standards.openbanking.org.uk/get-started/propositions/p26/) illustrates cumulative limits within a consent. A cap within one permission cannot cover orders made through another provider or a promise to pay later. To bind the total, every route capable of committing Bob needs to respect the same budget or a defined part of it.

## How much can Bob spend when he presses stop?

Assume the ceiling covers all commitments, including Bob's own purchases, and that each provider's authority is already bounded against that £200 budget (rather than granting each an uncoordinated £200 limit, which would expose Bob to £350 if one provider became unreachable after a £150 order). Count confirmed debts and amounts that could still bind him. Count a reservation and the order that used it only once.

| State after an order for £150 | Already committed | Still at risk elsewhere | Safe for Bob to spend |
| --- | ---: | ---: | ---: |
| The other provider holds a £50 reservation and is unreachable | £150 | £50 | £0 |
| That provider confirms cancellation before any order | £150 | £0 | £50 |
| The mill then cancels the first order for a £20 fee | £20 | £0 | £180 |
| The fee is paid and there are no other outstanding claims | £0 | £0 | £200 |

A stop request alone frees nothing. A deadline can release a reservation only if the seller can no longer accept an old instruction or demand payment afterwards. If a seller accepted in time but its reply is late, reconcile that order first. A provider can guarantee to meet any excess from its own funds. Two orders may still arrive and two suppliers may still need paying.

There is a hard distributed-systems trade-off here: no network can guarantee a single strict £200 cross-provider ceiling, uninterrupted offline ordering and zero risk of excess debt simultaneously. Making a shared budget binding requires a clear **liability rule**: every seller or provider that wants to bind Bob must obtain a live, cryptographically signed, unrevoked reservation token before accepting an order, and any seller that extends offline credit without one bears the excess loss itself.

Compare two enforcement architectures for revocation and direct use:

* **Provider-mediated mandates** (such as card tokens or Open Banking consents) rely on account providers honouring a stop instruction via an independent telephone or in-person route. They fit commercial credit contracts well, but can lag when a provider is unreachable or slow to reconcile.
* **Cryptographic session keys and capability tokens** (used in smart-contract wallets and open protocols) let Bob's **root key** atomically revoke every delegated agent key on the shared ledger and transact directly without any provider's cooperation, provided the base layer is not congested. For **chained sub-agent delegation**—where Bob's purchasing agent hires a logistics sub-agent—attenuated capability chains ensure that revoking the parent key or letting a short lease expire automatically cuts off every downstream sub-agent, while pre-agreed cancellation caps bound sub-contract exit fees.

Give Bob an independent telephone, in-person or root-key route to stop new orders, see which providers have confirmed and place a direct order without reactivating an agent. Require fresh authority to raise a ceiling or restart after expiry. On a move to another service, carry over debts and cancellations. Never restore a mandate from an old copy when a more recent withdrawal might be missing.

A strict £200 ceiling also cannot stop **adversarial manipulation (prompt injection)** inside the limit: a malicious product listing, invoice or web page can embed hidden instructions that trick an agent into authorising a £190 payment to an attacker. Pair aggregate limits with payee allow-lists, per-merchant caps and explicit human confirmation for any new recipient or changed bank details. [Resolve the disputed order](when-a-transfer-goes-wrong.md#what-changes-when-an-agent-acts) separately.

## What happens to a running job?

Try a different use of the remaining £50. Bob still owes the mill £150 on credit. An agent books a computer for a longer forecasting job than the [three-hour calculation](../distributed-computing/what-computing-work-should-earn-a-payment.md). Under this different contract booking costs £18 and use costs £4 an hour for up to eight hours. Assume each hour started is payable and there are no other fees.

If the agent can commit to the whole job, count £18 + 8 × £4 = £50 when the booking is accepted. Bob's £200 limit is full even before the machine starts. A second supplier offering a faster forecast for £25 cannot be hired on top of it.

Bob withdraws the agent's authority during the third hour. The agent can no longer hire another machine. Whether the existing one stops depends on the agreement.

* If the provider confirms termination before hour four, Bob owes £18 + 3 × £4 = £30. The mill and the computer supplier together can demand £180. He can safely spend another £20.
* If cancellation takes effect only after hour four, he owes £34 for the computer and has £16 left.
* If the booking is binding for eight hours, he still owes £50, even if he discards the result. An unanswered cancellation request also leaves all £50 at risk until the supplier's entitlement is clear.

For a [job that another provider may have to finish](../distributed-computing/can-a-different-provider-finish-the-job.md), decide whether to reserve part of the budget for a restart. A contract that can renew indefinitely at a variable price cannot fit a strict limit without a maximum bill, a fresh decision before each extension or someone else underwriting the excess. Agree what happens to unfinished work if renewal is refused.

## Who can promise the last £50?

* **Reserve against one total.** A common service reserves the worst amount payable before either agent can bind Bob. Give repeat requests for one order the same reference. Only one can take the last £50. If the service stops, further orders may have to wait.
* **Divide the authority.** Give each provider £100 that expires under terms the mill accepts. The agents can act independently during an outage, but neither can make a legitimate £150 purchase. Before moving an allowance, close the old authority and count everything already committed.
* **Protect direct purchases.** Keep £40 exclusively for Bob and £160 for all agents combined. With £150 ordered and £10 still exposed, Bob can buy £40 himself through an independent route. An otherwise acceptable £180 automated purchase needs a fresh decision. The direct route must still reach a willing seller and have funds.

For a strict right to buy personally during a failure, reserve enough for a useful purchase in advance. Otherwise give Bob the choice to wait or deliberately increase his exposure after seeing the worst case. A bank balance alone cannot tell him what is free to spend.

The shared service needs a budget reference, amount, currency, validity, status and evidence of who can change it. The supplier needs the order details. Neither needs a list of all Bob's other purchases to check the total. A common operator may still infer trading relationships from timing. Compare divided limits if that knowledge gives it too much leverage. Let an independent reviewer see [only what a dispute requires](../how-transfers-work/who-needs-to-see-a-payment.md).

## What if every agent chooses the same minute?

Suppose superintelligence makes it cheap for each business to predict demand and reserve the best place immediately. Return to [130 requests for 100 places](../choosing-a-network/who-gets-the-next-place.md). The wholesaler's agent books 80 and 20 shops get the rest. Thirty shops wait. If the wholesaler abandons 30 reservations after the deadline, only 70 places are used. A forecast that appears accurate for one firm can make the whole queue less reliable.

If those 30 reservations expire early enough and the waiting shops can respond, all 50 shops can trade alongside the 50 wholesale orders that proceed. A last-second release helps little if a person ordering by telephone needs two minutes. Compare shorter holds with deposits lost on abandonment, funded places for urgent orders and extra capacity. Test whether a small shop can afford the deposit and whether an earlier expiry causes good orders to fail.

Several competing agents might rely on one scheduling supplier. Let it favour its own orders, then take it offline while Bob cancels. Check whether a rival can still book, a manual order can still get a place and a cancellation reaches every supplier able to bind him. If all three depend on the same firm, [change who controls access](../choosing-a-network/who-should-own-the-network.md) before entrusting more purchasing to agents.
