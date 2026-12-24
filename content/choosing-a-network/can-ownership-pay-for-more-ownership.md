---
description: "Follow rewards, loans and charges to see who can buy more of the network without doing more work or bearing more risk."
---

# Ownership concentration and compounding returns

Imagine a shop that runs the only directory through which other shops can reach the town's buyers. Keeping it running costs 1p an order including a reasonable return for the work, investment and risk. On 100,000 orders a year, a compulsory 5p access price leaves 4p × 100,000 = £4,000 above that cost. Could the owner use it to buy the next competing shop?

## How can control spread between services?

Suppose a competing shop would sell for £12,000. At unchanged prices and volumes, three years of the extra receipts cover the purchase. Assume for now no tax, interest or other spending. Halving the charge to 2.5p still leaves £1,500 a year, enough to buy that shop after eight years if its price also stays put. A price cut can delay consolidation while leaving the means to pay for it intact.

The seller receives the money and may open an even better shop. The question is whether it can reach customers. If the buyer can put its new shop first in every search or deny the seller access, the acquisition can help it keep collecting the surplus. If customers can choose independent search services and trade through either shop, a new owner may earn more only by improving what it sells. Check the [cost of providing equivalent access](who-should-own-the-network.md#could-the-owner-afford-its-own-access-price), including the cost of connecting a new rival, before calling the 4p a rent.

A social app could buy the service that delivers posts to rival apps. A computing broker could spend its commissions on the few machines able to complete the most demanding jobs. An archive host could buy the service through which others recover their records. Investment in more capacity can lower costs for everyone. Test whether an equally efficient rival can still get posts through, book machines or restore an archive at the same price and by the same deadline. If prices fall but rivals lose access, [separate control of the route to customers](who-should-own-the-network.md#how-can-control-of-infrastructure-be-limited) and check the outcome again.

## Can the same thing happen without a directory fee?

Suppose every bakery can pay in pounds. The network runs at cost, admits rivals on equal terms and pays every operator. Only the operators need coins. They pledge them against mistakes and can pay other people to supply them. One family owns a tenth of the coins.

Even on a network that pays operators competitively, a passive surplus can still appear if the rules grant a fixed staking reward, pay transaction or ordering fees automatically to coinholders or limit who can supply pledged collateral. If the family can keep collecting a low-risk return after paying someone else to do the work, it can use the proceeds to buy more coins. Or it could buy the business that decides where to send every payment. A cheaper transfer solves neither problem.

There are two reasons to intervene. Can someone insist on better terms by withholding a balance that others need? Can they use ownership alone to acquire an ever larger share of the coins or infrastructure? Either matters. A second way to pay may settle [the first question](../web3-network-coins/the-case-for-demurrage.md#what-if-every-bill-is-already-paid) while leaving the second open.

## What does the owner keep?

A network may require operators to commit coins that they can lose for breaking the rules. This is one use of **staking**. Suppose a family delegates that job to an operator. Users pay fees. After the operator, insurance and other costs, the family can earn 4% a year. For now assume it can recover the full amount immediately with negligible risk. That is a strong assumption about the protection someone else provides.

A charge on the amount held for the time it is held is called **demurrage**. Suppose the base charge is 5% a year. A discount for staking reduces it by one percentage point. Another for guaranteeing payments takes it down to 3%. Both services could be valuable. Together the discounts leave the owner with 4% − 3% = 1% a year.

Start with 10,000 of a fixed 100,000 coins. Other users pay the rewards and the treasury spends all it collects with other people. Calculate both payments on each year's opening balance, settle at year end and reinvest the difference. Assume unchanged prices and no other dealings by the family.

| Terms on the family's coins | After one year | Share after twenty years |
| --- | ---: | ---: |
| Earn 4%, pay nothing | 10,400 | 21.91% |
| Earn 4%, pay 3% | 10,100 | 12.20% |
| Earn 4%, pay 4% | 10,000 | 10.00% |
| Earn 4%, pay 5% | 9,900 | 8.18% |
| Leave idle, pay 5% | 9,500 | 3.58% |

For the second row, multiply 10,000 by 1.01 twenty times and divide by 100,000. In the first row the family more than doubles its original share. With both discounts it can still increase its share. With neither, staking leaves it 400 coins better off in year one than keeping the money idle. Providing a useful service can remain worthwhile even when ownership costs something overall.

At 4% the family keeps its balance indefinitely. That may be sufficient if growth alone was the problem. Where a protected position is as readily spendable as money and indefinite retention itself confers power, aim for a small remaining cost. Test the burden on people keeping money for a wage bill, illness or an emergency. These rates illustrate a boundary. Setting a rate requires [actual bills and alternatives](../web3-network-coins/recommended-demurrage-implementation.md#set-the-rate-and-the-fees-together).

## Who would keep paying?

The table does **not** require total fees to grow when all 100,000 coins are staked. Even with a completely fixed annual reward pool of 4,000 coins across all 100,000 coins, the family's return stays at 4% every year as its share climbs from 10% (400 coins) to 21.91% (876.4 coins), because its larger share simply displaces other holders' share of the same fixed pool. The rate of return falls only if **total staked supply** expands towards 100,000 (diluting yield per staked coin), if total fee income drops or if competing suppliers bid the reward rate down. If any holder can underbid the family, find out why the price stays at 4%. A rule promising a percentage to every qualifying holder, a minimum holding beyond most people's reach or a guarantee available through a single intermediary could explain the difference. Price the same service without that privilege.

If everyone receives and retains the same proportional issue of new coins, balances grow while shares stay constant. If smaller holders have to sell to live, the ability to reinvest still matters. [Trace what each group buys and sells](../web3-network-coins/responsibilities-goals-and-constraints.md#can-ownership-grow-without-a-new-contribution). Deduct debts. Count purchases outside the network too. If prices of goods fall 3%, even 9,900 coins buy about 10,206 baskets previously priced at one coin each.

**Does staking make the rich richer by itself?**

Researchers have reached different answers because they start from different conditions.

* [Fanti and colleagues](https://arxiv.org/abs/1809.07468) model a system where each reward raises the winner's chance of earning the next. If rewards are large compared with the coins already staked, luck alone can push one owner's share far from where it began.
* [Roşu and Saleh](https://ideas.repec.org/p/ebg/heccah/1339.html) follow owners who keep all their rewards staked. Each owner's **expected** share stays where it started and the actual shares eventually settle. Trading does not disturb that result if investors care only about the average return.
* [Irresberger and Yang](https://ideas.repec.org/a/eee/ecolet/v229y2023ics0165176523002446.html) examine who produces blocks on working networks. They attribute changes in concentration to investors entering and leaving, with no sign that large stakes compound disproportionately.

These findings weaken any claim that rewarding stake must concentrate ownership. If everyone stakes on the same terms, the average share goes nowhere. In working Proof-of-Stake networks, operational and voting control often concentrates much faster through **custodial exchanges and liquid staking pools** (driven by convenience, tradable receipts and transaction-ordering economies of scale) than through direct balance compounding. For direct ownership, the family's gain comes from conditions outside the symmetric model: people who own no stake pay the fees, smaller holders get worse terms or have to sell their rewards to live, and somebody else carries the risk. [Stellar's former issuance](../web3-network-coins/supply-and-price-stability.md#can-holders-direct-issuance-towards-useful-work) shows terms of that kind at work. A holder with about 80% of the supply received about 98% of the new coins.

Test for those conditions before charging anyone. Follow the shares of large, small and non-staking holders over several years and separate purchases from retained rewards. If shares only drift with luck or new investment, work on votes and access instead.

**What else could the gains buy?**

Return to the 3% charge. Suppose instead the family sells the 100 extra coins each year. At a steady price of £1 it can bid £1,000 for a share of the payment directory after ten years if it saves the proceeds in pounds. Its share of the coin stock is still 10%. Who can now direct business, see customers' orders or block a rival? Compare a rival having to borrow the £1,000. Check whether the directory can grant the family better loan terms and whether customers can [replace it](../governance-and-exit/what-if-the-largest-operator-leaves.md).

## Can a small holder get the same terms?

Give a shop 100 coins and the family 10,000. Both can earn 4% after ordinary operating costs. Now add an annual cost of five coins for arranging the contract. The shop would earn four and pay five, so it declines. The family earns 400 and keeps 395 before demurrage. If both pay a 3% holding charge, the shop that declines keeps 97. The family that accepts keeps 10,095. A common percentage charge leaves this difference in access intact.

A pool could spread the five-coin cost across a hundred shops. With no other costs, each shop would keep 100 + 4 − 0.05 − 3 = 100.95. Now they can match the family's percentage return. Can each withdraw on the same terms? Who votes with the pool's 10,000 coins? If the pool introduces a new gatekeeper, separate the right to choose an operator from the right to a share of the proceeds.

Evidence from ordinary deposits gives a reason to check the offers. [Fagereng and colleagues (2020)](https://web.stanford.edu/~pista/FGMP.pdf#page=44) studied Norwegian accounts below the deposit insurance threshold in their sample (table 10 in the working-paper PDF). Larger deposit balances were associated with higher returns. Rates also differed between banks and between customers. Differences in account services, search and other business with the bank can matter. This comparison cannot tell us what a network coin would earn or how a holding charge would affect it.

Request offers at several holding sizes, including the smallest viable one. Compare withdrawal deadlines, minimum deposits, service charges, losses and who can claim on a guarantee. Then check who keeps enough after everyday spending to own more next year. Improving access to the reward and preventing ownership from paying for more ownership are separate decisions.

## Who receives the charge?

Return to the first example without the extra five-coin cost. Now charge every coin 5% and follow all 5,000 coins of receipts. The family pays 500 and earns 400. It needs only 100 more to keep its original balance. That is just 2% of what the treasury spends.

| Additional income the family retains from the treasury | Closing coins | What changed? |
| --- | ---: | --- |
| None | 9,900 | Other suppliers receive everything |
| 100 | 10,000 | The family replaces its remaining loss |
| 500 | 10,400 | A proportional refund restores the entire original gain |

If the family wins a 500-coin contract but spends 450 on wages and supplies from others, it keeps 50 and ends with 9,950. Ask what work or risk that 50 paid for. Where a firm is paid solely because it owns the directory, invite bids to operate it and give customers an enforceable way to replace it. A charge can change hands twice and finish exactly where it started.

Follow the other 90,000 coins too. Suppose everyone earns 4% of their opening balance from a common pool of 4,000 in fees. If everyone also pays fees in proportion to holdings, the transfers cancel for every owner. If the family makes no purchases and the rest pay all the fees, the family gains 400 and everyone else together loses 400 before demurrage. Equal access to the reward can coexist with a transfer from people who must trade to people who can wait.

## What if the return pays for a real commitment?

Ask who operates the equipment, gives up the use of funds, can be made to cover losses or financed the build when failure was likely. Pay for those contributions. Compare bids for each on the same terms, including bad years. A quiet year in which a guarantor pays nothing tells us little about the risk it carried. A holder who can sell only at a steep discount in an emergency has given up access.

Now give the holder a promise to buy back immediately at face value. Who has enough money to honour it if everyone asks at once? Include the cost of a public rescue, even if the holder pays nothing for it. Removing an underpriced guarantee may remove the low-risk return. Moving the loss to users while leaving the holder the reward would preserve it.

A **fully collateralised loan** can pose the same question. The lender has first claim on enough property to cover the debt when due. Does the lender also have immediate access to cash? Can the borrower earn rewards on the pledged property, borrow against it and invest the proceeds again? [The worked loans](../web3-network-coins/recommended-demurrage-implementation.md#can-two-losses-leave-a-gain) show how two positions that each lose coins can leave their owner with a gain when combined.

## What can a holding charge not stop?

The tables follow what the coins themselves can pay for. Now give the family another income. With a 4% return and a 5% charge its 10,000 coins end the year at 9,900. It spends £100 to buy back 100 coins at £1 each. After twenty years it has spent £2,000 and still owns a tenth of the network. A family with more to spend can buy a larger share each year.

**Could the charge make coins cheaper to buy and leave compounding intact?**

Suppose all 100,000 coins are staked and users pay £4,000 a year in real-valued fees. At £1 a coin that £100,000 valuation implies investors require a **4% net return**. Now introduce a 5% annual holding charge. If the price fell only to 80p (£80,000 total value), the £4,000 of fees would buy 5,000 coins (5% gross), leaving a 0% net return—well below what investors require elsewhere.

If marginal buyers still require a 4% net return on capital invested in the coin, the price must fall until gross coin yield minus 5% demurrage equals 4%—a **9% gross yield**. Total market value drops to £4,000 ÷ 0.09, about £44,444 (roughly **44.4p per coin**, a **55.6% fall**). At 44.4p, £4,000 buys 9,000 coins a year. A new buyer holding 10,000 coins (10%) receives 900 fee coins, pays 500 coins in demurrage and **still nets +400 coins (+4% a year in ownership share)**—the exact compounding rate the charge was meant to stop! Worse, the pound value of staked collateral securing the network has fallen by more than half, while non-staking working balances pay the full 5% charge.

Nothing fixes the price at 44.4p if non-yield monetary or payment demand holds the price higher, or if the original 4% was a pure excess rent on liquid money rather than a market-clearing return on capital. And if rewards are capped in **coins** rather than priced in pounds, a lower coin price cannot scale up coin receipts. The lesson is sharp: **where passive coinholders receive real-valued fees or ordering rents, demurrage cannot stop new buyers from compounding in equilibrium.** Remove those passive cash flows directly at the protocol layer (by burning base fees and ordering rents or routing them to the treasury so stakers earn only competitive pay for work and genuine slashing risk) before relying on a holding charge.

| How a share can grow | What the charge does | What else is needed |
| --- | --- | --- |
| Real-valued fees or ordering rents paid to stakers | Capitalises into a lower coin price and can leave new buyers compounding at the same rate | Remove passive cash flows at the protocol layer (burn or treasury capture of base fees and ordering rents) |
| Coin-capped returns or pure monetary holding advantage | Stops coin-unit growth when the rate matches the remaining passive advantage and non-yield demand supports price | Repeat the test as prices, rewards and security budgets change |
| Income earned elsewhere | Makes a large share cost something every year without limiting its size | Limits on the votes one owner can direct, open entry and [review of purchases of rivals](who-should-own-the-network.md#how-can-control-of-infrastructure-be-limited) |
| Payments from the treasury | Nothing, if the owner wins them back | Competitive awards that beneficiaries do not decide |
| Charges in pounds for a directory or gateway | Nothing | [Equal access terms](who-should-own-the-network.md#could-the-owner-afford-its-own-access-price) or a different controller |

A charge that continues to exceed the return after prices, contracts and discounts adjust can force the family to find income elsewhere to keep its share. If those adjustments restore the full return, that conclusion falls away. A cap on each account's balance would be easy to avoid by opening more accounts. A cap on each owner needs a reliable way to identify them. Where a large share gives power over other people, limit that power directly.

## Which remedy reaches the advantage?

* **Remove avoidable privileges and passive fee rents first.** Invite competing bids for the work, end automatic bonuses as agreements expire, redirect excess base fees and transaction-ordering rents away from passive holders (through fee burning or treasury capture), price guarantees and open entry. If withholding coins is the problem, compare smaller pledges, other security and settlement in existing money. A veto over entry needs a change in [who decides](../governance-and-exit/who-can-change-the-rules.md).
* **Use predictable demurrage or capped issuance where a lasting advantage survives and can be curbed fairly.** For a non-money network coin, compare [capped issuance to the treasury](../web3-network-coins/the-case-for-demurrage.md#would-issuing-coins-achieve-as-much), which delivers the same share dispersion without breaking balance-invariant contracts. Apply direct balance charges at the lowest effective rate mainly where the coin serves as shared money or where coin-capped passive advantages persist, charging equivalent balances once and protecting essential reserves. Allow a discount only for useful extra service at a competitive cost and only if the combined terms prevent a lasting low-risk surplus from ownership.
* **Follow the proceeds.** A uniform deduction followed by destroying the coins leaves each owner's share unchanged at collection. A family that pays 10% of the charge and receives 30% of the spending can increase its share. Separate a competitive payment for work from a protected claim to contracts. Give independent suppliers a chance to compete and users the power to [challenge awards](../web3-network-coins/recommended-demurrage-implementation.md#who-controls-the-proceeds).
* **Test the alternative at zero.** Prefer it if the advantage is durably removed another way or collection does more harm, for example by driving small firms into a sole dealer's hands. Keep checking guarantees and access to credit. A charge that falls only on the people least able to switch can accelerate consolidation.

Suppose the family sells every coin and buys the directory outright. The buyer of its coins now pays the charge. The family can still demand a payment every time a shop changes provider. That is a reason to [regulate access or move control of the directory](who-should-own-the-network.md#when-is-a-transfer-of-ownership-justified). Count a move from coins into control of essential infrastructure when judging whether the policy worked.

Suppose superintelligence makes checking transfers almost free. If the remaining income goes automatically to the owners of the coins or the one directory everyone uses, [cheap operation can leave them with more to reinvest](what-could-superintelligence-change.md#who-keeps-the-saving-when-operation-is-cheap). [Review the charge](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md#what-changes-under-a-common-rule) against those rights independently of the operating budget.
