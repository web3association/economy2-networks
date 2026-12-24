---
description: "Distinguish a network's own coin from the assets it carries by checking who can issue, transfer, redeem and change each one."
---

# Network coins and tokens

Alice sends Bob two payment tokens for a loaf. Each entitles its eligible holder to £1 from an issuer. A fee of 0.02 network coin pays for processing. If Bob pays that fee and a coin costs £1, he spends 2p to receive a claim for £2. Whether he has earned £1.98 after the fee depends on what he can collect.

A **network coin** is a unit the protocol uses in running the network. A **token** is an asset or right recorded using the network. These terms distinguish their roles. A system can support several assets directly and assign the same asset more than one job. To compare two balances, check [who can move them](#native-and-application-level-assets), [what the holder can collect](#tokens-as-representations-of-assets) and [what it costs to hold them](#demurrage-and-relative-desirability).

## Network coins

A network can use its coin to price a request, reward an operator, require a deposit from a participant in consensus or determine a vote. These functions create different demands.

| Use | Who needs the coin? | What happens if a participant sells? |
| --- | --- | --- |
| Paying for a transfer | A sender, recipient or sponsor | If the fee goes to an operator who sells it, the next fee payer can buy the same coin. Destroying the fee removes those specific coins from circulation |
| Paying an operator | Whoever supplies the reward, unless the protocol creates new coins | The operator may need to sell immediately to pay bills |
| Staking | A participant who commits coins under the rules for maintaining the record | The participant may have to wait to withdraw or give up future rewards |
| Voting by holdings | Someone seeking influence under that voting rule | Whether influence moves with the coin depends on when votes are counted and what authority has been delegated |

For example, [Ethereum uses ETH for fees](https://eips.ethereum.org/EIPS/eip-1559) and [for staking](https://ethereum.org/developers/docs/consensus-mechanisms/pos/). The power to approve a proposed block and the power to change the rules for every future block are different. [Protocol governance](https://ethereum.org/governance/) also involves people who write, run and adopt the software.

## Tokens

A community can issue one token per member, a mill can issue receipts for flour and a payment provider can issue claims on a reserve. For each token, establish the conditions of issue, transfer and cancellation. Who may create additional units? Can a mistaken transfer be corrected? What prevents the same claim being collected twice?

Imagine a mill that issues ten tokens exchangeable for one sack each. It puts ten sacks aside. It honours two tokens and cancels them. Eight receipts now circulate against eight sacks. If it issues another two tokens without adding stock, the ledger can record ten perfectly valid receipts while only eight sacks remain. The issue rule and the reserve policy must work together.

## Native and application-level assets

Some ledgers provide standard instructions for several assets. [Cardano's native token design](https://docs.cardano.org/developer-resources/native-tokens) lets its ledger track ada and user-defined tokens. Calling such a token native describes how the ledger handles it. It does not give the token every role of ada. A transfer of custom tokens requires a minimum amount of ada alongside them as well as payment of a fee. Splitting a holding among more recipients can therefore require more ada even before counting fees. The parties have to decide who supplies it.

A different approach is to deploy a program that keeps balances. [Ethereum's ERC-20 standard](https://eips.ethereum.org/EIPS/eip-20) sets out common ways to query balances, transfer units and authorise other parties to spend them. That makes it easier for a wallet to handle tokens from different issuers. An interface that can transfer both tokens says nothing about whether both issuers can pay.

A standard facility reduces the work each issuer must repeat. A separate program gives an issuer scope to add features such as a membership test or a holding charge. That flexibility introduces another set of rules to examine, including any power to replace the program.

## What has the bakery bought?

Imagine four offers from companies selling computing time. Each displays a balance of ten units.

| Balance | What spending a unit obtains | What if the company closes? |
| --- | --- | --- |
| The network's own coin | Whatever providers offer in exchange, plus any uses under the protocol | The bakery may still pay another firm if it controls the coins and others accept them |
| A transferable token issued on an existing network | The rights the issuer promises to whoever holds the token | Transfers can continue after the issuer stops supplying the service |
| Ten prepaid credits with a company | One standard hour per credit under that company's terms | A replacement provider needs to agree to honour the unused credits |
| Ten confirmed bookings | A specified machine at a particular time on each booking | The customer needs replacement capacity or a remedy for a missed booking |

The last two promises could be recorded as tokens or kept in ordinary accounts. A credit that buys any spare hour can be worth little at five in the morning if every suitable machine is booked. The company that sold a confirmed booking owes something more specific. Ask whether another operator accepts the obligation, who pays it and whether the bakery can recover its place in time.

## Fungible and non-fungible tokens

Units are **fungible** when one can substitute for another on the same terms. A general admission ticket can be interchangeable with another ticket for the same performance yet admit only one person. Divisibility is a separate property.

A **non-fungible token** for seat A12 is individually distinguishable. It may cost the same as seat A13 and still be unsuitable for a buyer who needs to sit next to a companion. Conversely, individually numbered receipts can entitle the bearer to identical quantities of the same grade of flour. Ask which differences matter to the people accepting them.

Two tokens showing the same currency symbol can be poor substitutes. One might be a direct claim on an issuer. Another might be a receipt from an intermediary that holds the first token elsewhere. Paying with the second adds a dependency even if both usually trade at the same price.

## Tokens as representations of assets

Follow the claim beyond the ledger. For a token representing a sack of flour, check the grade, where it is stored, who can collect it and what happens if the warehouse loses stock. A receipt may confer ownership, a right to delivery from a named supplier or simply a discount. Its terms determine which promise the customer should test.

Suppose the mill reports enough stock today. A buyer also needs to know whether the stock has been pledged to another creditor, whether there are unrecorded receipts and whether the buyer can arrange collection. A reserve count without a corresponding count of claims can be misleading. A count of both can be accurate when taken and out of date by delivery.

A purely digital entitlement, such as a vote in an application, may need no stock at all. Its value depends on the application counting the vote and the people responsible carrying out the result.

## What crosses a bridge between networks?

If [a warehouse receipt](../how-transfers-work/who-can-collect-the-flour.md) secures a loan, the lender's right to prevent release must survive a move as well as the buyer's right to collect. Check each before relying on a copy of the receipt.

A [bridge](https://ethereum.org/developers/docs/bridges/) lets one network act on information from another. Suppose the mill has issued ten receipts on the first network. Bob wants to use three on a second network. Where should a buyer look for the claim on the mill?

* **Lock and issue.** A service prevents anyone spending three original receipts and issues three corresponding tokens on the second network. Seven originals remain spendable. To return, the holder gives up the three new tokens and the service releases three originals. If the mill recognises only the originals, the holder depends on the service completing that return.
* **Cancel and reissue.** The mill recognises both networks. It cancels three originals and issues three replacements itself once cancellation is final. Now it owes delivery directly on either network. If reissue stalls, the holder needs proof of the cancellation and a way to finish the move.
* **Exchange existing holdings.** A dealer who already has suitable receipts on the destination network can sell them to Bob for his originals. The dealer needs stock on the right side and a way to replenish it. If the two transfers settle separately, [one may complete without the other](from-physical-exchange-to-web3-exchange.md#what-if-only-half-the-exchange-happens).

In the first arrangement, simply adding the ten originals to the three new tokens would count the same three sacks twice. Seven originals and three substitutes can circulate. Now suppose the service issues three tokens but locks only two originals. The mill can still honour all ten originals. The bridge, however, has only two receipts to release to the three token holders. Both ledgers could show exactly what happened. Agree who checks the totals, who can stop further issues and who owes the holder if the return route closes.

## Stablecoins

A stablecoin targets a reference value such as one US dollar. Ask what brings the market price back towards that target after a fall.

* **Redemption from reserves.** At 98 cents, an eligible trader who can redeem a token for a dollar and pay 1 cent in total costs can gain 1 cent. Buying and redeeming can support the market price and reduce supply. If redemption costs 3 cents, that trade loses money. A queue or uncertainty about repayment can have the same effect.
* **Collateralised borrowing.** A borrower who owes 100 tokens can buy them for 98 dollars at the same discount and repay the loan to recover collateral. This can create demand when the price falls. It depends on borrowers having funds, wanting the collateral back and being able to complete the repayment. A sharp fall in collateral values may leave a shortfall. The [example of Dai](division-of-responsibilities.md#can-a-failure-cross-the-boundary) shows how another conversion promise can work against this mechanism.
* **Conversion into another issued asset.** A rule might offer a dollar's worth of a second asset for each token returned. If recipients sell that asset and its price halves, the next redemption needs twice as many units. Creating and selling those units may depress the price further. [Federal Reserve researchers compare these stabilisation mechanisms](https://www.federalreserve.gov/econres/notes/feds-notes/the-stable-in-stablecoins-20221216.html).

An upward deviation needs a route in the other direction. If traders can obtain a new token for a dollar and sell it for 102 cents, the extra supply can bring the price down. Issuance limits may prevent that response. Hybrid designs can use more than one mechanism. When several depend on the same reserve or dealer their capacity to support one another can vanish together.

## What can holders recover in a rush to redeem?

When a provider issues its own claim payable at face value on demand, keep the whole amount in accessible settlement money, separate from loans, investments and the provider's own assets. [Check which payment balances need that backing](../how-transfers-work/when-can-the-baker-spend-the-money.md#what-backs-a-payment-balance) and [count the charge on a custodial balance once](../web3-network-coins/recommended-demurrage-implementation.md#what-backs-a-payment-balance). Providers can compete to offer accounts and payments. They can finance loans separately with committed funds.

In practice, non-bank issuers face a sharp institutional bottleneck: truly risk-free settlement money means **central-bank reserves**, yet central banks rarely grant master accounts to private stablecoin issuers. Issuers must therefore choose between **uninsured commercial-bank cash deposits** (exposed to bank failure) and **segregated short-term sovereign bills or overnight repo** (insulated from commercial-bank failure and earning interest that pays issuer operating costs, at the price of minor settlement friction when markets close). Under 0%-yield narrow reserves, users must instead pay explicit account or transfer fees. Arrange replacement commitments before conversion and honour loans already made.

A wallet that merely instructs a bank to pay from Bob's existing account has issued no extra promise to redeem. Bob still relies on the bank and any protection for its deposits. If the wallet instead owes Bob £100 whatever happens to the bank, ask what it has set aside and how he can reach it when the bank cannot pay.

The Financial Stability Board's [recommendation 9 for global stablecoin arrangements](https://www.fsb.org/2023/07/high-level-recommendations-for-the-regulation-supervision-and-oversight-of-global-stablecoin-arrangements-final-report/) calls for timely redemption and, for a single currency, redemption at par into that currency. Keeping the full settlement amount immediately available is a stronger design choice here. Consider what happens with assets worth enough at maturity.

Suppose an issuer owes £1 on each of 100 tokens. It has £20 in cash and investments due to pay £80 tomorrow. A buyer today will pay 90p per pound of those investments. Even if the full £100 will be available tomorrow, the issuer can raise only £20 + 0.90 × £80 = £92 today.

If the first twenty tokens are redeemed for £1 each and the issuer must sell everything to pay the rest today, the remaining eighty fetch 90p each. Anyone expecting that outcome has a reason to get to the front. Dividing £92 equally removes that advantage but still realises an £8 loss. Waiting a day preserves the full amount if the investments pay as promised. It leaves anyone with bills due today needing another source of cash. An £8 credit line would let the issuer pay in full after selling all the investments, but would leave it owing £8 with no investments left to repay the loan. To avoid selling anything it needs access to £80 today. The maturing investments could then repay the £80 tomorrow. Someone must still meet interest, any fees and any loss on the investments.

Eligibility matters too. Under [Circle's USDC terms for holders outside the European Economic Area](https://www.circle.com/legal/usdc-terms), direct redemption with Circle requires a qualifying Circle Mint account in good standing. A holder without that route may need a buyer or intermediary. A market quote, a contractual right and cash available by a deadline are three different things.

In a [2023 study of 68 stablecoins](https://www.bis.org/publications/paper-141-will-real-stablecoin-please-stand-up), researchers at the Bank for International Settlements found that every one departed from its target at some point in their observations. The size and duration of the departure matter to a trader.

[Federal Reserve researchers](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) report that USDC traded as low as 86 cents during the [March 2023 bank disruption](../evidence-and-adoption/what-real-networks-show.md#can-the-record-work-while-the-payment-asset-fails) and recovered to a dollar when US regulators backstopped Silicon Valley Bank's uninsured deposits and redemptions resumed. Notice the distinction from the fire-sale illustration above: USDC did not depeg because Circle had to dump illiquid investments (its ~80% short-term US Treasury bills stayed liquid and intact), but because 3.3 billion US dollars of its **cash reserves** sat as uninsured deposits inside a failing commercial bank. A holder selling 100 at that low would have obtained 86 US dollars before costs. That calculation tells us neither how many holders had to sell nor what a future issuer will pay.

## Network coins and tokens as money

A network coin becomes useful in ordinary exchange when suppliers accept it or buyers can reliably convert it. A payment token linked to pounds has an advantage for a baker whose prices, wages and flour invoices are all in pounds, provided the baker can obtain those pounds at a predictable cost. A baker buying computing services priced in network coins could prefer the coin.

Separate the unit in which a price is quoted from what changes hands. Bob can quote £2, accept one coin at the current rate and convert it immediately. If the coin price halves, he asks for two coins. His price list has stayed in pounds throughout.

## Acceptance and awareness

A network coin can be the asset most familiar to operators. A customer whose wallet pays every fee in the background may never encounter it. A local token accepted for weekly purchases can be better known to that customer even if very few operators keep it.

Ask a sample of merchants which asset they price in, which they receive and which they keep after conversion. Count customers unable to pay as well as successful transactions. A payment service can report thousands of purchases involving a coin when a single dealer supplies the coin for every fee.

## Demand

Suppose the network handles 10,000 transfers a day at 0.01 coin each. Fee payers use 100 coins daily. A sponsor covering every fee and replenishing its balance every hour under uniform demand needs 100 ÷ 24 ≈ 4.17 coins at the start of each hour. A sponsor buying a week's supply needs 700 at the start of the week. With steady spending each holds about half its starting balance on average, roughly 2.08 coins against 350 before allowing for a safety margin. The network does the same work in both cases.

If fees go to operators who immediately resell the coins, the same units can circulate repeatedly. If the protocol destroys the fees, users need other circulating coins or new issuance. If operators have to lock up coins for several months, the available supply changes again. [Separate flows through the service from the balances people need to hold](../web3-network-coins/stable-demand-incentives-and-network-effects/README.md). A growing number of transfers provides no fixed lower bound on the coin's exchange price.

## Competition

Starting a rival ledger can require recruiting independent operators, convincing applications to move and persuading issuers to recognise the new record. A token can use existing infrastructure and reach customers through compatible wallets. That makes an experiment cheaper where the infrastructure already suits it.

Issuing another token is the easy part if a rival must also reproduce a bank's settlement access, a mill's inventory or a community's willingness to accept payment. Conversely, a large customer can sometimes move its entire business to another network while continuing to accept the same issuer's claim. Competition depends on which relationships survive the move.

## Governance

A token community can elect administrators, limit changes to a defined vote, give control to an issuer or make rules difficult to change. An issuer obliged to redeem claims may need a way to stop further issue after discovering a shortfall. A power to freeze every holder's funds could also let it silence a critic. Specify who can impose a restriction, which evidence is needed, how a holder challenges it and when the restriction expires.

A community can vote to change a token's rules. It cannot by that vote require the network to include its transfers or a bank to release reserves. Trace who can implement a decision and who can prevent implementation.

## Implementation flexibility

Consider a town testing a charge on money left idle. A token limited to volunteers can vary the rate without changing the fee asset of every application on the network. A charge introduced directly into the network coin can also affect operators' working balances, deposits pledged in agreements and the cost of participating in consensus.

The smaller experiment only isolates the risk if participation really is voluntary and the token is not already essential collateral elsewhere. A supplier required to accept the token to keep its main customer has limited freedom to leave.

## Predictability

A fixed rule lets Bob forecast the number of units he will retain. It can also force a series of deductions to continue after the purpose disappears. A changeable rule lets an issuer respond to an emergency while leaving holders exposed to an unexpected change.

One compromise is to publish the permitted range of changes and require sufficient notice to redeem before a new rule applies. Check that the exit process can handle many holders at once. A month's notice is of little help if the queue lasts three months.

## Price stability

Stable units, a stable exchange rate and stable purchasing power answer different questions. If £100 buys 50 loaves at £2, a token balance redeemable for £100 buys 40 when the price rises to £2.50. The peg can hold throughout.

Pricing a transfer at 2p and collecting an equivalent amount of coin can stabilise the user's bill even while the coin fluctuates. Someone must supply a timely exchange rate and be prepared to exchange at that price. [Compare adapting the tariff with adapting supply](../web3-network-coins/supply-and-price-stability.md) before assigning both tasks to the same rule.

## Financial collateral and liquidity

A trader may be willing to accept the network coin for immediate resale and unwilling to rely on it as security for a six-month loan. A lender needs to know what a sale could realise if borrowers default together. A thin market in a token priced close to £1 may absorb a £20 transaction but fail to absorb a £20,000 sale at anything like that price.

A widely traded coin can connect markets for different tokens. A token that preserves value against the currency of the debt can reduce a different risk. Compare [how to route a trade](division-of-responsibilities.md#financial-liquidity) and [how to cover a default](division-of-responsibilities.md#contract-collateral) separately.

## Failure and systemic importance

An issuer can stop paying while its ledger records every transfer accurately. If that token is the main asset accepted by dealers who supply the network coin, other traders may suddenly lose the ability to pay fees. A token can become essential through use even where the protocol permits the network to operate without it.

A fall in the network coin's price can reduce what operator rewards buy. Operators paid by contract in pounds might continue unaffected. The exposed party could instead be a treasury selling coins to meet the contracts. Trace the obligation through to the party left with the loss.

## Coexistence within one network

A national payment token, a mill's receipts and the network coin can share a ledger. A wallet can offer an exchange at the time of purchase and quote the full price before Bob agrees. If the dealer providing that quote is the only route between the assets, the service has acquired a new point of dependence.

A common ledger is most useful here when the exchange of receipts and money can be completed together. Where either side involves an external delivery, [separate the operation of the ledger from performance of the promise](division-of-responsibilities.md).

## Demurrage and relative desirability

**Demurrage** is a charge on holding a balance over time. A lower charge can attract holders to one asset when the alternatives are otherwise similar. That comparison changes once we allow for conversion costs, expected prices and what the holder must pay next.

Suppose Bob needs £100 for flour in a year. He can set aside £100 in payment tokens or convert it to network coins. Assume both start at £1 per unit, the token remains redeemable at par and each asset incurs one annual deduction. Ignore other returns. These are illustrative rates.

| Choice | Units left after one year | Pounds available for the bill |
| --- | ---: | ---: |
| Token charged 2% | 98 | £98 |
| Coin charged 1%, unchanged price and no conversion cost | 99 | £99 |
| Same coin with a £1.50 exit cost | 99 | £97.50 |
| Same coin at 95p with no conversion cost | 99 | £94.05 |

A £1 difference in deductions gives the coin a £1 advantage only at the unchanged price and before costs. With a £1.50 exit cost the 99 coins must sell for more than £99.50 in total to beat the token. Neither initial balance meets the entire bill in the scenarios shown.

A credible alternative asset can therefore constrain the charge a community can sustain, especially for holders able to switch cheaply. Users with bills due in the token may face much higher costs of switching. The network's rate cannot determine the right rate for every token. [Follow who pays the charge and who receives the proceeds](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md) before inferring any change in the concentration of wealth.
