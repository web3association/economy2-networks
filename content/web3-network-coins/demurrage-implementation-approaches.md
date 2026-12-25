---
description: "Compare expiry, rewards and a balance charge, then work out what the treasury can spend and what the holder can transfer."
---

# Methods of collecting holding charges

A coin can expire, a balance can shrink gradually or the network can reward people who provide a service. Only some of these rules give the network funds to pay its operators. A fall in the number of coins in a wallet also leaves open how much each remaining coin will buy.

Ask whether a holder can still [buy a larger share of the network](../choosing-a-network/can-ownership-pay-for-more-ownership.md) by reinvesting rewards after the charge. Expiring every holding in the same proportion leaves relative shares unchanged if the units simply disappear. Reissuing units to other people, paying independent suppliers and giving the units back to earlier holders have different effects.

Suppose a group of bakeries wants to keep its payment service available through a quiet winter. Who will pay for the service? How many coins can the mill collect on a contract due in spring? A useful funding rule must answer both questions. It should also let the mill accept a coin from any bakery on the same terms. That interchangeability is called fungibility.

## Coin expiry

A voucher that expires at the end of winter can bring forward purchases when the bakeries have spare capacity. The issuer can promise winter bread without promising summer bread. For a limited promotion that may be exactly the point. For a coin used throughout the year, a buyer handed the last winter voucher may have no time left to use it.

Suppose two coins each buy a loaf today. One expires tonight and the other next month. A baker who must pay the mill tomorrow has a reason to accept only the second or demand a discount on the first. Wallets must select which coins to spend. Lenders, exchanges and contracts must keep track of dates. A pledge can disappear before the debt falls due.

Giving every unit the same expiry preserves interchangeability until the deadline. It also concentrates the rush to use the entire stock and can leave no working balance for the next morning. Resetting expiry on transfer allows two accounts under common control to keep renewing the coins without trading. Requiring proof of a genuine sale introduces disputes about which payments qualify.

Charging for renewal can preserve claims beyond the deadline. With automatic renewal and a proportional charge, the arrangement begins to resemble a periodic deduction. Manual renewal makes a missed reminder potentially more costly than a year of charges. Letting claims lapse releases the issuer from obligations. Operators still need a separate agreement to get paid.

## Incentivised activity

A network can pay for an outcome directly. If traders cannot convert coins before the market closes, offer a contract to quote a firm price for stated amounts until closing time. Test the quotes with real orders. This can address the missing service without changing the balance of every other user.

Holders outside the contract keep the same number of coins unless another rule changes them. How the network pays for the contract affects everyone.

