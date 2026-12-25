---
description: "Which rules belong to the shared network, which promises belong to issuers and who bears a loss when one fails."
---

# Responsibilities of Web3 networks and token issuers

Bob pays a mill with a token redeemable for pounds. A wallet provider pays the network fee in a separate coin. The transfer settles on the ledger and the mill asks for pounds. Who owes the money?

Start with the party that made each promise. The network operators maintain the record under common rules. The wallet provider supplies the fee asset on agreed terms. The issuer owes whatever its redemption terms promise to an eligible holder. If an intermediary promised the mill an immediate bank credit, that intermediary also has an obligation. One company could perform several roles. Separating them makes it possible to see which failure a change of provider can solve.

| Decision | Who needs to agree? | What an affected user should be able to establish |
| --- | --- | --- |
| Which transfer counts | Participants maintaining and relying on the ledger | The rule applied, the result and its finality |
| Who pays for processing | Operators, funders and users under the service terms | The full price, who receives it and who must keep working |
| Which asset discharges a debt | The parties to the agreement, subject to applicable rules | The amount due, the acceptable asset and the deadline |
| What backs a token | The issuer and anyone responsible for custody or guarantees | What the holder can obtain, from whom and when |
| Who covers a failure | Those providing guarantees, insurance, reserves or redress | The order of claims, limits on payment and any remaining exposure |

A decision needs a common answer among the people who would otherwise rely on incompatible results. A baker and a lender both need to know whether the same flour receipt is already pledged. A service for selling concert tickets on the same ledger has no reason to decide the grade of flour the mill must supply. Keep decisions with the smallest group that can carry them out and account for their effects on others.

## Should one provider guarantee the whole payment?

Splitting the work can let the mill change wallet without changing currency. It can also leave the mill chasing several firms that each say their part worked. Compare two offers for a £100 invoice. Assume both use the same network, the same token and the same 20p processing service.

* **Separate contracts.** The mill pays 20p for processing and normally collects £99.80 after costs. If it can get only £90 for the tokens by the deadline, it has £89.80.
* **One guarantee.** A provider promises £99.50 in the mill's bank account by the deadline once it accepts the instruction. In ordinary conditions it keeps 30p after paying the processor. When it collects only £90, it has to find £99.50 + £0.20 − £90 = £9.70 from elsewhere.

For every 100 sales the guarantee costs the mill an extra 100 × 30p = £30. It protects the mill against a £10 fall in receipts on each affected sale. At one shortfall per hundred the provider has £20 left before paying its own staff. At three it breaks even before those costs. At four it loses £10. If all 100 sales fall short together, even a provider that has already collected the discounted proceeds must find £970 more to pay the mills and processor. If it must pay first, it needs the full £9,970 until the proceeds arrive. The mill might still buy protection in the first case if a single shortfall would cause it to miss payroll.

The example assumes a permanent £10 loss. If the other £10 arrives tomorrow, the provider needs temporary funds and bears the cost of waiting. Check whether its guarantee still applies during a shared outage, whether it can refuse instructions just as trouble begins and how it would pay many mills together. A customer can have one accountable supplier while that supplier buys the service from several competing operators.

## Who owes the bakery a result?

Imagine a computing broker that guarantees access to a machine from midnight to five. The bakery pays £12. The machine runs the agreed software but an error in data supplied by the bakery leaves the forecast useless. If the supplier promised machine time and performed as agreed, a refund for an inaccurate forecast would charge it for a risk it never accepted. Now let the broker undertake to return a file by five and receive the correct inputs. The machine fails and the broker tells the bakery it can now deliver only at six. A record of £12 reaching the supplier answers none of the questions about the late delivery.

Let the bakery buy [a replacement for the missed job](../distributed-computing/can-a-different-provider-finish-the-job.md) for £18 in time to use it. With a refund from the original broker, the bakery spends £12 + £18 − £12 = £18. It is still £6 worse off than successful delivery. A broker guaranteeing replacement at the original price must also find the extra £6. Decide who can hire the replacement before an appeal is heard. After five, even £18 may no longer buy the promised result.

