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

A charge on the amount held for the time it is held is called **demurrage**. Suppose the standard rate is 5% a year. A discount for staking reduces it by one percentage point. Another for guaranteeing payments takes it down to 3%. Both services could be valuable. Together the discounts leave the owner with 4% − 3% = 1% a year.

Start with 10,000 of a fixed 100,000 coins. Other users pay the rewards and the treasury spends all it collects with other people. Calculate both payments on each year's opening balance, settle at year end and reinvest the difference. Assume unchanged prices and no other dealings by the family.

| Terms on the family's coins | After one year | Share after twenty years |
| --- | ---: | ---: |
| Earn 4%, pay nothing | 10,400 | 21.91% |
| Earn 4%, pay 3% | 10,100 | 12.20% |
| Earn 4%, pay 4% | 10,000 | 10.00% |
| Earn 4%, pay 5% | 9,900 | 8.18% |
| Leave idle, pay 5% | 9,500 | 3.58% |

For the second row, multiply 10,000 by 1.01 twenty times and divide by 100,000. In the first row the family more than doubles its original share. With both discounts it can still increase its share. With neither, staking leaves it 400 coins better off in year one than keeping the money idle. Providing a useful service can remain worthwhile even when ownership costs something overall.

The fault lies in the standard rate. Set it at 6% and the same two discounts leave the family paying 4%. The network rewards both services and the family's share stays at 10%. [Choose the reduced rate first](../web3-network-coins/recommended-demurrage-implementation.md#set-the-rate-and-the-fees-together), then set the standard rate above it.