* A grant pays until the allocation runs out. Establish what happens to the service afterwards.
* Fees or subscriptions shift the cost to users or members. Check who can still join.
* New coins reduce the share of the enlarged stock held by anyone receiving none of the issue. A suitably sized issue can give operators [the same ownership share as a uniform deduction](can-a-coin-keep-the-service-running.md#could-issuing-coins-do-the-same-job). Fixed debts and account balances behave differently.
* A discount against an existing holding charge rewards a holder through forgone revenue. Compare the cost of that reduction with the cheapest credible bid for the same additional work.

Rewards based on transaction counts can pay the same person to move coins back and forth. Paying for deposits in a market can attract liquidity that disappears before buyers arrive. A payment for successful conversion under specified conditions is easier to evaluate, though a supplier might still select only the easiest orders. Include refusals, stressed periods and independent test orders.

## Periodic holding charge

A recurring percentage deduction on balances is also called demurrage or a holding charge. Some related topics call it a network coin tax. Here it is a network rule that leaves open who approves it, who gets the proceeds and whether any public authority has a claim on them.

Two other tools are easy to confuse with it. A storage fee, sometimes called **state rent**, charges for the space an account takes up on the ledger whatever its balance. [Issuing coins to the treasury](the-case-for-demurrage.md#would-issuing-coins-achieve-as-much) can move the same share of ownership without changing the number of coins in anyone's account. It forces the supply to grow and can reward useful activity only by paying holders more new coins.

**Proportional treatment**

At a simple 3% a year on time-weighted balances, a wallet averaging 1,000 coins owes 30. Another averaging a million owes 30,000. A flat 30-coin charge would consume a balance of 30 and hardly affect a large one. A fee per account could also reward the use of intermediaries that pool balances. An uncapped percentage gives the same total on one balance of 1,000 or ten balances of 100 at the same rate and duration, before rounding.

Exempting the first 100 coins per account could protect small reserves. It would also let someone divide 1,000 coins across ten accounts and pay nothing. An allowance for each organisation has a similar weakness, because a firm can split itself to claim several. For businesses, compare prompt payment, short-term working capital or a rebate on wages actually paid. Someone has to check the payroll, since a ledger cannot see what a payment was for.

One allowance per person would require a way to recognise the same person across providers and protect that information. An equal payment to each person needs the same check. It is usually the better choice if it can be funded and arrive on time, because it also helps people with little or no balance to exempt. Compare a separate subsidy for essential payments if the need is access to the service.

A percentage on **idle** balances alone needs a definition of idleness. If one monthly transfer exempts the whole balance, a payment of a fraction of a coin may protect a million. A charge on time held avoids that particular test. Any discount for a service needs its [own qualification rules](recommended-demurrage-implementation.md#qualification-rules).

**Applying the charge to wallets and smart contracts**

Where the charge applies, assess the underlying balance once. A smart contract is a program that can hold coins and apply agreed rules. Exempting every contract would let someone avoid the charge by using a program as a wallet. Charging both the coins in a contract and a receipt for the very same coins can double the bill.

A custodian may hold 1,000 coins for ten people. If it promises each person 100 on demand and loses 30 of the total through the charge, it needs a way to replace 30. It could promise each person 97 after a year, levy separate fees or use income of its own. Show the promise and the funding beside the displayed balance.

## When is the charge due?

Distinguish when the liability builds up, when the holder sees a deduction and when the treasury can spend the money. An annual bill based on daily balances can reflect a whole year fairly. A daily snapshot taken at a predictable instant can repeatedly charge the wrong person.

Suppose Bob pays the mill just before each snapshot and the mill settles with the driver just afterwards. The mill may pay the entire charge despite holding the coins only briefly. On a fully covered network a transfer between two ordinary wallets at the same snapshot cannot reduce the total bill. It can move the bill to someone else. If the recipient is exempt, it can reduce the bill too.

**A bill based on time held**

For a simple annual assessment, multiply each balance by its fraction of the year, add the results and multiply by the rate. Take a year divided into twelve equal months. Holding 1,000 coins for three months and 200 for nine gives 1,000 × ¼ + 200 × ¾ = 400 coin-years. At 3% the bill is 12. If the holder spent 800 at the end of month three, the account must still cover the 7.50 already due on the original balance and a further 4.50 on the 200.

The calculation assumes the account pays at year end and the 200 remains on the books until then. The wallet can reserve 7.50 from spending immediately. If it instead deducts 7.50 when the holder pays, only 192.50 remains to assess. The second part of the bill falls to 192.50 × ¾ × 3%, about 4.33. Making each transfer trigger an early deduction can change the bill. Use fixed settlement dates for the simple assessment and settle earlier on exit. State whether a reserved amount still attracts the charge. Repeatedly closing an account and opening another can still bring deductions forward. Check how much the timing difference costs before choosing this rule.

**A deduction from the remaining balance**

For a deduction from the remaining balance, an **effective annual rate** of 3% means an untouched 1,000 becomes 970 in a year. After a fraction of a year, raise 0.97 to that fraction and multiply by the opening balance.

* At six months the holder has 1,000 × √0.97, about 984.89.
* Use the unrounded balance for the next six months and the result is 970.
* Deducting 3% ÷ 12 every month instead leaves 1,000 × 0.9975¹², about 970.41. Those are different contracts.

What if the holder pays the mill 400 at six months? Keep full precision until the end. The mill has 400 × √0.97, about 393.95, after a further six months. The payer has (1,000 × √0.97 − 400) × √0.97, about 576.05. Together they hold 970, just as if the transfer had never happened. This works because the two half-year factors multiply to the full-year factor and both accounts face the same rule. At different rates the destination changes the bill.

For either rule publish how to count days, when a transfer changes hands and how to handle changes in eligibility. Carry fractions smaller than the smallest spendable unit forward. Define where any remainder goes when an account closes. Test that reading the balance each day or splitting a payment at the same instant leaves the same total within a stated rounding bound.

## When can operators spend the proceeds?

With a fixed supply the treasury gains exactly the units deducted. A deduction from its own reserve and repayment to itself create no income. If the treasury alone is exempt and keeps half the stock, only half remains to charge. Spending on useful work puts coins back in others' hands. If recipients are charged again later, count only the time they hold the coins.

A network can calculate charges when an account is next used. That saves repeated work on inactive balances. If the treasury only gets paid at that point, long-dormant balances can generate a large paper receivable while operators go unpaid. A different design credits the treasury as the liability arises and reduces what wallets can spend by the corresponding amount. It must reconcile the total credited with the deductions from individual accounts without taking the money again when the account is used.

One way to do this at scale is to keep a running total for all accounts on the same effective rate. In the mill example the network can reduce that total from 1,000 to 1,000 × √0.97 at six months and credit the difference to the treasury in one operation. A transfer within the group leaves the total intact. A payment into or out of the group changes the amount subject to the next reduction. Store the last update time for each account so the wallet can work out its part of the total on demand.

Reconcile the example at year end. With no further payments the two accounts have 970 and the treasury has 30. If the treasury pays out its first six months' receipts immediately to another charged account, the balance subject to the next deduction returns to 1,000. The second collection is again about 15.11. Using unrounded amounts, annual receipts are now 2 × 1,000 × (1 − √0.97), about 30.23. Spending receipts as soon as they arise would bring them close to 1,000 × (−ln 0.97), about 30.46. The supplier also pays on what it received. Account for these payments, changes of rate and rounding before treating the treasury credit as spendable. A discrepancy of less than one small unit per wallet can still add up across millions of wallets.

A single running total works while everyone faces the same rule. Each discount needs a total of its own. Changes of rate, paused accounts and ledgers that record separate coins instead of balances need extra handling too. Build and test that work before launch.

**Removing collected coins from supply**

Burning permanently removes the deducted units. Take a stock of one million and a holder with 100,000. Burn 1% from every balance on one date. The holder now has 99,000 of 990,000, still 10%. At unchanged total market value the price per coin would rise enough to leave the holder's position unchanged in value too. The actual price depends on demand. The treasury receives nothing for the winter service.

Burning can be paired with new issuance. [Freicoin's account of its design](https://freico.in/about/) describes an ongoing reward for miners, the operators who use computing power to produce blocks, to replace coins removed through demurrage. Replacing exactly the number removed on the same date would reproduce a direct payment to those operators. A reward set independently can differ from the amount removed. A continuing reward in coins still leaves open how much computing power those coins will buy.

[Circles' protocol guide](https://aboutcircles.github.io/circles-contracts-v2/candidate-stable/advanced-topics/inflation-demurrage/) describes daily reductions equivalent to 7% a year, calculation on demand and burning alongside continuing personal issuance. It also describes a representation in which existing units stay fixed and the number of units issued per hour grows. Users need to know which unit a contract promises. This is a working design reference for accounting. It gives no estimate of a sustainable treasury charge on a network coin.

## What can a holder predict?

Publishing a rate lets Bob quote a price for spring delivery if he knows the settlement date, the basis of the charge and what changes are possible before payment. It cannot tell him how much flour each coin will buy. A variable rate can respond to changing demand but forces an agreement about who bears a rise. An announced ceiling, protected existing terms and a right to leave before new terms apply are especially valuable for long commitments.

## Comparing the approaches

Use expiry for a genuinely time-limited entitlement. Pay for a specific service directly when the obstacle is missing supply and the work can be contracted. Compare fees, subscriptions and issuance when funding is the only problem.

Where charging for the time people control a balance has a separate justification, a proportional deduction preserves a common unit and avoids disputes about which trades count as activity. Transferring the proceeds to a treasury can fund work on a fixed supply. Its case depends on [who actually pays](who-pays-under-holding-charges-and-transaction-fees.md), [what keeps the coin in demand](stable-demand-incentives-and-network-effects/README.md) and whether the network can honour contracts through a change of rules.