Now suppose three firms retain copies of an archive. Only the broker can tell the bakery where to find them and restore access. The broker closes. All three firms can still meet their storage contracts while the bakery loses access. [Practise recovery without the broker](../distributed-storage/can-i-afford-to-move-or-delete-my-records.md) and give a named provider responsibility for completing it. If one supplier already promises the full recovery, compare the cost of paying it for that guarantee with maintaining a second route independently.

## Network operation

Every participant relying on a ledger needs agreement about which updates count. They may also need a shared rule about how much processing a request can consume. They need not all buy equipment, employ staff or pay their suppliers in the same currency.

A consortium of named operators can agree to maintain the record for an annual payment from members. This gives operators a budget in the currency of their costs and users a contract to enforce. It also gives the members who renew those contracts influence over which operators can continue. If exclusion by that group is the problem the network exists to solve, the funding arrangement may reproduce it.

A coin issued under the protocol can pay an eligible operator that has no contract with the founders. This can make entry possible where an external payer would refuse. It helps only if operators can obtain equipment and labour with the proceeds. A single dealer who can refuse to convert all rewards could acquire much of the former payer's power. [Compare the need for a network coin](../web3-network-coins/role-and-necessity-of-the-network-coin.md) with what service contracts, independent sponsors or several dealers can provide.

## Paying for network usage

Suppose an operator needs 2p of revenue per request. Several payment arrangements can deliver it.

* **One fee asset.** A common coin simplifies checking that the required fee was supplied. The user or a sponsor needs access to that coin. If the protocol takes a fixed quantity, the pounds the operator obtains will vary.
* **Several accepted assets.** The network can accept selected tokens against a published price schedule. A stale quote of 2p for a token now worth 1p lets users consume the service for half the intended price. Someone must update the quotes, suspend failed assets and cover any gap while the schedule is wrong.
* **Operator choice.** An operator can offer to include requests for payment in assets it accepts. The offer affects access to that operator. Other participants can still agree on the resulting transaction if the common rules allow it. If each participant instead applies its own exchange rate when checking the validity of the same block, they could disagree over whether to accept it.
* **Sponsorship.** A wallet can take the user's preferred token and supply the common coin. This keeps conversion outside the shared rules. The wallet must still cover exchange costs, hold reserves and publish the conditions under which it will refuse a request.

