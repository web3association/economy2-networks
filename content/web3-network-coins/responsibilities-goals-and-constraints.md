---
description: "How to tell whether the coin keeps the service available, pays for useful work and leaves effective control open to challenge."
---

# Functions of a network coin

Alice can have enough money to buy bread and still be unable to pay because her wallet lacks one hundredth of a network coin for the fee. A network can have a million coins and still be unable to pay the person who keeps it running. The design has to work for both people, including on a day when many others want to use it at once.

First decide [which jobs require a native coin](role-and-necessity-of-the-network-coin.md). For each job that remains, identify a failure people would experience, the evidence that would reveal it and a remedy. A rising coin price can help an operator pay a bill while making a customer's transfer unaffordable. It cannot by itself tell us whether the design is improving.

## Which responsibilities belong together?

| Function | What success looks like | A warning that could be missed |
| --- | --- | --- |
| Settle the cost of operation | Independent suppliers will provide the next period of service for the receipts available | The budget covers the quoted cost only if every coin sells at the latest price |
| Allocate scarce capacity | Urgent small orders can finish in time even on busy days | Cheap transactions wait so long that buyers lose the goods |
| Support agreement on the record | Independent operators can keep confirming legitimate transactions | Several operators follow the instructions of one custodian |
| Take collective decisions | Affected users can contest a decision and have an effective remedy | An open vote is effectively decided before users can respond |
| Help people exchange assets | A user can obtain enough coin or arrange payment through a sponsor | A large deposit advertises liquidity at prices no buyer would accept |
| Secure agreements | A creditor can recover what was pledged when it matters | The pledged asset falls in value precisely when the creditor needs it |

The first two jobs arise even when nobody issues a coin. The others depend on the chosen institutions and contracts. Combining roles can reduce the number of assets and agreements participants have to manage. It can also transmit a single failure across the service.

## What does the network owe for ten coins?

Imagine three services that each charge a fee of ten coins for a different job. Assume for the moment that one coin buys £1. Compare what the network must do before paying its suppliers.

| Decision | Payment | Computing | Storage |
| --- | --- | --- | --- |
| What is measured? | The work of checking and recording the instruction | Reserved machine time or an agreed calculation | Space used, time retained and retrieval obligations |
| What earns payment? | The agreed processing step, even for some failed requests | Being ready at the promised time or delivering an accepted result | Continued retention, with recovery priced separately if needed |
| What can a deposit secure? | Compensation for breaching an agreed rule about conflicting instructions | Money towards reassigning a missed job | The cost of replacing a lost copy, if others survive |
| What needs continuing funding? | Common software and work on disputes | Compatibility tests and a way to adjudicate rejected work | Replacement capacity and recovery tests |
| Who needs a say? | People making and receiving payments as well as operators | Customers, independent suppliers and people affected by the use of the data | Depositors, providers and people whose records are held |

Consider a supplier that charges eight coins for the work. If maintaining the common rules costs two coins per order, the whole receipt is committed. An additional reward of one coin for every ten coins held needs its own payer. Giving the supplier voting rights in proportion to its earnings could also let it raise the next fee. Specify who can challenge that decision before assigning the votes.