At 4% the family keeps its balance indefinitely. That may be sufficient if growth alone was the problem. Where a protected position is as readily spendable as money and indefinite retention itself confers power, aim for a small remaining cost. Test the burden on people keeping money for a wage bill, illness or an emergency. These rates illustrate a boundary. Setting a rate requires [actual bills and alternatives](../web3-network-coins/recommended-demurrage-implementation.md#set-the-rate-and-the-fees-together).

## Who would keep paying?

The table does not need total fees to grow. If all 100,000 coins are staked and share a fixed 4,000 coins a year, the return stays at 4%. The family's 400 coins a year become about 876 after twenty years because its larger share displaces other holders' share of the same pool. The return falls if total fees drop, if competing suppliers bid the reward down or, where some coins started unstaked, if more of them are staked. If any holder can underbid the family, find out why the price stays at 4%. A rule promising a percentage to every qualifying holder, a minimum holding beyond most people's reach or a guarantee available through a single intermediary could explain the difference. Price the same service without that privilege.

If everyone receives and retains the same proportional issue of new coins, balances grow while shares stay constant. If smaller holders have to sell to live, the ability to reinvest still matters. [Trace what each group buys and sells](../web3-network-coins/responsibilities-goals-and-constraints.md#can-ownership-grow-without-a-new-contribution). Deduct debts. Count purchases outside the network too. If prices of goods fall 3%, even 9,900 coins buy about 10,206 baskets previously priced at one coin each.

**Does staking make the rich richer by itself?**

Researchers have reached different answers because they start from different conditions.

* [Fanti and colleagues](https://arxiv.org/abs/1809.07468) model a system where each reward raises the winner's chance of earning the next. If rewards are large compared with the coins already staked, luck alone can push one owner's share far from where it began.
* [Roşu and Saleh](https://ideas.repec.org/p/ebg/heccah/1339.html) follow owners who keep all their rewards staked. Each owner's **expected** share stays where it started and the actual shares eventually settle. Trading does not disturb that result if investors care only about the average return.
* [Irresberger and Yang](https://ideas.repec.org/a/eee/ecolet/v229y2023ics0165176523002446.html) examine who produces blocks on working networks. They attribute changes in concentration to investors entering and leaving, with no sign that large stakes compound disproportionately.

These findings weaken any claim that rewarding stake must concentrate ownership. If everyone stakes on the same terms, the average share goes nowhere. The family's gain comes from conditions outside that comparison. People who own no stake pay the fees, smaller holders get worse terms or have to sell their rewards to live, and somebody else carries the risk. [Stellar's former issuance](../web3-network-coins/supply-and-price-stability.md#can-holders-direct-issuance-towards-useful-work) shows terms of that kind at work. A holder with about 80% of the supply received about 98% of the new coins.

Control can also concentrate without anyone's own balance compounding, because staking pools and exchanges direct coins that belong to their customers. [Lido's pool alone held about 21% of staked ether in June 2026](../web3-network-coins/responsibilities-goals-and-constraints.md#how-many-independent-operators-are-there).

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

**Could the charge make coins cheaper to buy?**

Suppose all 100,000 coins are staked and users pay £4,000 a year in fees. At £1 a coin that is the 4% in the first table. Assume buyers insist on 4% because they could earn it elsewhere. Now introduce a 5% charge that the treasury spends with other people. If the price fell only to 80p, the fees would buy 5,000 coins. That 5% return would only cover the charge, so these buyers would stay away. The price has to fall until the return reaches 9%. The whole stock is then worth £4,000 ÷ 0.09, about £44,444, or 44.4p a coin. Someone who buys 10,000 coins at that price receives 900 a year, pays 500 and ends with 10,400. That is the same gain in share as before the charge.

Issuing [the equivalent to the treasury](../web3-network-coins/the-case-for-demurrage.md#would-issuing-coins-achieve-as-much) has the same limit. It takes about 5,263 new coins. The price ends the year near 42.2p, the fees buy more coins and the same buyer again finishes with 10.4% of the stock.

The fall in price is a one-off loss for whoever owned the coins when the charge was announced. It also reduces the value of the stake [protecting the network](../web3-network-coins/responsibilities-goals-and-constraints.md#how-much-independence-does-committed-stake-buy). If the 4% is an ordinary return for risk, buyers were never enjoying a privilege that a charge should remove.

Nothing fixes the price at 44.4p. If people also hold the coin to make payments, it may fall less. If fees are set in coins, the return stays at 4% whatever the price. Remove passive income at its source first, then check the reward again once the price has settled. A rate that looks sufficient on the day it is chosen may no longer be.

| How a share can grow | What the charge does | What else is needed |
| --- | --- | --- |
| Fees or income from ordering transactions that reaches passive holders | Can lower the coin price until later buyers gain share as before | [Send the income to the treasury](#does-destroying-fees-remove-the-passive-gain) and spend it on work by others |
| Other low-risk returns on the coins | Stops growth if the rate at least matches the return left after discounts and growth in the total supply | Repeat the test as prices, rewards and supply change |
| Income earned elsewhere | Makes a large share cost something every year without limiting its size | Limits on the votes one owner can direct, open entry and [review of purchases of rivals](who-should-own-the-network.md#how-can-control-of-infrastructure-be-limited) |
| Payments from the treasury | Nothing, if the owner wins them back | Competitive awards that beneficiaries do not decide |
| Charges in pounds for a directory or gateway | Nothing | [Equal access terms](who-should-own-the-network.md#could-the-owner-afford-its-own-access-price) or a different controller |

A charge that continues to exceed the return after prices, contracts and discounts adjust can force the family to find income elsewhere to keep its share. If those adjustments restore the full return, that conclusion falls away. A cap on each account's balance would be easy to avoid by opening more accounts. A cap on each owner needs a reliable way to identify them. Where a large share gives power over other people, limit that power directly.

## Does destroying fees remove the passive gain?

Suppose other users pay fees worth 4% of all coins each year beyond what the operators need for their work. The family again starts with 10,000 of 100,000 coins and makes no other dealings.

| What happens to the extra fees | Family's coins after one year | Total coins | Family's share | Share after twenty years |
| --- | ---: | ---: | ---: | ---: |
| Paid to holders in proportion to their coins | 10,400 | 100,000 | 10.40% | 21.91% |
| Destroyed | 10,000 | 96,000 | 10.42% | 22.62% |
| Spent by the treasury on work by others | 10,000 | 100,000 | 10.00% | 10.00% |

Destroying fees, often called **burning**, stops operators profiting from a crowded network. The gain passes to everyone who holds the coin instead, and the family's share grows slightly faster than if it had been paid. Spending the same income on work by others leaves the share where it started and can replace other funding.

The treasury has a weakness of its own. Someone has to control the spending, and a family that wins the contracts [can take the gain back](#who-receives-the-charge). Destroying the fees needs no budget holder. Compare it where nobody can be trusted with the money, and count the gain to holders as its cost. Destroying a holding charge is a separate case. It takes the same fraction from every balance, so shares stay as they were.

## Which remedy reaches the advantage?

* **Remove avoidable privileges first.** Invite competing bids for the work, end automatic bonuses as agreements expire, send passive fee and ordering income to the treasury, price guarantees and open entry. If withholding coins is the problem, compare smaller pledges, other security and settlement in existing money. A veto over entry needs a change in [who decides](../governance-and-exit/who-can-change-the-rules.md). For a coin used only to secure the service, these changes may be enough.
* **Use predictable demurrage where a lasting advantage survives and the charge can curb it fairly.** Apply the [lowest effective rate](../web3-network-coins/recommended-demurrage-implementation.md#set-the-rate-and-the-fees-together) even if fees already pay for the service. Set the standard rate high enough that discounts for useful extra service still leave no lasting low-risk surplus from ownership. Include coins required only for processing, collateral or staking. Charge equivalent balances once and protect essential reserves. [Issuing coins to the treasury](../web3-network-coins/the-case-for-demurrage.md#would-issuing-coins-achieve-as-much) is a stopgap for an existing network that cannot yet upgrade its contracts.
* **Follow the proceeds.** A uniform deduction followed by destroying the coins leaves each owner's share unchanged at collection. A family that pays 10% of the charge and receives 30% of the spending can increase its share. Separate a competitive payment for work from a protected claim to contracts. Give independent suppliers a chance to compete and users the power to [challenge awards](../web3-network-coins/recommended-demurrage-implementation.md#who-controls-the-proceeds).
* **Test the alternative at zero.** Prefer it if the advantage is durably removed another way or collection does more harm, for example by driving small firms into a sole dealer's hands. Keep checking guarantees and access to credit. A charge that falls only on the people least able to switch can accelerate consolidation.

Suppose the family sells every coin and buys the directory outright. The buyer of its coins now pays the charge. The family can still demand a payment every time a shop changes provider. That is a reason to [regulate access or move control of the directory](who-should-own-the-network.md#when-is-a-transfer-of-ownership-justified). Count a move from coins into control of essential infrastructure when judging whether the policy worked.

Suppose superintelligence makes checking transfers almost free. If the remaining income goes automatically to the owners of the coins or the one directory everyone uses, [cheap operation can leave them with more to reinvest](what-could-superintelligence-change.md#who-keeps-the-saving-when-operation-is-cheap). [Review the charge](../web3-network-coins/how-to-pilot-review-and-stop-a-holding-charge.md#what-changes-under-a-common-rule) against those rights independently of the operating budget.