A common unit for charging simplifies comparison. It leaves open which asset the customer tenders, which the protocol accepts and which the operator finally keeps. A 2p tariff that brings in enough over the year may still do a poor job of [allocating scarce space at a busy time](how-web3-networks-operate.md#paying-for-network-usage).

## Network governance

Separate decisions about accepting a transfer under today's rules, changing tomorrow's rules and spending the treasury. The ability to perform one task supplies at most part of the case for authority over another.

| Basis for a vote | Strongest case | Whose interests might be missed? |
| --- | --- | --- |
| Coins held or committed | Participants exposed to a loss in coin value can resist proposals that destroy it | Users who must pay high fees but hold very little, or whose votes an intermediary exercises |
| Fees or charges paid | Continuing customers have a say in the service they fund | Customers excluded by current prices and people whose payments go through a sponsor |
| Verified individuals | People with little wealth can count equally | Users unable or unwilling to prove eligibility through the chosen system |
| Named organisations | Members with clear duties can be held to an agreement | New entrants and smaller firms affected by a decision but outside the agreement |

Suppose a wallet pays the fees for 1,000 customers. Giving it one vote per pound paid can concentrate the influence of all 1,000 customers in one firm. Passing those votes through to customers requires a rule for who paid in substance, how to verify it and how to preserve privacy. If the firm receives much of the fee income back as an operator, it may also acquire votes more cheaply than an ordinary customer. Count its net cost.

A mixed arrangement can require approval from operators and affected users for a change that redistributes costs. Each group then has a veto. A time limit, an independent review and a defined rule for continuing essential service during disagreement become important. Compare this with a simpler contract specifying the permissible tariff and a route of appeal. A small, stable membership may get the same protection at lower cost. Check [who can actually implement a decision](../governance-and-exit/who-can-change-the-rules.md#who-can-get-a-decision-carried-out).

## Monetary policy

A national issuer could supply pound tokens while the protocol uses a separate coin for fees and operator commitments. The issuer can decide the terms on which it creates or cancels tokens independently of the number of network coins. The protocol can change its tariff without changing the number of pounds each token promises.

These choices interact. If a government promises to accept a token for a £100 bill but a holder must buy £4 of network services to deliver it, the holder needs £104 of spending power. The issuer can reimburse the £4, offer another route or require the holder to pay it. Each option moves the cost to someone. A country can keep its existing currency and banking system and test a new transfer service without changing national monetary policy.

Similarly, a charge on network coins funds a government only to the extent that the government is entitled to receipts it can use. A charge distributed to private operators does not by itself create public revenue. Taxing the same holdings again changes what users bear. Count each deduction and each payment separately.

## Medium of exchange

An asset becomes useful for payment when the next person accepts it on workable terms. Familiar prices, existing debts, tax obligations, ready conversion and confidence in the issuer can reinforce one another. Agreeing on a unit of account can do much of the work even when different parties deliver different assets.

Suppose the mill quotes £100 for flour. Bob can offer pounds, tokens redeemable for pounds or a quantity of network coins the mill is willing to accept. The mill might prefer one certain payment of £99 today to a promise of £100 after payroll falls due. The advantage belongs to the route that actually gets usable funds there in time.

## The limitations of one global medium of exchange

A shared payment asset can remove repeated conversions for traders who price and pay their suppliers in it. Several countries could also settle international trade in one asset while retaining their own currencies and interest rates. A stronger proposal is to replace those currencies with a common one. That makes quoted prices easier to compare and can support deep markets. If communities trade heavily with one another, face similar changes in demand and can share risks, those gains may exceed the value of different monetary policies.

Now suppose demand collapses in one region while producers in another are already at capacity. One common interest rate cannot be raised for one region and cut for the other at the same time. Different credit conditions can still transmit that rate differently. Fiscal transfers, insurance, movement of people and capital, and adjustments in local prices can also help. The case for separate monetary policies is stronger when those adjustments are costly or unreliable.

Separate currencies impose their own costs. A bakery borrowing in the mill's currency can owe more in its own units after an exchange-rate change. Smaller markets can make protection against that risk expensive. A community with little capacity to manage an issuer may prefer a common currency even when local conditions diverge.

The choice of ledger need not settle this debate. Different currencies can share a network and one currency can travel over several networks.

## The network coin as a medium of exchange

Paying directly in the network coin can save a conversion for a customer who already has it and a supplier who needs it. A supplier with costs in another currency may immediately sell it. If the price moves before that sale, one of the two parties or an intermediary must bear the difference.

A rule to steady the price of bread in coins could alter what operators receive or the value of their commitments. Before changing the supply of coins for all users, compare quoting the price in pounds and changing the coin amount at checkout. The latter leaves the buyer needing a reliable exchange rate but confines the choice to the parties making the sale.

## Tokens as media of exchange

A town can issue a token accepted for local services. A national issuer can supply a token redeemable through participating banks. A game can issue credits that can only be spent with the operator. Each can choose its own transfer limits, supply and redemption rules within the capabilities of the shared network.

The ability to create a rival token protects holders only if they can move their business and recover the value of existing claims. Someone owed 100 units of a failing token cannot discharge a rent bill by creating 100 units of a new one. A transition needs an exchange offer, an agreement to accept old balances or a settlement of losses. Where ordinary bank payments already do the job, a new token needs a reason to exist.

## Which balance should carry the charge?

Trace the money used for wages, sales, bills and settling debts. Suppose a community uses a pound token for all four and dealers hold the coin for a few seconds per payment. Charging dealers can change the price of access. It leaves the reward for keeping a pound balance untouched. If the token simply represents pounds set aside, reflect any charge on those pounds once. A token issuer introducing its own carrying cost must explain the separate obligation, identify the recipient and honour existing redemption terms. The network cannot change the pound by adjusting its coin.

Now suppose suppliers start quoting, accepting and keeping the native coin itself. Apply the [monetary rule](../web3-network-coins/the-case-for-demurrage.md#what-if-every-bill-is-already-paid) to that coin, including equivalent wallets. If both assets serve distinct communities as money, identify which asset backs each claim before applying either rule. A network can maintain a standing charge on its own shared money under an unchanged national currency.

## Store of value

The best asset for a payment due tomorrow may be a poor one for a commitment in five years. Bob needs both the number of units he will retain and their likely purchasing power when he spends them. A charge that reduces his units matters even with a stable price. A coin with no charge can still lose purchasing power.

A balance can look idle while serving as a reserve for payroll or emergencies. Lending the same funds to avoid a charge may leave them unavailable precisely when needed. Compare the return after deductions, the cost of converting back and the risk of delayed access. [A worked comparison of holding charges](network-coins-and-tokens.md#demurrage-and-relative-desirability) shows how a modest conversion cost changes the choice.

A proportional deduction from every balance leaves each holder's share of the remaining balances unchanged before redistribution. If the largest holder also receives most of the operator payments, its share can rise. [Trace the proceeds](../web3-network-coins/can-a-coin-keep-the-service-running.md#who-ends-up-with-the-coins) before crediting a policy with limiting concentration.

## Financial liquidity

A liquid market lets people obtain or sell the amount they need in time at an acceptable price. Lending a coin for six months can make funds available to a borrower while taking them out of the lender's immediate reach. Distinguish money available for payments, offers available in an exchange and funds available to lend.

Suppose ten assets need to trade with one another. A direct market for every pair requires 10 × 9 ÷ 2 = 45 markets. If one of the ten acts as an intermediary, nine markets connect the other assets to it. This can concentrate trading into deeper markets. A buyer exchanging two of the other assets must now make two trades.

For a sale worth £1,000, suppose a direct conversion costs 0.7% including fees and the effect of the order on the price. The buyer receives £993 of the target asset. If each trade through the intermediary costs 0.2%, the buyer receives £1,000 × 0.998 × 0.998, or about £996. If the second trade costs 1%, the buyer receives £998 × 0.99 = £988.02. The direct market now wins. Compare executable quotes for the same amount at the same time, including any [risk between the two trades](from-physical-exchange-to-web3-exchange.md#what-if-only-half-the-exchange-happens).

There is a further possibility. A dealer could quote Bob a single firm price and complete the two trades later, or offset his order against a customer going the other way. Bob gains certainty if the dealer honours the quote. The dealer needs working funds and bears any loss from a change of price. Seeing a direct quote tells Bob little about which markets the dealer needs to keep offering it.

## The network coin as global exchange liquidity

A coin that many operators already obtain and sell has a head start as an intermediary. A common trading pair can help a small token whose users could never sustain a direct market against every other asset. If turnover in the coin attracts more dealers, improved quotes may attract still more users.

A dealer supplying both sides of a trade may accumulate the falling asset as other traders sell it. A sudden movement in the network coin's price can therefore make many dealers withdraw or widen their quotes together. If every path relies on the same coin, a shock to that coin can interrupt trade between two otherwise sound tokens.

## Tokens as local financial liquidity

A community whose suppliers quote prices and keep reserves in a national token may get better quotes directly against that token. A widely accepted token can also connect markets across countries. The strongest intermediary need not be the asset used for network fees.

Keep a direct market where repeated business justifies it, use an intermediary for less common pairs and compare the cost of maintaining an independent alternative during disruption. Before subsidising an exchange, check [how much additional trading capacity a reward buys](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md). A large deposit withdrawn at the first sign of difficulty may offer little protection when demand is greatest.

## Contract collateral

Collateral is an asset pledged to meet a particular obligation if the responsible party fails. A seller can post a deposit that pays a buyer if an agreed delivery is missed. A lender can require assets it may sell after a default. The assets must be accessible, and someone must establish that the condition for taking them has been met.

Suppose a supplier promises compensation of £100 and pledges assets worth £150. A 30% price fall leaves £105. Selling costs £8, leaving £97 and a £3 shortfall. To cover the promise under those same assumptions the initial pledge would need to be at least (£100 + £8) ÷ 0.70, approximately £154.29. A longer delay or a larger forced sale could require more. The margin here covers only the stated fall and cost.

A larger pledge can exclude an otherwise reliable supplier who cannot tie up the funds. Compare insurance, staged deliveries, payment after inspection or a smaller first order. If the only realistic loss on a failed delivery is £10, requiring £150 of assets may impose more cost than protection.

## The network coin as contract collateral

A network coin can be easy for a program to hold and release without asking an external issuer. It is a stronger candidate when the obligation itself is in coins and there are several reliable routes to transfer them. The case weakens when the obligation is in pounds and the same event that causes default also reduces the coin's pound price.

A pledge can also compete with spending or staking requirements. A lender considering a claim on coins already committed to operating the network needs to know when they can be withdrawn and whose claim comes first. A penalty for operator misconduct can reduce what is left for the lender.

## Tokens as contract collateral

A redeemable pound token can better match a pound obligation if the creditor is eligible to redeem it promptly. A freeze on the debtor's address, a failing issuer or a delay in redemption can still prevent recovery. A supplier's own promise to pay is especially weak security for a debt owed by that supplier.

Consider a receipt for a share of a trading pool. It can give its owner access to income from trades while also serving as collateral. The creditor can realise only what that share yields on withdrawal, after prior claims and costs. A pool worth £150 with a senior claim of £80 leaves at most £70 for a second creditor before selling costs. Recording both the pool assets and the receipt as independent protection would count the same value twice.

## Responsibility and the consequences of failure

Adopt a common rule for validity, ordering and the evidence needed to settle a transfer. Give operators a funded obligation or a reward they can use. Prefer a separate issuer for a community's redemption promise where holders can identify and enforce that promise independently. Choose trading and collateral assets by the cost and reliability of obtaining what is owed in adverse conditions.

Combining roles can save work. A network serving a single cooperative whose members all accept its credit might need only one balance for fees and purchases. Separate the roles when a failure in one would interrupt an essential service for people who had no reason to take that risk. A common register alone does little to separate losses.

## Can a failure cross the boundary?

An unavailable wallet may leave the holder able to pay through another provider. An unavailable ledger can block both providers. A solvent issuer could offer emergency redemption against a separate register, provided it can prevent duplicate payments or fund any resulting loss. Conversely, the ledger can keep operating while the issuer can no longer redeem.

Consider the [March 2023 disruption to USDC](../evidence-and-adoption/what-real-networks-show.md#can-the-record-work-while-the-payment-asset-fails). A [Federal Reserve study of issuance, redemption and trading](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) follows what happened to another token, Dai. A facility intended to keep Dai near a dollar accepted USDC for newly issued Dai one for one. When USDC traded below a dollar and Dai still fetched more, exchanging discounted USDC for Dai and selling the Dai could pay. Traders reached the facility's daily limit of 950 million USDC.

The arrangement offered an exit to USDC holders and brought the exposure into Dai. Borrowers could buy cheaper Dai to repay loans and release collateral, removing Dai from circulation. Yet each new exchange through the facility put more Dai back into circulation against the very asset people were trying to sell. Dai also traded below a dollar even though the researchers judged the value of its total collateral still exceeded its obligations. The study identifies a concrete route for transmission. It cannot establish exactly what either price would have been had the facility been absent.

A lower limit could have reduced Dai's exposure while leaving more USDC holders looking for buyers elsewhere. Suspending the exchange would also have withdrawn a mechanism normally supporting the price. Before relying on an independent fallback, identify the common banks, dealers, guarantees and exchange promises on which it depends. Test what holders can actually obtain if the largest of those fails.
