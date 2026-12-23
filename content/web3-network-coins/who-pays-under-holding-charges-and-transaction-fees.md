---
description: "Compare what households, traders, operators and large holders pay when the same network raises £10,000 in different ways."
---

# Who pays under holding charges and transaction fees?

Switching from a fee per transfer to a charge on balances can cut a frequent user's bill from £20 to 20p and raise a bakery's from £5 to £20. The bakery has to keep enough for Friday's wages. The frequent user tops up just before paying.

Those are the network's direct bills. If a dealer keeps coins ready for the frequent user and recovers the cost on each sale, the user's saving shrinks. To find out who benefits, follow what people pay through intermediaries as well as what the network collects directly.

## Can a holder gain while paying the largest bill?

A holder with 10,000 coins pays 300 at a reduced rate of 3%. A bakery with 1,000 pays only 50 at 5%. Suppose fees from other users pay the first holder 400 after costs, with immediate withdrawal guaranteed and negligible remaining risk. The holder can reinvest 100. The bakery needs another 50 to keep its wage reserve intact. The largest bill and the largest burden can fall on different people.

At the full rate the holder would pay 500. [Who gets the next 100 coins of treasury spending](../choosing-a-network/can-ownership-pay-for-more-ownership.md#who-receives-the-charge) now matters as much as the amount collected. Keep the comparison of direct bills below separate from the test of what each owner keeps.

## Three ways to raise the same amount

Suppose a network costs £10,000 a year to operate. It handles 100,000 transfers. Across all accounts the average total subject to a holding charge is one million coins. One coin buys £1. Start with simple charges on time-weighted balances, no collection costs and no change in behaviour. Count only receipts the operators can spend. These are hypothetical figures.

| Tariff | Annual calculation | Coins collected |
| --- | --- | ---: |
| Usage fees | 100,000 transfers × 0.10 coin | 10,000 |
| Holding charge | 1,000,000 coins × 1% | 10,000 |
| Mixed funding | 100,000 × 0.05 coin + 1,000,000 coins × 0.5% | 10,000 |

The holding charge, also called demurrage, depends on both quantity and duration. Holding 200 coins for half the year costs the same as holding 100 coins for a year. If a deduction reduces the balance on which later charges accrue, use the [actual schedule](demurrage-implementation-approaches.md#when-is-the-charge-due). If a treasury keeps coins and charges itself, exclude those internal transfers from its income.

## Who pays?

Take three users of this network. Each fee is charged to the sender. The table shows annual payments in coins before anyone changes their behaviour.

| User | Average coins held | Transfers | Fees | Holding charge | Mixed |
| --- | ---: | ---: | ---: | ---: | ---: |
| Occasional user | 100 | 2 | 0.20 | 1 | 0.60 |
| Frequent user | 20 | 200 | 20 | 0.20 | 10.10 |
| Bakery | 2,000 | 50 | 5 | 20 | 12.50 |

Multiply the number of transfers by 0.10 to get the fee bill. Divide the average balance by 100 for the holding charge. The mixed bill is the mean of the two. All three tariffs give the same bill when 0.10 × transfers equals 0.01 × average balance. That is ten coins of average balance for every transfer made during the year.

For 50 transfers the dividing line is 500 coins. If the bakery cuts its balance to 400 coins, the holding charge falls to four. It saves one coin against fees. One late payroll costing more than £1 would wipe out the saving against keeping the original reserve and paying fees.

Suppose a dealer now holds the 1,600 coins the bakery released. At 1% the dealer pays 16 coins. If the bakery pays the dealer's full cost in conversion charges, the bakery's bill is back to 20. A dealer serving shops whose payroll dates differ may keep a smaller reserve for each. Find who holds the remaining coins and what they pay. With a fixed stock and a uniform charge, someone still bears that bill.

## What if businesses subscribe?

A subscription can also cut the cost of each transfer. Collect £50 each from 100 businesses that reserve capacity, plus 5p per transfer. That raises £5,000 + £5,000 at the same volume. If the bakery must subscribe and pays for its 50 transfers, its bill is £52.50. If a cooperative subscribes instead and shares the fixed cost equally among 20 bakeries, each pays £2.50 plus £2.50 in fees. For the same network budget the cooperative must take one of the 100 subscriptions, with 99 others still sold. Check how much capacity it receives and whether it can refuse to admit a rival.

If subscribing is optional, a business switching from 10p per transfer saves 5p each time. It needs 1,000 transfers to recover the £50, unless the reservation itself has value. At 100,000 transfers there is only enough activity for 100 businesses to reach that threshold if each makes exactly 1,000 and nobody else makes any. At unequal volumes, selling all 100 subscriptions needs some further reason to join.

If customers can use a subscribing business without joining, the frequent user's direct fee is £10 and the occasional user's is 10p. Part of the subscription may return in the price of bread. If one provider pays £50, serves 1,000 identical orders and recovers the whole amount equally, it adds another 5p per order. Count that payment once across provider and customer. A shop with many competitors may absorb part of the cost in its margin instead. Check prices, wages and conversion terms before deciding who ultimately pays.

A network can vary the subscription by the size of the business it serves. In its [2023 tariff decision](https://www.bankofengland.co.uk/paper/2023/rtgs-chaps-tariff-consultation-response), the Bank of England aimed to recover half the cost of CHAPS through a participation fee based on the value each direct participant had sent over an earlier 12-month period. The other half would come from a charge per payment. Using past business lets each participant know the fixed bill in advance. It can leave a shrinking business paying for last year's scale. CHAPS has identifiable participants. An open network would also have to decide how to charge a newcomer or a firm moving transfers to a new account.

The [European Central Bank's July 2026 pricing guide](https://www.ecb.europa.eu/paym/target/coco/shared/docs/ecb.pricingcoco_target_2026_v3.0.en.pdf) gives a bank with one settlement account a choice. Under the payment order fees in section 3.2, option A costs €400 a month plus 80 cents per order. Option B costs €5,000 plus 60 cents for each of the first 10,000 orders, then 50 cents for each of the next 25,000.

* At 10,000 orders, A costs €8,400 and B costs €11,000.
* At 20,000 orders, A costs €16,400 and B costs €5,000 + €6,000 + €5,000 = €16,000.

If the two banks can each choose a plan, together they pay €24,400 for these orders. Applying A to both would have yielded €24,800 and applying B to both €27,000. The published schedule lets us calculate the incentives. Estimating actual revenue requires the distribution of orders across accounts and the applicable billing groups.

## Follow Alice's money through Bob's bakery

Suppose Alice has 1,000 network coins. Bob wants a one-year loan to buy an oven. Use a **separate example** with a 5% annual charge, a coin worth £1 throughout, simple rates and no transfer fees.

* **Keep an emergency reserve in the charged account.** Alice pays 50 coins to the treasury and can still draw on 950 at year end.
* **Lend for the oven.** Bob agrees to repay 970 coins. That is 20 more than Alice would have left by holding. It comes at the cost of losing access for a year and taking repayment risk. If she recovers only 900 on an unsecured loan, she loses 50 against holding.
* **Keep the same coins outside a voluntary scheme.** An ordinary uncharged account leaves Alice 1,000 coins with no need to find a borrower or trade. Any benefits she would lose by leaving need to outweigh the 30 coins forgone by lending plus its risks.
* **Switch to another asset.** Alice can exchange the coins. She bears conversion and price risks. A buyer now holds the coins. The network still collects the same amount if the buyer pays the same rate for the same time.

When Bob pays the oven maker, the charge follows the coins. If the coins stay in chargeable accounts for the full year at 5%, the treasury collects 50 from [those who actually hold them](recommended-demurrage-implementation.md#how-lent-coins-are-charged). Reducing Alice's claim by 30 transfers no coins to the treasury.

Now suppose Bob already has another 1,000 coins to pledge. If they independently qualify for a 3% rate, the treasury collects 30 on that collateral, leaving 970 to cover the debt. After settling the loan from the pledge, Bob has the oven and no coins. Spending his own coins on the oven would have left him in the same position. A pledge that preserves a valuable right might justify the extra steps. A baker without those coins needs someone willing to bear credit risk. See [single-asset lending](stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#single-asset-lending-and-borrowing).

## When assumptions change

Return to the £10,000 budget. Give half the balances a reduction to one fifth of their ordinary rate. At 1% the network collects 500,000 × 1% + 500,000 × 0.2% = 6,000 coins. A full exemption for that half would leave just 5,000. A move to a different wallet on identical terms changes neither figure.

The following table gives receipts in pounds. The first three tariffs collect all payments in coins. The subscription alternative fixes both prices in pounds and retains all 100 subscribers.

| One year | Fees | Holding charge | Mixed | Subscriptions and fees |
| --- | ---: | ---: | ---: | ---: |
| Starting figures | £10,000 | £10,000 | £10,000 | £10,000 |
| Transfers halve | £5,000 | £10,000 | £7,500 | £7,500 |
| Half the coins qualify for the reduction | £10,000 | £6,000 | £8,000 | £10,000 |
| Both changes | £5,000 | £6,000 | £5,500 | £7,500 |
| Both changes and the coin falls to 50p | £2,500 | £3,000 | £2,750 | £7,500 |

In the final row a mixed tariff collects 2,500 coins from transfers and 3,000 from balances. Multiply their sum by £0.50. The subscription alternative collects £5,000 in subscriptions and £2,500 from transfers. If 50 subscribers leave, it loses another £2,500.

How much of the advantage comes from choosing pounds? At 50,000 transfers a fee fixed at 10p would still raise £5,000. Fixing just the mixed tariff's fee at 5p brings in £2,500 plus £1,500 from balances, or £4,000. If subscriptions and fees were both fixed in coins instead, their combined 7,500 coins would buy £3,750. These comparisons assume immediate payment at the stated rate. At 50p per coin a user needs twice as many coins to pay a fee fixed in pounds. [Test the price available when operators sell](../choosing-a-network/who-pays-and-who-gains-control.md#who-bears-a-fall-in-price).

## Explore other rates and ownership outcomes

The first spreadsheet below uses US dollars. Its opening example assumes 1,000 nodes, each a computer running the network software, at 1,000 dollars per node per year. To raise one million dollars at two cents per transaction requires 50 million transactions, or ten per user for five million users. With ten million chargeable coins at 100 dollars each, a 0.1% charge would meet the same bill if the whole stock qualified and sales realised the quoted price.

For the smaller network above, multiply one million chargeable coins by the rate and by the realised price per coin. At £1, 0.1% raises £1,000 and 1% raises £10,000 before discounts or costs. To cover £10,000 using the 0.1% charge, add 9p per transfer at 100,000 transfers. No rate here estimates what holders would accept.

[Open the comparison spreadsheet](https://docs.google.com/spreadsheets/d/18uxCbSpag4xotIpxdNlbZk4fKwn_1rIwg65Pod3__xs/edit?gid=0#gid=0)

The second spreadsheet explores returns and appreciation. Distinguish the number of coins, their purchasing power and the owner's share of the stock. In the second sheet's low scenario, start with one million coins at one US dollar each. The 0.5% deduction takes 5,000 coins. A 0.1% return on the remaining 995,000 adds 995. That leaves 995,995 coins and costs 4,005 dollars to restore the original balance at that price. Without a top-up, multiply again by 0.995 × 1.001 to reach about 992,006 coins after year two. At 1.01 dollars each, those coins are worth about 1,001,926 dollars. The owner has fewer coins and more dollars of quoted value. Finding the change in ownership share also requires the total supply in each year.

For a separate calculation, let a holder start with 1,000 coins, earn 4% in coins from another holder and then pay 5% on the whole balance. The result is 1,000 × 1.04 × 0.95 = 988 coins. If both percentages apply only to the opening balance, the result is 990. State the order and the base.

[Open the comparison spreadsheet](https://docs.google.com/spreadsheets/d/1M6G4NXRzf_ECmqUrcjCrB5RITkoSHTgsB55l8L3w6ZY/edit?usp=sharing)

At £1.10 a coin the 988 are worth £1,086.80. Against a fixed stock of one million the owner's share falls from 0.1% to 0.0988%, despite gaining value in pounds. If the return comes from new issuance, include the new units in the denominator. If the owner also earns a treasury contract, include its receipts and the costs of doing the work.

A holder paying 5% on 1,000 coins with no other earnings needs to buy back 50 coins to restore the balance. At £1.10 this costs £55, or 5% of what the original 1,000 would be worth at the **new** price. A large holder may be better placed to finance that purchase. [Follow the owner of 40% of a network](../choosing-a-network/who-pays-and-who-gains-control.md#who-ends-up-with-the-coins) to see how the same procurement decision can reverse the intended effect of the charge.
