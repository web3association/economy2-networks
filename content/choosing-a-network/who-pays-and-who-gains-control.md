---
description: "Hold the service constant, compare ways to finance it and follow the receipts to the people who end up with power."
---

# Who pays and who gains control?

Suppose an open network needs £10,000 a year to pay its operators and maintain the service. Its first grant of £30,000 covers three years at constant costs. Spending it more slowly buys time. It creates no income for year four. Should users pay for transfers, members subscribe, the network issue coins or holders pay for keeping them?

## Compare the same work

Assume 100,000 transfers, 100 members, a million coins and a price of £1. Operators need pounds. Ignore collection costs and changes in behaviour in the first calculation. All the fees in this example go to the service. A payment for scarce space does not always do so. [Ethereum's fee specification](https://eips.ethereum.org/EIPS/eip-1559) destroys the base fee and distinguishes it from the priority fee. Counting the whole amount paid by users as an operator budget would overstate what is available.

| Funding rule | Starting receipts | Which assumption matters most? |
| --- | ---: | --- |
| One or more sponsors buy the service | £10,000 by contract | Whether funding can be withdrawn or used to dictate access |
| Members subscribe | 100 × £100 | Whether low-volume members stay and new ones can join |
| Members subscribe and users pay a smaller fee | 100 × £50 plus 100,000 × 5p | Whether customers keep paying for membership when trade falls |
| Users pay per transfer | 100,000 × 10p | How many users switch, delay or combine payments |
| Charge every balance for time held | 1,000,000 × 1% × £1 | Who carries the balances, which qualify and what a sale realises |
| Collect from both users and holders | 100,000 × 5p plus 1,000,000 × 0.5% × £1 | Whether the two sources fail together |
| Issue coins to the operators | 10,000 new coins if all can be sold for £1 each | What buyers will pay for the additional supply |

Let one group of customers replace 10,000 payments with 250 invoices. At 10p a transfer the service loses £975 each year before any savings on processing. [The bakeries' new payment dates](../evidence-and-adoption/when-should-the-bakeries-pay.md#who-pays-for-the-transfers-that-disappear) show when passing that loss back to the group changes the choice.

A contract is an especially strong alternative if a few customers need reliable capacity and can commit in advance. Cap control rights separately from the amount subscribed. A sponsor might cover a public service more cheaply than charging a small fee on every message. If the sponsor demands a veto, publish the terms and test how long a reserve can fund alternative arrangements.

For the mixture of usage fees and a balance charge, charge 0.5% on all one million coins and 5p per transfer. If transaction count halves and the price and bands are unchanged, fees alone yield £5,000, the charge £10,000 and the mixture £7,500. Restore activity and let half the coins qualify for one fifth of their usual rate. The three amounts become £10,000, £6,000 and £8,000. A mixture covers part of the loss in either event. A reserve of £2,500 covers the mixed shortfall in either of these two cases, but the same shocks together leave only £5,500 and require £4,500.

The £50 subscription and 5p fee bring in £7,500 at half volume if all members stay. Discounts on coins leave this budget untouched. But if 40 of the 100 subscriptions also lapse while 50,000 transfers remain, the result is £3,000 plus £2,500. Both mixtures now leave £4,500 to find. The useful distinction is which pair of losses is more likely and who must make up the difference.

A business providing one hundredth of the agreed membership income can still be responsible for most transactions. Offer several levels of advance purchase, let small users share a subscription or give them a usage-only tariff. Test whether enough large customers still commit when they too can choose that tariff. The [cost to each kind of customer](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md) can change how much the network earns.

## What if everyone can choose the cheaper tariff?

Separate the choice of account from a charge imposed by the whole network. Here a provider offers two accounts under contract and can identify which balances it holds on each tariff. The coin itself has no automatic deduction. Keep the service, price and yearly activity fixed. Consider two groups. The first makes most transfers. The second holds most coins. Everyone can choose either 10p a transfer or 5p a transfer plus 0.5% a year on the balance held. The coin is still worth £1.

| Group | Annual transfers | Average coins held | At 10p only | At 5p plus 0.5% | Cheaper bill |
| --- | ---: | ---: | ---: | ---: | ---: |
| Frequent users | 80,000 | 200,000 | £8,000 | £4,000 + £1,000 | £5,000 |
| Large holders | 20,000 | 800,000 | £2,000 | £1,000 + £4,000 | £2,000 |
| Both groups | 100,000 | 1,000,000 | £10,000 | £10,000 | £7,000 |

Each tariff covers the bill if used alone. Suppose everyone within each group has the same balance per transfer. Let everyone choose the cheaper tariff and income falls £3,000 short. If some people within a group would save more by choosing differently, total income falls further. For each customer, start with the first tariff and subtract the saving from switching if it is positive. Add those savings across customers. They are exactly the revenue shortfall if usage, balances, costs and prices stay fixed. An optional subscription faces the same problem if the big customers who save on it join while those who would pay more stay on a usage fee.

If a trader can also keep most coins in an ordinary account and transfer only what is needed into the cheaper payment account just before each purchase, the balance charge may collect even less. A rule that prevents this could tie up funds or require intrusive monitoring. A small shop with only one provider may carry a larger share of the cost than a firm able to arrange automatic transfers.

An optional plan can still succeed. At 5p a transfer, 60,000 additional transfers cover the £3,000 gap if the cost of handling them is negligible. At 2p of extra cost per transfer the contribution falls to 3p and 100,000 more are needed. If extra traffic would require new equipment, compare a smaller service, binding purchases of capacity or a sponsor willing to pay for access. Count only new transfers. A switch from the 10p tariff reduces income. A [comparison with capacity reservations](../web3-network-coins/the-case-for-demurrage.md#can-a-voluntary-charge-pay-for-itself) shows how paying for two different services could close the gap.

## Who bears a fall in price?

A fee of 0.10 coin is worth 10p at £1 and only 5p at 50p. Both a fixed coin fee and a charge on balances lose half their purchasing power. A 10p tariff collected at the current exchange rate would instead require 0.20 coin. Test whether that many transactions still go ahead. If the operator accepts coins, find out who meets the electricity bill when they fall in value.

A quoted £1 price can also flatter the budget. Suppose buyers offer £1 for 2,000 coins and 80p for the next 8,000. Selling all 10,000 realises £8,400 before fees. At £20 an hour the shortfall leaves 80 hours of work unfunded. Offering more coins to close the gap may push the price down again. Seek binding bids or a funded commitment for essential costs.

## Could issuing coins do the same job?

Take a single collection date. Charging 1% of one million coins transfers 10,000 to operators, leaving the original holders 990,000. To give operators exactly 1% by issuing new coins, solve for an issue that equals 1% of the enlarged total. One million divided by 99 gives about 10,101.01 new coins. Issuing just 10,000 gives them 10,000 ÷ 1,010,000, or about 0.9901%.

A holder starting with 100,000 and receiving no income now has 9.9% of the stock either way. Under collection the holder has 99,000 coins. Under issuance the holder keeps 100,000. If total market value stays at £1 million and sales leave prices unchanged, the new price under issuance is 99p and the operators receive £10,000 either way. A fixed obligation of 100,000 coins still falls due in full. The first holder must obtain 1,000 more coins and the second can pay immediately.

A uniform percentage charge has a stronger case where a fixed supply is valuable, balances can be measured fairly and a predictable recurring cost has benefits beyond financing. Issuance avoids debiting millions of contracts and can be easier to account for. The equality in shares assumes identical recipients, universal coverage and no competing changes. It can [hold across repeated collections](../web3-network-coins/the-case-for-demurrage.md#would-issuing-coins-achieve-as-much) if earlier recipients face the same terms as everyone else. It gives no forecast of market value, exit or spending. Where the coin only pays operators, compare both rules with [paying them in an existing asset](../web3-network-coins/role-and-necessity-of-the-network-coin.md).

## Who ends up with the coins?

One owner starts with 400,000 of the million coins. A uniform 1% charge takes 4,000 from that owner and 6,000 from everyone else. The supply stays fixed. Let the treasury spend all 10,000. Assume the suppliers keep their receipts and no other coins move.

| Share of the contracts paid to this owner's firms | Owner's final coins | Share of all coins |
| --- | ---: | ---: |
| None | 396,000 | 39.6% |
| 40% | 400,000 | 40% |
| 70% | 403,000 | 40.3% |
| All | 406,000 | 40.6% |

Destroying every coin collected would leave 396,000 out of 990,000, exactly 40%. The owner loses units but retains the same fraction and the network still needs to pay suppliers. Compare a narrower reform. Keep the subscriptions and remove voting power from balances. That can remove a veto immediately while letting the owner keep all 400,000 coins. Neither rule does the other's job.

Even a productive firm doing valuable work can acquire more power. With a 0.2% rate on its entire opening balance and 1% on everyone else, this owner pays 800 of 6,800 collected. A little under 12% of spending now restores its entire position. For any fixed stock the break-even share of spending equals the owner's payment divided by the amount actually spent, assuming no other flows. If only half the receipts are spent, the required share doubles. Track the treasury's growing control as well.

At £1 per coin the discount leaves the £10,000 programme £3,200 short. To fund the same work while keeping the discounted rate at one fifth of the ordinary rate, scale both by 10,000 ÷ 6,800. The rates are now about 1.4706% and 0.2941%. The owner pays about 1,176.47 coins and everyone else pays 8,823.53. Winning 11.76% of the spending still almost restores the owner's position, compared with 40% under a uniform rate. The larger bill now falls on the other holders. Their decision to stay or leave could change the calculation again.

Coins passing through an exchange may belong to many customers. Firms with different names can answer to the same owner. Suppliers pay wages and sell coins for cash. Follow the flows as far as evidence allows and report uncertain ownership as a range. Measure control of delegated votes, transaction ordering and essential services separately. Removing a discount, opening procurement or limiting a veto may do more than raising the charge.

## Can the owner buy the next part of the network?

Suppose one family holding the 400,000 coins pays 4,000 in the first year and receives 6,000 from the network. The remaining 4,000 of the 10,000 collected go to others. With no other trades, the family ends with 402,000 out of one million. If it paid independent workers 3,000 coins to fulfil the contract, it has 399,000 left instead. A treasury's list of suppliers cannot establish what their owners kept or earned for work.

Now suppose the family keeps the first 2,000 extra coins and buys a share in the common directory from an unrelated owner for that amount. Its coin balance is back at 400,000. It now owns a right to future directory income as well. The seller has the coins. Neither the coin distribution nor a rule against holding more than 40% of the coins reveals the new influence over access.

Compare a rival who can borrow against the same future income on equal terms. If that rival can bid as much but the directory refuses to recognise its connection, focus on admission. If only existing owners can pledge their holdings to obtain finance on favourable terms, test competitive finance and an independent tender for operating the directory. Track the owners of the next contract as well as the next round of coins.

## What has to survive the first grant?

Before launch, name the people paying for the first connections and the date at which every operator can walk away. Obtain bids for year four at lower volumes. Include the people who keep addresses current, hear appeals and correct records after a supplier leaves. A free first contract that hands the sponsor permanent admission rights may cost more than a loan.

At renewal, compare maintaining the present service, sharing it with a neighbouring network and replacing it. Have a second team restore the records and settle a disputed claim for the quoted price. If costs fall, ask who keeps the saving. Retain enough independent capacity to keep trading while a rival challenges the price.

If use falls, stop promising new work before spending the money needed for existing commitments. Price a smaller service, a merger and an orderly closure. A departing sponsor can take the help desk and the directory with it. [Check cash and replacement authority together](../governance-and-exit/what-if-the-largest-operator-leaves.md). A network with its own coin also needs to test [what its income will buy](../web3-network-coins/network-development-phases.md).

## What result would change the choice?

Assess [the advantage from ownership](can-ownership-pay-for-more-ownership.md) separately from the purchase of service. Use predictable demurrage where it fairly curbs persistent power to withhold coins or acquire more of the network at little risk after simpler changes. Include coins used only for staking, fees or collateral even with a balanced budget. Credit usable receipts against agreed work before setting fees. The comparisons that follow decide how to pay for outstanding costs.

For known members with enforceable contracts, start with subscriptions or purchased capacity if they provide affordable access. For an open service, compare a modest usage fee with the cost of rationing demand another way. Where a few large holders benefit from continuous availability while small transfers are priced out, a balance charge could be preferable. Compare a subscription from major beneficiaries, issuance and a mixture first. A continuing subsidy has to be funded under every option.

Protect payments in progress and set aside the cost of an [orderly withdrawal](../governance-and-exit/can-users-really-switch-providers.md). Do a calculation on historical balances before collecting anything. Test a uniform charge first so that the effect of a discount can be isolated. Add a single reduction only if it purchases measurable availability, useful lending or resilience more cheaply than paying directly and leaves no persistent low-risk gain from ownership across the combined positions. Compare operating costs, completion rates for small transfers, spreads, withdrawals and effective control after procurement. For a question about take-up, use [a bounded trial](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md) if people can decline and operators can be paid throughout a reversal. The arithmetic rules out a guarantee of dispersion. It leaves the comparative behaviour of these designs open.