Suppose the supplier puts up five coins, enough for a £5 emergency move today. If several customers are each shown the same five coins as protection, at most one £5 claim can be paid in full. Count how many failures can occur together. Then [check the pledge against the cost of replacing a supplier after a price fall](can-a-coin-keep-the-service-running.md#does-the-reward-cover-the-promise).

## What has the operator earned?

An operator supplies hardware, connectivity, working time and a promise to be available. A payment per transfer rewards processing, including transfers that the operator may have generated itself. Some of the most valuable service is the capacity that stands ready during a failure. An operator paid only when the usual supplier fails may have to charge a high price on those few occasions. A retainer can pay for availability, with a separate fee for work performed. Check readiness by asking the backup to take live traffic under agreed conditions.

Consider a year with £8,000 of standing costs and £2,000 for 100,000 equal transfers. The variable cost is 2p each. A user paying 10p covers both costs at that volume. If volume halves, income falls to £5,000 and costs to £9,000. The shortfall is £4,000. With all 100 members paying an £80 retainer and 2p per transfer, income is £8,000 + £1,000. Ten members leaving would reopen an £800 gap unless fixed costs could also fall.

This version lets costs vary with transfers. The [constant £10,000 budget](../choosing-a-network/who-pays-and-who-gains-control.md) deliberately keeps the whole programme running when demand falls. Publish both estimates if it is unclear what the network could safely stop doing. Translate coin receipts into what an operator could actually spend and identify who agreed to meet a shortfall.

## Paying for network resources

Paying for the year leaves open who gets [the last place in a busy minute](../choosing-a-network/who-gets-the-next-place.md). A high bid can identify an urgent payment. It can also tell us which business has cash to spare. A reservation for small firms protects access at the cost of checking eligibility. A lottery gives late arrivals a chance but no certainty. Changing the asset used for payment leaves these trade-offs in place.

Suppose 120 instructions arrive for 100 places. Dividing the coin into smaller units helps when the minimum payment is too large. It cannot create another 20 places. If the required fee stays at 0.1 coin and the price doubles from £1, a transfer still rises from 10p to 20p. A wallet could sponsor the difference, but its budget then bears 10p per transfer.

## How much independence does committed stake buy?

A proof-of-stake network lets participants put coins at risk to help agree on the record. Its rules determine which actions carry a loss and who can establish that the action occurred. [Ethereum's reward and penalty rules](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/) illustrate why a penalty for a provable conflicting vote and a penalty for failing to participate are different decisions.

Suppose 200,000 coins out of a million determine voting weights for a particular decision. One firm owns 40,000 coins, all active, and can direct votes for 80,000 more on behalf of clients. It owns only 4% of all coins but directs 60% of this vote. Under a simple majority it can decide alone. Under a rule requiring two thirds it can prevent a decision, even though another 40% might agree. These are hypothetical voting rules. Real protocols can set different thresholds and use different participants for each task.

Now suppose customers can move 20,000 votes to another operator before the decision. The firm has 100,000 of 200,000, so it loses its majority but retains a veto under the two-thirds rule. If the only option is to withdraw the same 20,000 from the vote altogether and the threshold applies to remaining stake, it still directs 100,000 of 180,000, about 55.6%. The right to reassign a vote can be more effective than the right to leave.

Doubling the coin price doubles the quoted value of the stake. It leaves the firm's instructions unchanged. What matters is who can act, how soon clients can redirect their stake, what simultaneous losses they face and whether the firm itself bears those losses. If the clients bear them all, a larger penalty may do little to discipline the firm unless it expects to lose clients, face a claim or suffer some other loss itself.

**The security-budget versus velocity trilemma**

In a self-secured proof-of-stake network, safety against a one-third halt or two-thirds double-spend depends on the **real market value of staked native coins** exceeding the profit an attacker could extract by corrupting the ledger—which scales with all **external tokens, stablecoins, lending pools and cross-chain bridges** riding on that ledger. That creates a sharp design tension: a network cannot simultaneously (1) compress coin holding balances near zero through just-in-time conversion and holding charges, (2) drive passive returns on staking to zero or below and (3) secure vastly larger external token values solely with its own native coin. If staked market value shrinks to £500,000 while £100 million of pound tokens sit on the ledger, corrupting consensus can pay even if the attacker's stake is destroyed. Networks resolve this trilemma by inheriting security from a larger base ledger (as a rollup), relying on federated or legally enforceable recourse for real-world token issuers, using proof of work or accepting that a self-secured base coin must retain enough monetary or security value to protect what rides on it—directly bounding how aggressively holding charges can shrink demand.

## How many independent operators are there?

A pool lets people combine small holdings, share the cost of equipment and earn a return without running a machine. A pool can employ several operators who make separate decisions. Counting the pool as one operator may understate independence when one machine fails. Counting each machine as independent may greatly overstate it when the problem is a rule change imposed by whoever appoints the operators.

[Grandjean, Heimbach and Wattenhofer](https://arxiv.org/pdf/2306.10777) analysed Ethereum through 15 May 2023. They looked at the operators behind the validators. At the end of the sample, 30 companies operated validators for the Lido staking service. When the researchers counted operators separately, it took seven of the largest groups to exceed a third of the stake. Treat each staking service as one group instead and two suffice. Lido's operators combined accounted for 32.75% and Coinbase alone operated 81,165 of 572,497 validators, about 14% (figures 6 and 7). Neither count establishes which firms would act together today.

The shares have changed since. [Lido's report for the first half of 2026](https://lido.fi/ldo-hub/reports/h1-2026) puts its share of all staked ether at 21.18% on 30 June 2026. It lists Bitmine at 11.5%, Coinbase at 10.9% and Binance at 7.9%. The two largest services now hold about 32.7%, just short of a third, and it takes three to pass it. Lido compiled the table and counted whole services, so compare it only with the second of the earlier counts. Bitmine alone added about ten percentage points in six months. A measure of independence can go out of date quickly, so set a date to repeat it.

Repeat the calculation for the decision that matters. For an outage, group operators using the same indispensable infrastructure. For an exclusion, group those bound by the same instruction. For a change in terms, trace who can replace suppliers and how long a customer needs to move. Where control is unknown, publish the range under both assumptions.

## Who can change the rules?

Coin holders have reason to protect the value of their asset. They can also raise entry costs or direct contracts to firms they own. Weighting votes by fees paid gives high-volume intermediaries more influence. Giving one vote per registered customer means deciding who qualifies, preventing [synthetic Sybil accounts generated cheaply by superintelligence](../choosing-a-network/what-could-superintelligence-change.md#how-many-of-the-participants-are-real), handling linked firms and preserving privacy.

Separate routine decisions from changes that redistribute rights. The operators could adjust capacity under a published budget. A new charge on existing balances might require separate consent, notice and an opportunity to leave with outstanding commitments honoured. A second group with a veto can guard against self-dealing and can also stop a necessary repair. Specify which urgent repairs may proceed temporarily, who reviews them and when the authority ends.

## Liquidity and collateral compete for the same coins

A common intermediary can connect markets for many tokens. A customer could exchange a mill's receipt for the network coin and the coin for a bakery voucher. A dealer who must keep an inventory for these trades has a use for the coin beyond paying fees. A dealer matching both sides immediately may need very little inventory. A widely accepted payment token can also connect the same markets.

Moving between two markets can add an extra fee and expose a user to a price change part way through. Check the final amount delivered, especially when the user's first transfer needs the very coin they are trying to acquire. A direct quote or a sponsor may be cheaper.

A bond of 1,000 coins can secure delivery of 1,000 coins if the creditor has first claim and the balance remains intact. If it secures £1,000 of goods, a price fall from £1 to 60p leaves only £600 before selling costs. If the borrower depends on this network for income, the security can lose value at the same time as the borrower's ability to pay. An independent guarantee or collateral in the unit owed might provide better protection.

Coins committed to a contract may be unavailable for a transfer. A transferable claim on them can help the holder raise money elsewhere, at the cost of introducing a new creditor and a question of priority. A [loan secured on the same asset](stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#single-asset-lending-and-borrowing) illustrates why two claims need not represent two recoverable balances.

## Which balances are idle?

A payroll reserve can sit untouched for a month. A dealer may hold a smaller balance ready for a customer all day. A speculator can move an untouched economic position between wallets every hour. The first two holders may be doing more for the service than the third.

A charge on holdings, called demurrage, makes retaining a balance costly over time. Moving it from one equally charged wallet to another should leave the charge unchanged. To reduce the cost, a holder could sell to someone else or qualify for a lower rate. Simply leaving a balance untouched while using another service would still incur the charge. None guarantees that a particular buyer can find a seller at an affordable price.

Ask whether anyone actually fails to obtain the coin and why. A merchant lacking a cheap conversion route may benefit from competition between dealers. A merchant turned away by every dealer because they use the same eligibility check needs a different remedy. A [discount for exchange liquidity](stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md) should buy extra service more cheaply than a direct payment and leave no lasting low-risk surplus for a passive owner [after all concessions](recommended-demurrage-implementation.md#base-and-reduced-rates).

## Can ownership grow without a new contribution?

Suppose one holder has 400,000 coins and everyone else together has 600,000. If every balance earns 5% through a proportional issue, the first rises to 420,000 and the total to 1,050,000. The share stays at 40%. After another identical issue it is still 40%. Compounding alone cannot establish that ownership has concentrated.

Change one condition. Suppose the smaller holders sell 20,000 of their newly issued coins to that holder to meet everyday expenses. The largest holding is now 440,000 of 1,050,000, about 41.90%. The buyer had to supply something in exchange. Alternatively, a rule making only the largest holder eligible for a reward could move the share without such a purchase. Follow eligibility, expenses, reinvestment and the source of every reward.

An unchanged share can still preserve an incumbent's veto indefinitely. A separate question is whether owners can draw income from users without doing any work.

Return to the initial holdings. Suppose users other than the largest holder pay 10,000 coins a year in fees on a fixed supply. Of these, 8,000 pay operators and 2,000 go to holders in proportion to their opening balances. On live programmable ledgers, **maximal extractable value (MEV)**—rents captured by ordering, inserting or front-running transactions—creates an identical flow of real-valued returns to stakers even if protocol issuance is zero and base fees are burned, and favours large pools with specialist block builders over solo validators. The 40% holder receives 800 every year while it keeps that share, even if it provides no service. It could sell the 800 each year and keep its original balance. Measuring ownership alone would miss the continuing transfer. If users can buy the same service for 8,000 coins, what do they gain by paying the other 2,000?

The most direct remedy for passive fee and ordering rents is **protocol-level capture**—burning base fees and auctioned ordering rents (**MEV-burn**) or routing them to the treasury so validators receive only competitive pay for work and genuine slashing risk, rather than trying to claw those rents back later through a holding charge on every user.

There may be a good answer. A promise of future income can fund the initial build, or compensate someone for keeping funds available to meet losses. Compare what the promise raised, which losses holders still bear and the cost of a loan, a time-limited share of fees or a contract for the same guarantee. Paying for standby capacity can be justified even in a year without failures. A permanent claim after the work is complete and the risk has ended needs a separate justification.

A uniform charge can likewise leave control unchanged or even [increase the largest share after spending](can-a-coin-keep-the-service-running.md#who-ends-up-with-the-coins). If a minimum stake or the cost of running equipment leaves small operators dependent on a pool, reducing that barrier may do more than changing the charge. Measure beneficial ownership, delegated votes and control over access separately.

Keep the same fee distribution for twenty years. If the largest holder saves all its rewards, each year it receives 2,000 times its fraction of the million coins. Its balance grows by 0.2% a year. After twenty years it has about 416,308 coins, or 41.63%. The other holders together have 16,308 fewer than at the start. Selling each year's reward to them instead would have left it with 40% and paid for twenty years of purchases.

Ending the distribution stops that transfer. It leaves intact any power to block a decision requiring more than two thirds of all votes. Allowing a new provider to buy the same service on equal terms may matter more to its customers than a change in who collects the fees.

## Can borrowing change who benefits?

Suppose a firm owns 1,000 coins and borrows 3,000 more for a year. The 4,000 coins it commits at the start of the year earn 5% for the service provided. The loan costs 3%. Settle the rewards, charges and loan at year end. Ignore other costs at first. The firm earns 200, pays 90 in interest and keeps 110 on its own 1,000. Without the loan it earns 50. Both returns depend on the service actually being delivered. Any extra losses and expenses above 60 remove the advantage of borrowing.

Now apply a 2% holding charge on opening balances, paid by whoever has the coins, with loan terms unchanged. The borrower pays 80 and keeps 30. Without borrowing it pays 20 and also keeps 30. Yet the lender can accept a lower interest rate and still do better than paying the charge on idle coins. At 1% interest the borrower keeps 200 − 30 − 80 = 90. If the lender could instead commit the coins directly and earn the full 5%, it would keep 3% after the charge and have little reason to lend at 1%. Whether a charge reduces the advantage of borrowing depends partly on the rate people can negotiate.

The example requires a lender willing to advance 3,000, perhaps against other assets. A borrower required to pledge 3,000 additional unencumbered coins could have committed those directly. Where borrowing against a [claim on staked coins](stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#borrowing-against-staked-coins) is allowed, that claim can lose value before the debt falls due.

The firm directs four times as much stake only if the borrowed coins confer that authority and it operates the validators itself or can instruct them. Buying a right to the income alone confers no such power. Credit can let a newcomer compete with a wealthy incumbent. Preferential credit for that incumbent can entrench it. Check who obtains loans on what terms, who decides how to vote and who would bear a penalty.

## What does a passive owner keep?

Suppose a pool pays a holder 50 coins on 1,000 after separately paying the operators. Delegation costs ten. The annual holding charge is 5% on the opening balance, with a two percentage point reduction for staking. Ignore other flows. The pool pays from user fees and the total supply stays fixed.

| Position after a year | Coins | At unchanged prices | At prices in coins 3% lower, in opening purchasing power |
| --- | ---: | ---: | ---: |
| Uncommitted balance | 950 | 950 | 979.38 |
| Stake at the full rate | 1,000 + 50 − 10 − 50 = 990 | 990 | 1,020.62 |
| Stake at the reduced rate | 1,000 + 50 − 10 − 30 = 1,010 | 1,010 | 1,041.24 |

Divide each closing balance by 0.97 for the last column. Suppose the pool promises immediate withdrawal, an outside fund meets any losses and the holder does no work. If prices follow that path, even withdrawing the discount leaves a gain in purchasing power. Check who funds the promise. With the same prices, 970 would preserve the original buying power. A lower price for goods is a scenario, never a guarantee that a network coin will appreciate.

Now let a failure cost the holder 100 coins. The discounted position ends at 910. If this were the only possible loss and it happened once in ten years on average, the mean annual loss on identical opening positions would be ten coins. That absorbs the ten-coin nominal gain. It still leaves the holder exposed to a large loss when funds may be needed most. Neither the chance of failure nor its cost follows from the advertised reward. Ask for failed as well as surviving pools, withdrawal delays, insurance premiums and who has first claim in a loss.

The discounted owner can reinvest the ten. [Follow the same return over twenty years](../choosing-a-network/can-ownership-pay-for-more-ownership.md#what-does-the-owner-keep) and see whether it buys a growing share of the directory. Even at the full rate, [borrowing against the stake](recommended-demurrage-implementation.md#can-two-losses-leave-a-gain) can turn the loss into a gain.

Pay for real commitments when the network needs them. Invite competing offers for the same work and exposure. Remove overlapping subsidies, privileged guarantees and rewards that renew for ownership alone. Compare the result with changing entry requirements or voting rights. A holder can surrender its whole income and still direct other people's votes.

## What should remain predictable?

A borrower needs to know what will fall due. An operator needs to know what the next reward will buy. A user needs to know how long an instruction will take. A fixed coin supply answers none of those questions by itself. A rule that changes supply to stabilise a price can make balances harder to predict. [Compare supply rules](supply-and-price-stability.md) against each promise separately.

Give users advance notice of changes, a published calculation they can repeat and a remedy for errors. A global operator can price access to the same processing capacity across regions without requiring every community to use one currency for wages, deposits and loans. Separate tokens allow different terms, provided their issuers can deliver what they promise.

## What should competition be able to change?

Open software lets another team reproduce a feature. Replicating customers, market depth, mutual recognition of records and trust in dispute resolution takes separate work. Customers may stay because the service is excellent or because their counterparties cannot move. Continued use alone cannot distinguish the two.

Test whether an independent provider can recognise earlier receipts, take over the standing arrangements and charge a lower price. If it cannot, locate the obstacle. A [network effect](stable-demand-incentives-and-network-effects/README.md#network-effects) can make participation valuable while leaving users vulnerable to the group controlling admission.

## Balancing the design goals

Set a minimum acceptable level of service, access and protection against unilateral control before comparing costs. A cheap design that leaves an entire group unable to trade is unacceptable where access is a right. A design with many independent operators can still fail the same test if nobody will guarantee the value of the asset they deliver.

Among arrangements meeting those conditions, pay for verified work and keep the rules simple enough to check. Add financial incentives only where the [extra service can be identified](stable-demand-incentives-and-network-effects/README.md#assessing-demand). Where withholding coins or repeatedly collecting low-risk gains gives owners a lasting advantage after those changes, [charge for holding them over time](the-case-for-demurrage.md) if it reaches the advantage fairly. A security deposit that pays only for the risk actually borne may need no charge. Test that conclusion again if someone guarantees repayment.
