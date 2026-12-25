---
description: "Compare fixed, shrinking, growing and elastic supplies and calculate what each can change for holders, borrowers and operators."
---

# Can changing supply stabilise the price?

A fee of 0.1 coin doubles from 10p to 20p when the price rises from £1 to £2. A fee fixed at 10p instead falls from 0.1 to 0.05 coin. The first rule leaves the user exposed to the price. The second requires a way to determine a rate and decide who bears the loss if it changes during payment.

Start with the promise that needs protection. A reliable price for a transfer, stable purchasing power for a household, predictable units for a lender and a dependable operating budget call for different measures. Changing the number of coins may help one and harm another.

Even if the coin buys the same basket every year, one family can use [rewards from other users' fees](../choosing-a-network/can-ownership-pay-for-more-ownership.md) to increase its share. Conversely, issuing the same percentage to every holder can change the number of coins while leaving shares unchanged. Decide separately how to protect purchasing power, prevent ownership from financing more ownership and [pay for the work](../choosing-a-network/who-pays-and-who-gains-control.md).

## Supply and circulation

Count separately the units outstanding, the amounts available for transfer and the quantities someone will actually buy or sell by a given deadline. A locked bond may count towards supply. An unspent wallet may be accessible. Neither guarantees a quote for the 100 coins a customer needs today.

Suppose every coin is split into 100 units and all fees, balances, bids and debts are multiplied by 100. A holder has 100 times as many units and each unit buys a hundredth as much at the converted prices. The holder's share and spending power stay the same. Allowing payments as small as one new unit helps when the old minimum was too large. It does little for a client the only dealer will not serve.

## Price and purchasing power

To isolate the arithmetic, suppose all outstanding coins are valued at the last quoted price. One million coins at £1 have an aggregate quoted value of £1 million. That figure is the supply multiplied by the price. It is neither a reserve nor the amount everyone could realise by selling. The following hypothetical values are assumptions about the price buyers and sellers reach under different conditions.

| Outstanding coins | At £800,000 aggregate value | At £1 million | At £1.2 million |
| --- | ---: | ---: | ---: |
| 800,000 | £1.00 | £1.25 | £1.50 |
| 1,000,000 | £0.80 | £1.00 | £1.20 |
| 1,200,000 | about £0.67 | about £0.83 | £1.00 |

Divide the column heading by the number of coins. The same £1 price appears after contraction, no change or expansion. A change of supply can itself change confidence, demand and the price. The table cannot predict how. Even a steady pound price buys fewer hours of maintenance if wages rise.

## Why price stability matters

A mill must repay 1,000 coins in a year. Buying them costs £1,200 at a final price of £1.20 against £800 at 80p. The burden rises if flour prices and sales remain unchanged. A mill earning coins under a fixed contract has a different exposure. The lender's gain from an appreciating coin depends on actually collecting the debt.

A bakery can price loaves and agree wages in local money while a wallet pays the network in its own coin. This limits the cost of volatility to the balances and intervals for which someone holds that coin. It can leave dealers and operators carrying substantial risk. Price guarantees have a cost even when hidden in a conversion margin.

## Demurrage and supply policy

Demurrage is a recurring charge on balances. Its effect on the supply depends on where the coins go. Take a million coins, a holder with 100,000 and a treasury starting empty. Apply one rule at a time on a single date. Assume no other trades, no other payments to this holder and an unchanged total quoted value of £1 million.

| Rule | Total coins afterwards | Holder's coins | Holder's share | Quoted value of holding |
| --- | ---: | ---: | ---: | ---: |
| Transfer 1% of every balance to the treasury | 1,000,000 | 99,000 | 9.9% | £99,000 |
| Destroy 1% of every balance | 990,000 | 99,000 | 10% | £100,000 |
| Issue 10,000 new coins to the treasury | 1,010,000 | 100,000 | about 9.901% | about £99,010 |

Destroying coins proportionately leaves every share intact. The treasury gets nothing. Transferring coins gives the treasury a claim on the stock. Issuing coins changes the denominator of each share. To make issuance match the first row's shares exactly, [issue about 10,101.01 coins](can-a-coin-keep-the-service-running.md#could-issuing-coins-do-the-same-job). A debt for a fixed number of coins can still have different consequences.

Now view the same rules from the treasury. Under the first rule it can spend 10,000 coins at £1. Under an exactly matched issue it can spend about 10,101.01 coins at 99p. Both buy £10,000 of work at the assumed prices. A borrower who set aside 1,000 coins for a bill of 1,000 coins is ten short after a deduction, but still has all 1,000 after issuance. If the contract instead adjusts the debt proportionally with the balance, the lender bears that reduction. Check [which agreements change](recommended-demurrage-implementation.md#how-lent-coins-are-charged) before treating the rules as interchangeable.

The rules also differ in how much control they leave. A charge that transfers coins does not fix the supply, so the network can still expand or contract it to keep prices steady. Using new coins to stop ownership compounding commits the supply to growing [at least as fast as the passive return](the-case-for-demurrage.md#would-issuing-coins-achieve-as-much), even when steady prices call for less. Introducing or raising a charge may itself reduce how many coins people want to hold. The network can respond by adjusting the supply in either direction.

## Contractionary supply

A rule can destroy a fixed amount, a fraction of each balance or part of each fee. A proportional deduction from everyone has a different distributional effect from collecting only from users of a busy service. [Ethereum's base fee](https://eips.ethereum.org/EIPS/eip-1559) illustrates the latter design. It removes a direct incentive for the producer of a block to raise its own receipts by inflating the base fee. The effect on total supply also depends on how many new coins are issued.

The strongest case for destroying a payment can therefore concern who would otherwise receive it. Compare that benefit with sending it to a separately governed budget, which removes the same incentive for operators [without increasing every holder's share](../choosing-a-network/can-ownership-pay-for-more-ownership.md#does-destroying-fees-remove-the-passive-gain). Publishing a steady reduction in supply can also make the number of units predictable. It cannot guarantee that holders willing to sell will be available, that borrowing will fall or that the price will rise.

A holder expecting appreciation may wait before selling. A borrower expecting a dearer repayment may ask for lower interest or use another unit. Expectations can already be reflected in the price at which the borrower obtains the coins. Unexpected changes and debts agreed before the policy are especially important.

## Fixed supply

A fixed total allows participants to verify supply without a continuing decision about how many coins to create or remove. Charges can fund operators by transferring existing balances. Each new user must obtain coins from an existing holder, earn them, borrow them or have somebody sponsor the transfer.

A constant total gives initial holders considerable influence when few offer to sell. Issuing more coins can bypass them, but so can changing a deposit requirement, allowing smaller payments or selling access in another unit. Check the cost of obtaining a usable quantity. A fixed figure can conceal a shrinking effective stock if people permanently lose access to their accounts.

Keeping supply fixed during [a trial of a holding charge](how-to-pilot-review-and-stop-a-holding-charge.md) helps identify the effect of that charge. This is a reason to hold one feature constant during a comparison. It gives no presumption that the initial owners are entitled to an indefinitely fixed stock or that a network already paying operators through issuance should discontinue it.

## Expansionary supply

Issuing coins can pay new operators when existing holders would refuse to supply them. It can also fund maintenance without a charge on every transaction or a deduction from a contract balance. A holding charge can pay for the same work from existing coins. New coins have a stronger case where people need more of them in use. If all newly issued coins go to existing holders simply in proportion to their balances, their relative holdings do not change and no extra work is required to earn the issue.

A small regular issue limits uncertainty about how many coins others will receive. Does it slow appreciation? Starting with a million coins at £1, suppose total quoted value rises to £1.2 million under either rule. With a fixed supply the price becomes £1.20. With a 10% expansion it becomes £1.2 million ÷ 1.1 million, about £1.09. That conclusion depends on holding total value constant across the two cases. If the extra coins fund a service that raises total value above £1.32 million, the second price exceeds £1.20. If confidence falls it may be lower than £1.

A schedule of 10,000 new coins per year increases a million by 1% in year one and 1.01 million by about 0.99% in year two. A 1% annual rule creates 10,000 and then 10,100. The difference grows over time. Either can be verified without a forecast. Neither promises enough purchasing power to meet the same invoice next year.

**Expansion and treasury income**

What matters to the operator is the price at the time of payment. A schedule issuing 10,000 coins covers a £10,000 annual bill only if each coin buys at least £1 of work on average. At 80p, costs unchanged, the shortfall is £2,000. Promising instead to issue enough to cover the bill requires 12,500 coins at 80p and more if the sale itself lowers the price. A cap on issuance limits dilution but reopens the question of who covers the gap.

A forecast that transfers will grow by 10% gives little reason to issue 10% more coins. The same user might rely on a wallet that replenishes its balance after every transaction. [Average inventories can shrink as traffic increases](stable-demand-incentives-and-network-effects/README.md#transaction-demand-is-short-term-demand).

**Paying a fixed price by destroying coins**

Some networks set a price in pounds or dollars and collect it by destroying coins. [Helium's credits](https://docs.helium.com/tokens/data-credit/), for example, have a fixed dollar price, come from destroying the network's coin and cannot be transferred once created. A network can then pay operators by issuing new coins on a separate schedule. This is known as **burn-and-mint equilibrium**.

Customers see a steady price. If the coins destroyed match those issued, the total supply stays level. If use falls below the issuing schedule, supply grows while demand weakens and operators' rewards may buy less. Decide in advance whether issuance falls too. The design also depends on a reliable source for the coin's price. If more coins are destroyed than issued, [holders gain without doing any work](../choosing-a-network/can-ownership-pay-for-more-ownership.md#does-destroying-fees-remove-the-passive-gain).

## Can holders direct issuance towards useful work?

Stellar once authorised new lumens at an annual rate of 1%. Account holders could nominate a recipient, with votes weighted by their balances. Eligible recipients needed support from at least 0.05% of the supply. The [Stellar Development Foundation's proposal to end issuance](https://stellar.org/blog/foundation-news/our-proposal-to-disable-inflation) explains why a vote intended to support development also encouraged holders to pool their votes and divide the proceeds among themselves.

[Coin Metrics traced the payments](https://coinmetrics.substack.com/p/coin-metrics-state-of-the-network-cd7) through the end of the scheme in October 2019. It attributed about 98% of payouts to the foundation, which controlled about 80% of the supply. Smaller holders had to reach the 0.05% threshold through a pool or receive nothing. A vote weighted by holdings returned nearly all of the new issue to the largest holder and left it with a slightly larger share than before. The authors concluded that this arguably worsened inequality. A count of direct recipients cannot tell us how much useful work the foundation or the pools financed later.

The same choice would arise if holders directed the proceeds of a fee or a holding charge. Compare a contract for a specified service, a budget for new applicants and an unrestricted distribution to holders. If the aim is maintenance, test delivery and the opportunity for another team to take over. A rule that pays people for their votes can keep existing owners in control of both the funds and the next vote.

## Elastic supply

An elastic policy changes supply in response to conditions. Cutting issuance from 10,000 to 5,000 new coins still expands the stock if nothing is destroyed. A promise to reduce the stock needs a way to take existing units out of use.

Start with one million coins at 80p. Consider two ways to try to return the price to £1. A reserve can offer to buy a returned coin for £1, giving an eligible holder a reason to buy below £1 while redemption remains credible. Alternatively a rule can remove 20% of each balance. That restores a £1 quote only if the total quoted value stays at £800,000 for the remaining 800,000 coins. Nobody has promised to pay £1.

**Who pays for contraction?**

* A treasury can cancel the coins it buys. A £100,000 reserve can buy 100,000 coins at £1. If 150,000 are offered, publish who gets paid, what the next 50,000 receive and whether the reserve was also promised for maintenance. A first-come rule favours those able to act fastest. An alternative is to buy two thirds of each offer at £1 and leave holders with the rest. Neither arrangement honours a promise of unrestricted redemption at £1.
* A rule could reduce every wallet by the same fraction. [Ampleforth's design](https://docs.ampleforth.org/learn/about-the-ampleforth-protocol) uses proportional changes to token balances in response to a price measured against an inflation-adjusted target. This illustrates a rule for a token. It supplies no guarantee that a different network coin would meet its target.
* A network could buy coins with future fee receipts or promise more coins later to those surrendering them now. Future fees may be lowest when demand collapses. An offer of more coins later relies on confidence in future buyers just when that confidence is in question.

If someone has 1,000 coins at 80p and ends up with 800 coins at £1, the quoted unit price has recovered and the holder still has £800. A fixed debt of 1,000 coins will now exceed that balance by 200. Contracts have to say whether nominal obligations, collateral and voting thresholds change with the units in wallets.

**Choosing a target**

A price target needs a response in the other direction too. If a new coin can be bought from the issuer for £1 and sold for £1.05, buyers have reason to supply more while their costs are below 5p. A queue or an issue limit can stop this. [The route to redemption and the route to new supply](../web3-networks/network-coins-and-tokens.md#stablecoins) can fail independently.

A single global rule cannot independently stabilise what a coin buys in every local economy. A price set against a basket of goods requires agreement on weights, revision dates and who supplies the observations. An operator paying for electricity may face costs quite different from those of the households included in the basket.

**Measuring demand**

| Proposed signal | Why it might help | How it can mislead |
| --- | --- | --- |
| Transfers | Shows the load the network serves | One firm can submit many small payments or combine many customers into one instruction |
| Number of wallets | Cheap to count where balances are public | One user can have many wallets and a custodian can hold coins for thousands |
| Market price | Directly observes a price a trader accepted | A thin market may move after a single order and several feeds may repeat that trade |
| Collateral, lending and stake | Shows longer commitments | A subsidy or a compulsory minimum can explain the same balance |
| Wider prices and production | Relates a coin to goods people buy | Reports can arrive late, use different methods and be revised |

Combining measures helps when their errors differ. A single exchange may underlie an advertised price, the valuation of collateral and estimates of turnover. Treating the three as independent votes gives it undue influence. Compare them with firm quotes and costs in the relevant locations. Test the effect of a missing source before allowing a calculation to alter balances.

**Governing a response**

Entrusting a committee or a vote of participants with the decision lets people ask whether a quoted price reflects a change in demand or a single unusual trade. It also gives those deciding a chance to favour their own interests.

Large holders may vote for policies that increase the value of their existing balances. Treasury beneficiaries may support expansion that provides more funding. Borrowers and lenders may favour different price outcomes.

A published rule trades some discretion for dependence on its inputs and timing. If a purchase briefly lifts the price and the supply expands only after the buyer leaves, the policy may worsen the next fall. Smoothing a price reduces sensitivity to a single trade at the cost of a slower response.

Specify limits per decision and per year, publish the input observations and calculations and set a default when data disagree or disappear. Run the calculation alongside actual service without changing balances. Check previous shocks and unusual quiet periods. A replay cannot show how people will trade once their actions affect the rule.

## Price stability versus protocol stability

Compare the cost of coin volatility with the cost of protecting the activity directly. A fixed-price service contract, an independent reserve, a wallet quote or a loan in another unit may remove the problem with less risk to existing holders. If users need reliable redemption, examine who stands behind that promise. Altering a supply rule alone cannot oblige an outside supplier to accept the coin.

## Reducing short-term volatility

A deep market can absorb a large sale with a smaller fall in price. It can do little about a lasting fall in what buyers think the service is worth. A lock on a dealer's capital helps only if the terms keep bids available. A lock that prevents dealers selling to customers can deepen a shortage and delay sales until many positions unlock together.

For example, a dealer offering £1 for 2,000 coins and 80p for the next 8,000 will pay only £8,400 for 10,000. A second buyer bidding £1 for 3,000 more would raise the proceeds to £9,000 if both offers remain firm and the remaining 5,000 sell at 80p. Try removing the largest buyer. Long commitments count for little if the quoted terms exclude the order that needs filling. [A pool with a large deposit](stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#token-exchange-liquidity) can also quote a different price for each successive sale.

## Demurrage and appreciation

With one annual charge of 2% and appreciation of 5%, 100 coins worth £1 each become 98 worth £1.05 each, or £102.90. At 3% and appreciation of 1%, they become 97 worth £1.01 each, or £97.97. To recover the initial £100 after a 3% deduction, the price has to rise by 100 ÷ 97 minus one, about 3.09%. These are pounds of quoted value. To judge real purchasing power, compare the cost of the goods the holder plans to buy.

A holder expecting appreciation can benefit from holding despite the charge. That alone does not establish a shortage of coin or wider concentration. Before increasing the rate, identify which transfers fail and [where the collected coins end up](can-a-coin-keep-the-service-running.md#who-ends-up-with-the-coins).

## Demurrage and inflation

A falling coin price can compound the loss. At a 3% charge and a 10% fall, 97 coins at 90p are worth £87.30. If the price instead stays at £1 while the cost of the holder's basket rises from £100 to £110, the 97 remaining coins buy about 88.18% of that basket. Report the price of the coin, changes in the quantity held and changes in living costs separately.

## When the coin itself is money

Suppose a year's purchases cost 1,000 coins today. A 5% annual charge leaves an untouched balance of 950. If productivity improvements bring the same purchases down to 970, those coins cover 950 ÷ 970, about 97.94% of the basket. If prices instead rise 3%, they cover 950 ÷ 1,030, about 92.23%. With prices down 5% they cover the full basket. Even then the owner has given up 50 units and a treasury can use them. The transfer of units and the change in real purchasing power answer different questions.

Prefer stable or gradually rising purchasing power per unit where the network can influence the money people use. Allow lower costs of production to reach buyers. Protect existing contracts and respond differently if prices fall because customers have lost income and orders disappear. Falling sales can leave a fixed debt harder to repay even as each unit buys more. Compare [what a lender earns](recommended-demurrage-implementation.md#how-lent-coins-are-charged) with the earnings available for repayment.

A fixed stock of a volatile fee coin can offer no such assurance. A token promising £1 must meet that promise even if sterling buys less. Where reliable local pricing matters more than a common monetary policy, let traders use a separate settlement asset. Test the choice against costs of conversion and dependence on its issuer.

Suppose weekly earnings fall from 100 coins to 90 as the week's usual shopping falls from 80 to 72. The wage still buys the same amount of shopping. But a fixed weekly debt payment of 20 leaves only 70. A household that could meet both bills is now two coins short. Before acting on a price index, find out whose income has changed, how much of their spending is fixed and which promises can be renegotiated.

## Selecting a starting policy

Decide how many coins there should be separately from what owners should pay for keeping them. Where ownership would otherwise compound, [use a holding charge](the-case-for-demurrage.md) and [allow for any growth in supply](recommended-demurrage-implementation.md#set-the-rate-and-the-fees-together) when setting its rate.

For a new processing or security coin with a funded service and no evidence of a shortage, start by comparing a fixed total with a published issuance schedule that pays for the same work. Prefer the fixed total where direct fees, contracted payments or a holding charge work well and new issuance would mainly create discretionary patronage. Prefer scheduled issuance where people need more coins in use or where it opens entry to independent suppliers that those sources cannot pay. Its cost to existing holders should be acceptable and comparisons with simpler funding should support it.

Consider elastic supply only after documenting a persistent failure, the target, who will bear contraction and why less intrusive protection cannot meet the need. Set a review date and a way to stop further changes without repudiating obligations already due. Revisit the choice as [launch funding runs out or use declines](network-development-phases.md).
