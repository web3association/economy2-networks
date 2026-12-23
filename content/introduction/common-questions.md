---
description: "Which decisions belong to the operator, the issuer, the people using the service and the people who fund it."
---

# Common questions

## What makes a service a network?

People who use different providers can still reach one another because the providers agree on rules for exchanging instructions. Sometimes one operator serves everyone. Sometimes independent services [agree what counts as payment](../choosing-a-network/can-separate-providers-work-together.md). An open network can let new operators join under published conditions. Each arrangement needs a way to deal with conflicting instructions.

## Does this apply outside money?

Yes. A [ticket that works at five cinemas](../choosing-a-network/one-ticket-five-cinemas.md) needs a way to decide whether someone has already used it. A social network needs to let readers [find a writer who changes provider](../governance-and-exit/can-users-really-switch-providers.md#does-a-shared-protocol-make-a-provider-replaceable). Only the first example needs a single decision about which use came first.

## Can someone sell a right they have already pledged?

It depends on what the lender agreed to and whether the buyer takes the right subject to the pledge. A [receipt for £100 of flour](../how-transfers-work/who-can-collect-the-flour.md) can secure an £80 debt. If the warehouse releases £25 of flour while the debt stands, even selling everything left for £75 would leave the lender short.

## Can a shop refund me without knowing my new account number?

Yes, if its provider can [return the payment against the original reference](../how-transfers-work/who-needs-to-see-a-payment.md). Somebody must still be able to find the right destination after the move. Check that the old provider cannot block the refund and that the reference cannot reveal your other purchases.

## Why would someone stay with an expensive provider?

It might be the only way to reach customers. A shop can find a cheaper operator and still lose money using it if the customers have to move too. [Five bakeries and a mill](../choosing-a-network/who-should-own-the-network.md) show how the price of reaching another provider's customers can determine whether a rival survives.

## What does Web3 add?

In the [Web3 networks considered here](../web3-networks/introduction-to-web3.md), independent participants can check a common record and use it through different applications. A new service might [arrange a loan and purchase together](../web3-networks/introduction-to-web3.md#can-a-new-service-combine-existing-rights) without negotiating a separate agreement with each marketplace. An independent operator might also help a person whose usual provider refuses service. A token issuer might still be able to prevent redemption, and copying records can make private information hard to recover. Check which decision the new arrangement changes for the person using it.

## Does every shared ledger need a coin?

No. Known organisations can share a register and pay operators by contract. An open system faces a harder question about how strangers gain influence and who will keep doing the work if the founders leave. [A native coin](../web3-network-coins/role-and-necessity-of-the-network-coin.md) is one possible answer.

## Is a public record enough to keep the service open?

A shop can show that it submitted a payment and still be unable to get anyone to include it. Check who can accept instructions, decide their order, keep the service running and let a new operator enter. A public record may also expose commercially sensitive information. [Choose what needs to be shared](../choosing-a-network/who-should-keep-the-record.md). Then test whether [another provider can complete the order in time](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md).

## Can a network accept a token without requiring every user to hold its coin?

A wallet can pay fees and recover the cost in the token, in a subscription or through a merchant. It needs a reserve or a reliable source of coins. Failure of that service could block a user who appears to have enough tokens. [Follow the fee and the claim separately](a-simple-worked-example.md).

## How can I tell a lawful refusal from an unfair one?

Ask who decided, under which rule, for how long and who can overturn the decision before the loss becomes permanent. A provider may be right to stop a stolen payment and wrong to stop a competitor's. [Compare the signs of each](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#when-is-a-refusal-legitimate).

## Can a token fail without bringing down the network?

Yes. An issuer can stop paying while records still update. Other tokens used as backing or offered in exchange for the first can lose value too. Conversely, a common network outage may interrupt several sound currencies. [Check each shared dependency](../web3-networks/division-of-responsibilities.md).

## What happens to a coin if its digital signatures can be forged?

If people lose confidence in who can spend a coin, buyers may withdraw even while the network keeps processing orders. With years of warning, as for quantum computers, users can move to stronger signatures. A practical method following from P = NP could undermine those too. [Compare the causes and four outcomes for a treasury holding 10,000 coins](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md), including a service cheap enough to keep without a coin.

## Can anyone check a payment without seeing who made it?

Yes. A bank can sign digital cash without seeing its numbers, and a wallet can prove that it has enough money without showing the balance. Each has costs, and a lost phone or an unusual amount can still cause trouble. [Compare the techniques](../how-transfers-work/who-needs-to-see-a-payment.md#can-a-payment-be-checked-without-being-seen).

## Can two providers each keep to a limit while breaking it together?

Yes. Let an agent order £150 of flour through one provider and £150 through another against the same £200 weekly allowance. Both providers approve a purchase under £200. Together they have promised £300. [Count commitments when they become binding](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md) or split the allowance in advance. A customer must still be able to stop new orders, check what remains due and take over directly.

## Will agents that shop around make large networks harmless?

They could remove much of the trouble of switching. They cannot lower a price that the only gatekeeper sets or overturn its refusal. The firm supplying the agent could also become the new gatekeeper. [Follow the mill's choice with an agent](../choosing-a-network/what-could-superintelligence-change.md).

## If I stop an agent, can I spend the rest myself?

Only if nobody can still commit it for you. If £150 is already owed and an unreachable provider can still order £50, nothing is safely free within £200. [Protect a direct allowance](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md#who-can-promise-the-last-50) if you need to buy before every provider can confirm the stop.

## Can a settled transfer be corrected?

A register can retain the original payment and record a separate correction. Decide who can [authorise and fund the remedy](../governance-and-exit/when-a-transfer-goes-wrong.md). A wrong delivery, a duplicated instruction and a failure to redeem a token call for different evidence.

## What is demurrage?

Demurrage is a charge that grows with the amount held and the time it is held. At a simple rate of 1% a year, keeping 100 coins for a year costs one coin even if the holder makes no payments. Charging 1% per transfer instead would cost that holder nothing while the balance sat still. [Compare the effects on different users](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md).

## Should every coin carry demurrage?

Test every coin, including one used only for staking, collateral or fees. Can owners dictate terms by withholding it or [acquire more of the network at little risk](../choosing-a-network/can-ownership-pay-for-more-ownership.md) simply by keeping it? Remove unnecessary privileges first. Where the advantage persists, use the lowest predictable charge that curbs it fairly, even when operating costs are covered. Compare zero if the advantage disappears another way or the charge does more harm. [Suspend collection on disputed balances](../web3-network-coins/recommended-demurrage-implementation.md#when-to-change-course) if the network cannot recognise owners and honour withdrawals.

## Why would anyone lend if their balance still falls?

Holding 1,000 at 5% leaves 950 after a year. Receiving 970 for a loan improves on that by 20 before waiting and risk. But add a fee of 40 and the lender receives 1,010. [Test what the lender keeps](../web3-network-coins/recommended-demurrage-implementation.md#how-lent-coins-are-charged) after the cost of collecting the collateral and guaranteeing access. Full collateral alone cannot guarantee immediate payment.

## Can two useful services together restore a passive gain?

Yes. A 4% return can exceed a 5% charge if two discounts each take a percentage point off the rate. Even at the full rate, a holder can [borrow against a stake and stake again](../web3-network-coins/recommended-demurrage-implementation.md#can-two-losses-leave-a-gain) if the debt falls faster than the staked balance. Give a discount only for extra service at a competitive cost and only when the combined terms prevent lasting low-risk gains from ownership.

## Can people still save?

Yes. Someone keeping 1,000 coins for a year at 1% gives up ten. If the bill is fixed at 1,000, the saver must allow for those ten and any further costs. Lending can offer better terms but involves time and risk. Keep [ordinary payment balances](../web3-network-coins/recommended-demurrage-implementation.md#what-backs-a-payment-balance) affordable and available without making people lend.

## Can a charge on the coin fund public services?

Use receipts first to operate, maintain and improve the network and its ecosystem. Seek agreement to fund wider public goods from what remains. A nation issuing its own money puts essential public services first. Count only the proceeds each can actually spend. [Trace payments to the final supplier](../choosing-a-network/who-pays-and-who-gains-control.md).

## Would charging holders prevent concentration?

A charge can curb one source of consolidation. It stops low-risk returns on the coins from paying for more of them. Someone with another income can still [buy back what the charge takes](../choosing-a-network/can-ownership-pay-for-more-ownership.md#what-can-a-holding-charge-not-stop) or buy a rival outright. A proportional deduction followed by destroying the coins leaves relative holdings unchanged. [Paying the proceeds back to owners](../choosing-a-network/can-ownership-pay-for-more-ownership.md#who-receives-the-charge) can restore their advantage. Some people can replace lost coins more easily than others. At the same rate on every balance, the distribution after collection depends on who receives the proceeds. A concentration of delegated votes or operating contracts can persist even if coin ownership spreads. [Test both measures](../choosing-a-network/who-pays-and-who-gains-control.md#who-ends-up-with-the-coins).

## Does staking always make the rich richer?

No. If everyone stakes on the same terms and keeps the rewards, each owner's expected share stays the same. Shares grow when some people pay the fees and others collect them, or when only large holders get the best terms. [Compare the research with the conditions that change its result](../choosing-a-network/can-ownership-pay-for-more-ownership.md#who-would-keep-paying).

## Could a network stop charging once it grows?

Cheaper funding can replace a charge used only to pay for service. [Test the terms at zero](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md#should-a-common-charge-end-when-the-service-gets-cheaper). Would the largest holder regain the power to withhold money or buy more coins and infrastructure through protected returns? Keep the charge where it still curbs that advantage fairly. End it where the advantage has gone or the harms outweigh the benefits, with service and earlier commitments protected.
