---
description: "Which exchange, lending and collateral arrangements could justify a lower charge and how to measure the additional service."
---

# Which liquidity incentives work?

Suppose an operator needs to sell 1,000 network coins every Friday to pay wages. A trading pool, a stock of assets users can exchange at prices set by a rule, advertises 20,000 coins. Can it deliver a better price for those sales, week after week, than a dealer paid directly to quote? What changes when the largest provider withdraws?

A discount on a recurring holding charge, or demurrage, gives up income in return for a service. Start with [the case for collecting the charge at all](../who-pays-under-holding-charges-and-transaction-fees.md). For an agreed charge, compare the uniform rate, a targeted reduction and direct payment for the same improvement.

## Financial liquidity objectives

A user needs an affordable, timely exchange. An operator may need a reliable buyer for a much larger amount. A lender needs a claim that can be collected when due. A commitment that helps one can harm another. Measure both directions of exchange, actual loan terms, time to withdraw, losses in stressed conditions and how many providers decide who can participate.

Count the additional capacity available at the specified price and time. A nominal deposit may already have been there, may only be available at an unusable price or may represent a claim on another deposit counted elsewhere. A long commitment is valuable where it keeps offers open through a difficult period. A long prohibition on using the asset can have the opposite effect.

## Network coin charge reductions

For illustration take a 5% annual rate and a reduced 2% rate on 20,000 actual coins held in a qualifying market throughout the year. With one collection date and £1 per coin, receipts fall from £1,000 to £400. The £600 difference is the cost of the concession to the budget. Participants might also earn fees, bear operational risks and lose money on the other asset.

That calculation assumes all 20,000 coins would otherwise have paid the full rate. In a voluntary scheme, if only 15,000 would have stayed, receipts instead fall from £750 to £400. The £350 difference could beat a £400 contract for the same result. A movement of coins between tariffs can leave the total available to trade unchanged. [Check both participation and the budget](../recommended-demurrage-implementation.md#base-and-reduced-rates).

Return to full participation. Suppose 900 out of 1,000 weekly orders already go through at the required price and time. A £400 annual contract with a dealer and the £600 discount would each bring completions to 960. If those extra orders are worth 15p each, the gain over 50 weeks is 60 × 50 × £0.15 = £450. Pay the dealer. If each is worth 10p, the gain falls to £300 and neither offer pays for itself. This treats the subsidy as a cost to the programme and the additional trades as its objective. To judge the net gain to society, count what dealers actually give up to provide the service and what other work the budget could have bought.

Now suppose the dealer can reach only 930. Keep all other assumptions the same. Deduct the cost of each option from the value of the orders it saves.

| Option | Extra orders per year | Net gain at 15p each | At 20p | At 25p |
| --- | ---: | ---: | ---: | ---: |
| Keep the uniform charge | 0 | £0 | £0 | £0 |
| Pay the dealer | 30 × 50 = 1,500 | −£175 | −£100 | −£25 |
| Give the discount | 60 × 50 = 3,000 | −£150 | £0 | £150 |

The last 1,500 orders cost only £200 more than the dealer's offer, about 13.3p each. Yet at 15p the discount still loses £150 against keeping the uniform charge. The discount breaks even at £600 ÷ 3,000 = 20p. It wins at 25p. If the second set of orders could be filled by another dealer, seek a quote from that dealer too.

This calculation values each pound of forgone receipts at a pound of other services lost. The discount is also a saving to the provider. A £600 hole in the budget does not mean £600 of equipment or labour has been used. When assessing the wider gain, examine what would have been bought with the money, what it costs suppliers to fill the orders and who ends up better or worse off.

These are hypothetical orders of equal value with unchanged coin prices, monitoring costs and service elsewhere. Compare similar customers with and without the subsidy. Include missed orders, any deterioration in other markets and what remains [after the subsidy ends](README.md#network-effects). A discount on all existing supply may be an expensive way to pay for a small increase. Its advantage is that any qualifying newcomer can earn it, even where a single dealer would otherwise control an exclusive contract. Compare a standing offer open to all dealers before paying for that advantage.

## Token exchange liquidity

With ten tokens, direct markets for every pair require 10 × 9 ÷ 2 = 45 markets. Pairing each with one additional network coin takes ten. A widely accepted external asset could serve the same purpose. For a popular pair the direct route can still be best.

Suppose one unit of token A is worth one unit of token B before costs. A direct trade costing 0.6% leaves 99.4 B for 100 A. Two trades via the coin at 0.2% each leave 100 × 0.998 × 0.998 = 99.6004 B, assuming both execute at those terms. If the second costs 0.5%, the result falls to 99.301 B. Also count any additional processing fees and the risk of holding the intermediate coin when the second trade cannot complete.

**How much can the operator actually sell?**

Suppose the pool on Friday holds 20,000 coins and 20,000 tokens each redeemable for £1. Use a simplified version of [Uniswap's constant product rule](https://developers.uniswap.org/docs/get-started/concepts/how-uniswap-works). Ignore fees and assume immediate redemption. After a trade the two balances must still multiply to 400 million. The starting price for a very small sale is close to £1.

* The operator adds 1,000 coins. The pool now needs 400 million ÷ 21,000, about 19,047.62 tokens. The operator receives the difference, worth £952.38.
* If nobody trades in between, the next 1,000 coins leave 400 million ÷ 22,000, about 18,181.82 tokens. That sale brings in just £865.80.
* If the largest provider instead removes half of both reserves **before the first sale**, the new product is 100 million. The first 1,000 coins now fetch 10,000 − 100 million ÷ 11,000, or £909.09.

For a £950 wage bill the first sale just covers the cost before fees. A dealer ready to pay 96p for each of the 1,000 coins every Friday would pay £960 each time. Compare the cost of that commitment with the subsidy needed to sustain equivalent offers in the pool. If other buyers replenish the pool between sales, its price can recover. Those buyers need both a reason to return and a route to the market.

**Token exchange network effects**

A deeper market can attract users whose fees pay providers to keep it deep. A rival can copy the software before it can persuade dealers and customers to move together. The [evidence from subsidised pools](README.md#network-effects) is mixed.

Wider participation in trading can coexist with concentrated provision of liquidity. [Aquilina and colleagues, figure 7](https://www.bis.org/publications/working-paper-1227-decentralised-dealers-examining-liquidity-provision-decentralised-exchanges.pdf) report that about 7% of the providers in their Uniswap v3 analysis accounted for roughly 80% of deposited value and fees. The researchers inferred sophistication partly from capital and activity associated with addresses. This is evidence of concentration in the sample through 2023. It does not count independent beneficial owners or measure the effect of a demurrage discount.

A large provider can supply an excellent price in normal times. Test how quickly others can replace its capacity. Paying a percentage of balances can make the largest existing provider the largest beneficiary even when its competitors supply more additional service.

**Risks of token exchange incentives**

In a two-asset pool, traders taking out the network coin leave the provider with more of the paired token. If that token fails, the provider may be left with a balance that has little value. [Uniswap's explanation of concentrated liquidity](https://developers.uniswap.org/docs/get-started/concepts/liquidity-providers/concentrated-liquidity) describes how an entire position can end up in one asset and stop supplying active liquidity outside the chosen price range.

Count offers that ordinary users can actually take. A provider can pair coins with a token it controls and generate apparent demand through related wallets. Extra fees for every trade would make this more costly but also discourage honest customers. Check independent demand, price ranges and completed orders. Publish the uncertainty when common ownership cannot be established.

## Single-asset lending and borrowing

A single-asset loan here means a loan of network coins secured by network coins. A lender gives up spendable coins and receives a claim on the borrower. The borrower pledges a separate balance. Under the [proposed charging terms](../recommended-demurrage-implementation.md#how-lent-coins-are-charged), actual coins are charged wherever they are held. A reduction in the contractual amount due changes the lender's claim and the borrower's debt equally. It sends nothing to the treasury.

**Why borrow against your own coins?**

Alice lends Bob 1,000 coins for an oven. At a 5% annual charge Alice would have kept 950 coins by holding them. Suppose the agreement reduces the amount owed by 3% over one year. Alice receives 970 if Bob repays in full, 20 more than holding. Any cost or loss above 20 eliminates this advantage. The 1,000 now held by the oven seller incur the seller's applicable charge. In a voluntary trial Alice could instead keep 1,000 in an ordinary account. Lending for 970 then costs her 30 coins even before waiting and risk. The oven seller can also choose an uncharged account. [Follow the coins and the claim separately](../recommended-demurrage-implementation.md#how-lent-coins-are-charged).

Assume Bob's own 1,000 pledged coins separately qualify for a 3% rate and the creditor can take the remaining 970 on the due date. That just covers the debt. Bob has an oven, no coins and no debt. Spending his own 1,000 would give him the same result without a loan. The comparison changes if the coins are already committed until a date he cannot alter and the original terms allow a pledge. A valuable right preserved by the loan can also justify its costs. A discount available solely because Bob borrowed is a subsidy to the arrangement.

For example, if Bob has 1,000 committed coins and borrows 900, the collateral after the same deduction is 970 and the debt is 873. The margin is 970 − 873 = 97 coins. Direct spending, if possible, would leave 100, also falling to 97 after the same 3% charge. The margin protects Alice only if she can reach the pledged coins when payment falls due. Someone with no coins to pledge still needs a lender prepared to bear risk or accept another guarantee.

**When must the pledge cover the whole loan?**

For an automatic loan whose only protection is the pledge, require enough recoverable coins to cover the debt throughout. A price change alone affects both sides in the same unit. Interest, different charges and penalties on the collateral can still open a gap. In the first case a 5% collateral charge would leave 950 against 970 due. Require a larger pledge or different loan terms at the outset. A lender willing to rely on future earnings could instead accept an enforceable guarantee, investigate Bob's trading history or make an unsecured loan. These alternatives can reach someone unable to pledge the full amount. They transfer the cost of assessment and the risk of non-payment to someone able and willing to bear them.

A promise to close a position early is useful only if the coins can be recovered then. Staked collateral might be subject to a prior penalty or withdrawal delay. Establish the order of claims and the time needed to enforce them. A small margin may be inadequate if a second obligation can consume most of the position overnight.

**Using a lending position as collateral**

If Alice pledges her loan claim to a landlord who needs money in six months, repayment in a year may be too late. The landlord has to accept the loan's delay and collection risk, obtain a guarantee or advance less against it. Bob cannot pledge the same 970 to a second creditor with equal priority and give both full cover. A new receipt for an existing claim does not create new underlying coins.

**Complementing token exchange liquidity**

A holder can lend the coin without taking a position in a second token. The lender accepts collection and withdrawal risk instead. A dealer willing to sell a small amount or a wallet willing to sponsor fees can reach a first-time user who has nothing to pledge.

There is no reason to assume that both services deserve the same discount. A larger reduction for exchange may draw balances into markets for artificial tokens. A larger reduction for lending can draw them into unused loan offers. Let providers bid for a defined service. Losing one useful quote in a thin market could matter more than gaining another thousand coins of lending capacity.

**Recursive lending**

Imagine the same 1,000 coins are lent back to a related party and offered again. After nine cycles the records could show 10,000 offered and 9,000 borrowed. This assumes the rules permit each new claim to support the next loan. A requirement for separate unencumbered collateral can prevent that sequence.

If every loan and matching debt falls by the same amount, the gains and losses on the internal claims cancel. The last 1,000 real coins waiting to be lent still pay the base rate. Paying for gross loans or the share of offers borrowed would instead reward the appearance of demand.

There is a second test. Suppose a related party already has a separate 1,000 coins and automatically qualifies for a 3% collateral rate by taking the loan. That real balance loses 30 instead of 50. The group saves 20 even if every internal loan and debt cancels exactly. Require independent evidence of extra service for the collateral reduction, including any [additional discount for locking](../recommended-demurrage-implementation.md#qualification-rules). If that cannot be established, withhold the discount.

**Liquidity positions as collateral**

A trading position may contain fewer coins than expected as prices move. A creditor selling the paired asset into the same shallow market may receive very little. A conservative valuation must account for the quantity recoverable after other claims, selling costs and the time required to withdraw. An app can choose to accept the risk. Treating such a position like a plain coin deposit would remove the protection that made a single-asset loan relatively simple.

## Multi-asset lending and borrowing

A borrower can pledge one asset and borrow another. For example, Bob could keep his exposure to the network coin while borrowing tokens redeemable in pounds to pay for the oven. If the coin falls in value his debt in pounds is unchanged. A lender relying on automatic recovery needs a way to value the pledge and sell it before the proceeds fall short. Such a sale to repay debt is called liquidation.

[Aave's borrowing rules](https://aave.com/help/borrowing/liquidations) provide one example of a threshold based on the value of pledged assets relative to debt. Suppose a contract triggers liquidation below a ratio of one after counting 80% of the collateral value. With £1,000 of collateral and £700 of debt, the ratio is £800 ÷ £700, about 1.14. At £850 of collateral it falls to £680 ÷ £700, about 0.97. The threshold is crossed while the gross value still exceeds the debt. A sufficiently abrupt price fall or delayed sale can exhaust the margin.

A feed reporting prices too low can force unnecessary sales. One reporting too high a price can delay a necessary sale. These costs belong in a comparison with a service that accepts collateral in the same unit. A need for cross-asset loans can justify a specialist provider without making its valuation method a dependency of the whole network.

## Borrowing against staked coins

A person who commits coins through a staking service can receive a transferable claim on them. Pledging the claim to borrow more coins and staking those too increases exposure with borrowed funds. This is leverage. A loan denominated in coins might look safe against a claim on the same number of coins. A buyer may pay less for the claim if redemption takes weeks or the underlying stake can suffer a penalty.

Suppose the borrower stakes 100 coins of their own and 200 borrowed coins, receiving one claim per coin. Before interest and rewards, a sale of all 300 claims at one coin each leaves 100 after repayment. At 90% of that price, the claims realise 270, leaving only 70. A 10% fall in the price of the claim **relative to the coin** takes 30% of the borrower's starting equity. A fall in the pound price of both assets in step would leave the margin in coins unchanged.

[Xiong and colleagues](https://arxiv.org/pdf/2401.08610) identified 442 leveraged positions involving stETH, a claim on ether staked through Lido, from December 2020 to August 2023. The authors estimated that about 82% of the 289 positions in their return calculation beat ordinary staking on Lido. That calculation covers addresses that had repaid and withdrawn their collateral. The proportion among the other 153 positions is unknown. The paper's extreme losses under forced selling were simulations.

What happens outside the loan? [Lehar and Parlour](https://www.bis.org/publications/working-paper-1062-systemic-fragility-decentralised-markets.pdf) traced sales following liquidations on Compound and Aave. They observed price falls across exchanges over short intervals. By contrast, [Chiu and Danisman, section 5.5](https://www.bankofcanada.ca/wp-content/uploads/2026/04/sap2026-13.pdf) examined the ten largest waves of liquidations in their Aave V3 sample. Against wider market movements they found no statistically clear persistent effect of liquidation size on prices over the following 20 days. A trader forced to sell in minutes can still suffer a large loss even if the price recovers that day.

Before rewarding a deposit, trace what happens if the collateral must be sold while the operator needs to sell its weekly receipts. If both rely on the same buyers, subsidising one market can make the other less dependable. Determine separately [who directs the stake](../responsibilities-goals-and-constraints.md#can-borrowing-change-who-benefits). A right to receive the proceeds can leave control of the validator unchanged.

## Stablecoin collateral

A borrower can lock coins and issue a token intended to trade at a stable value. Others may benefit if they can reliably spend or redeem it. The borrower can also keep all the tokens and claim a discount for supporting a currency nobody else uses.

Check [what supports the target price](../../web3-networks/network-coins-and-tokens.md#stablecoins), who sets the terms, how collateral is valued and sold, who can redeem and whether unrelated customers benefit. Having the network certify each issuer can give incumbents power over new entrants. A currency with paying customers may be viable without any discount.

## Collateralised debt positions

A contract can issue other forms of credit against a locked deposit. A stablecoin is one application of this more general arrangement. A token spendable only with a particular supplier could finance a real purchase without ever changing hands again. Count the delivery this makes possible, the risk the supplier accepts and the access lost while the coins are locked. The existence of a debt alone is weak evidence of a public benefit.

## Derivatives

Suppose the operator agrees today to deliver 1,000 coins on Friday in exchange for £960 payable on delivery. The price is settled but the operator still has to deliver if the expected coins never arrive. Alternatively it could pay £15 for the right to sell at that price, a put option. If the price falls, exercising that right leaves £945 after the premium, £5 short of the wage bill. If a better offer appears, the operator can take it.

An exchange may offer futures for standard amounts and dates. A contract that differs from the operator's actual sale leaves some price risk. A rising price can also force a seller to [deposit extra funds to cover losses on the contract](https://www.cftc.gov/LearnAndProtect/AdvisoriesAndArticles/economicpurpose.html) before receiving the more valuable coins. Compare an operating contract priced directly in pounds before subsidising either arrangement.

## Synthetic assets

A contract can use the price of a commodity or a share to determine a payment without delivering the commodity or share. A failure of the price source or an inadequate pledge can leave the recipient short. The application might make a useful hedge available to a supplier. Compare what users will pay for that protection with the cost of any discount to others who cannot use the pledged coins.

## Concentrating financial incentives

Focusing on a few functions can avoid dividing the same liquidity between many markets. Selecting one permanent provider creates the opposite risk. A single provider can set terms and control access to the discount. Recognise a service other providers can also offer, publish how to challenge a refusal and compare the cost of verifying eligibility against buying the service outright.

## Implementation considerations

**Qualification rules**

Specify the maximum price for a named quantity, acceptable delay, hours of availability and what happens when a provider refuses an order. For lending, add eligible borrowers, repayment terms, the order of claims and losses after default. Check orders at independently chosen times. Publish refusals and the limits of what can be established about common control without exposing customers' identities.

**Lock-up periods**

Longer commitments only merit a larger reduction if the service remains usable during the extra period. Test withdrawal of the largest provider after commitments expire together. Staggered renewals and a reserve can be cheaper than paying every holder to commit for longer.

**Protocol neutrality**

Let providers meet the same test through different applications. Check the cost of verifying eligibility, resolving disputes and replacing a service that fails. If independent use is too costly to establish, compare a contract for specific orders or standby capacity.

**Predictability and review**

Publish the discount and its end date before taking commitments. Switching rules frequently may move balances between markets faster than customers can adapt. Report executable orders by size, price and provider, refused applications, withdrawals, loan losses and reliance on common suppliers. Compare these results with the period after the concession expires.

## Which service is worth supporting?

For users unable to acquire the coin, start with firm exchange quotes, small minimum trades or sponsored fees. For a borrower with an existing pledge, a carefully secured same-coin loan may preserve a useful right. In each case compare direct provision and the uniform rate. Offer a discount only where verified additional benefits justify its cost against competing offers, including the distribution of lost revenue, and the combined position leaves no enduring low-risk gain from ownership alone. Where the service would continue without the discount, let it do so.

## Can one asset earn several rewards?

A dealer earns a payment for keeping a market open, passes the receipt for a stake to a lender and borrows coins against it. Trace which party can withdraw, who can call the collateral and who directs the votes. A liquid receipt can be sold even if the stake remains committed. [Ethereum's explanation of pooled staking](https://ethereum.org/en/staking/pools/) describes the separate receipt and the risks of relying on a pool. The price obtainable in a sale can differ from the amount available on withdrawal.

Consolidate the positions of related parties. Deduct operating costs, financing, losses and the actual charge after **all** discounts. [Compare the real return](../responsibilities-goals-and-constraints.md#what-does-a-passive-owner-keep) with an owner doing no work and a competing supplier carrying the same losses. If the lender and the market both need the same coins during a failure, ask which receives them first and price replacement funding for the other. Withdraw a second discount if it buys no additional capacity when both customers need it or restores a passive surplus at little risk. Even without a discount, [a falling debt can leave a gain on two loss-making stakes](../recommended-demurrage-implementation.md#can-two-losses-leave-a-gain). Test new borrowing terms after lenders respond.

For example, a dealer can release 1,000 coins today. A market contract calls for 700 and a lender can call for 600 on the same day. Giving the lender priority leaves 400 for the market. Reversing priority leaves 300 for the lender. Both promises can be met with another 300 coins or by agreeing different times that each customer can accept. Pay for the extra availability only after checking that its supplier has independent funds.
