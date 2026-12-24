---
description: "When a native coin lets independent operators earn, what it costs and how to test whether an existing asset can do the job."
---

# When does a network need its own coin?

Bob's bakery pays 10p to send an instruction. An operator must cover the cost of recording it. Neither necessarily needs a new currency.

A [network coin](../web3-networks/network-coins-and-tokens.md) is a unit the protocol uses to run the service. A network might recognise an existing asset for that purpose. Issuing its own coin has a stronger case where an outside authority can block payments or shield an operator from a penalty. A bank might refuse to pay a new operator. It might also refuse to release an operator's deposit to someone with a valid claim. The coin only solves the first problem if the operator can also use what it earns.

Start with a service that people need. Decide [who should keep its record](../choosing-a-network/who-should-keep-the-record.md) before choosing how to pay them. An existing network might already do the work. An application using it can pay its fees without creating another coin.

## What would fail if the coin disappeared?

Keep the same operators, rights to join, records and service standards. Pay in existing money, replace the coin deposit with a refundable bond and give users a choice of payment providers. Which promise can the network no longer keep?

* A [social network](../social-media-networks/who-pays-to-keep-the-social-network-open.md) can carry a post between independent hosts paid by their customers. If only one dealer supplies a coin required for delivery, that dealer could block a post by refusing to sell. If funding a common directory is the only gap, compare pooled purchases of that service.
* A [marketplace](../commerce-networks/who-refunds-the-buyer-when-an-order-fails.md) might keep a seller's deposit to cover refunds. If an independent custodian can settle claims under the agreed rules and a second can replace it, a deposit in the buyer's currency avoids needing to sell a volatile asset precisely when an order fails.
* A payment network that admits competing operators may still depend on one institution to settle their earnings. If that institution can prevent a rival from earning at all, a coin that operators can obtain and spend without it can change who is able to offer a service. This also underpins one of the strongest modern cases for open Web3 rails under [superintelligence](../choosing-a-network/what-could-superintelligence-change.md): **automated software agents** cannot easily open traditional bank accounts, yet need programmable, sub-penny machine-to-machine payments with revocable [spending limits](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md). Even there, test using an existing network's coin or a layer-2 service first before issuing a new coin.

**Can independent providers enforce their bargain?**

Suppose several services will pay any provider that meets a public test for keeping a copy of an archive. Each provider must post a deposit and can lose it for failing specified checks. If a consortium of incumbent hosts must approve each deposit and payment, it can exclude a cheaper supplier without ever challenging its results.

A shared ledger could accept a newcomer's deposit, check the agreed evidence, credit the reward and enforce a loss without asking those hosts. With a native coin the protocol itself can settle payment and enforce the deposit. This removes the need to get a separate issuer to honour either decision. This case is strongest where suitable existing assets share that veto, participants can actually obtain and use the coin independently and suppliers have no control over who may submit evidence. A common buyer purchasing capacity under open tender or a contract on an existing network might deliver all three benefits at lower cost.

[Filecoin's design for provider commitments](https://spec.filecoin.io/systems/filecoin_mining/miner_collaterals/) puts both an initial pledge and some rewards at risk. [Akash describes providers committing its coin during active bids and leases](https://akash.network/docs/learn/core-concepts/providers-leases/). These are ways to tie a balance to a supplier's undertaking. Neither tells us how much protection a particular customer can obtain, whether another asset would work as well or how to settle a disagreement over [the quality of a computing result](../distributed-computing/what-computing-work-should-earn-a-payment.md).

## The role of the network coin

Five decisions often get bundled together. Separating them makes it possible to replace one arrangement without losing the others.

| Decision | One possible use of a coin | Another way to do it |
| --- | --- | --- |
| How much work can each request use? | Buy units of processing capacity with the coin | Meter work and draw down a prepaid allowance |
| Who pays the operator? | Pay a fee or issue coins when a verifiable task is complete | Invoice members, sell capacity or contract with several sponsors |
| Who can settle competing versions of the record? | Give weight to coins put at risk | Use named independent operators or require evidence of computational work |
| Who changes the rules? | Ask holders to vote | Give affected users and operators separate approval rights |
| How do traders exchange assets? | Use the coin as an intermediate asset | Trade directly or use an existing asset accepted by both sides |

A bakery can pay its mill in pounds, use a service priced in units of computation and have an intermediary pay a network fee in a third unit. The mill needs to know what it will receive and when it can spend it. The operator needs to know which payment covers its work. Neither question settles who should govern the network.

## A circular network economy

A service can finance the work needed to keep providing it. Buyers pay for transfers, operators receive income and someone uses part of it to maintain the software. If users buy the coins operators sell, the same coins can go round again. A cooperative collecting subscriptions in pounds can also keep paying its suppliers from its own activity.

Follow what crosses the boundary. An operator can use coins directly if its supplier accepts them. If the operator relies on converting the coins into pounds to pay a supplier, someone must buy them or lend against them. Each sale requires a willing buyer at a usable price. Increasing the reward in coins does little for a supplier if the extra coins depress the price by as much.

A coin fee need not pay the operator at all. [Stellar's fee rules](https://developers.stellar.org/docs/learn/fundamentals/fees-resource-limits-metering) require lumens and put the fees into a pool that pays nobody. In [Ethereum's fee design](https://eips.ethereum.org/EIPS/eip-1559) the protocol destroys the base fee and treats the priority fee separately. Both illustrate why a budget needs to follow receipts to their destination. Neither establishes how much a different network must spend to attract an operator.

## A common unit for network resources

A price for a transfer is only part of the calculation. A complex instruction can require more computation than a simple payment. A permanent record can use storage years after the original fee was paid. The protocol can meter both and give each transaction a limit. It can then accept payment for that allowance in one asset, several assets or a credit issued by a service provider.

One native asset makes it easy for every operator to apply the same minimum fee without agreeing on external exchange rates. That simplicity holds while the fee is set in coins. If the aim is to keep the fee close to 10p, someone still has to quote a rate or absorb the difference. A wallet can offer the user a short, guaranteed quote and accept the risk until the transaction clears.

## The network coin and node compensation

An open protocol can verify that an eligible operator produced an accepted block of records and credit it in the same step. The operator need not obtain an account with a payroll firm. The block tells us little about whether the operator answered a customer's complaint, maintained a backup or published a useful software repair. Buy these services separately where they require judgement.

A rule rewarding every new copy of the record would let one firm collect repeatedly for copies that all disappear in the same outage. Pay for independent availability where that is the benefit sought. Check it by switching real work to the backup.

An independent operator also needs a route into the system. If a large deposit must be bought from one of the incumbents, the incumbents may be able to prevent entry even though the code is public. Count the cost of the deposit, the risk of loss, the time before payment and the actual price available for the operator's whole reward. Test whether the income still covers two sets of fixed costs when a second operator enters.

## The network coin and consensus

Participants must be able to agree which record counts. Counting one vote for every address would let a person gain votes by creating addresses. In one design, validators commit coins and can lose some of them for specified violations. [Ethereum's rules](https://ethereum.org/en/developers/docs/consensus-mechanisms/pos/rewards-and-penalties/) include a penalty for proposing and signing two blocks for the same slot. The ability to enforce a loss directly is valuable where a remote court could do little.

That advantage depends on the alternative. An existing token on the same ledger could also be locked and forfeited automatically if its issuer cannot override the transfer. A bond held elsewhere needs someone or some process to recognise the violation and deliver the asset. A bond in the network's own coin can lose much of its purchasing power during the very failure it was meant to deter. Compare the loss the operator would actually bear under each arrangement, including any costs it can pass on to clients.

A missed payment could result from a connection failure or a deliberate refusal. Penalising one observable violation gives little protection against conduct that is difficult to prove. And a valuable asset provides little independence if the same organisation [directs most of the votes attached to it](responsibilities-goals-and-constraints.md#how-much-independence-does-committed-stake-buy).

In the [Bitcoin proposal, sections 4 to 6](https://bitcoin.org/bitcoin.pdf), computational work influences which history participants follow, while new coins and fees reward block production. The scarce input and the payment are different things. A group of known firms can agree on named participants and contractual sanctions instead. [Hyperledger Fabric](https://hyperledger-fabric.readthedocs.io/en/latest/whatis.html) supports permissioned networks that can operate without a native cryptocurrency. That example leaves open how unaffiliated operators would gain entry.

## The network coin and governance

Holding coins can indicate exposure to a rule change. Splitting 100 coins across ten wallets still leaves 100 votes under a rule of one vote per coin. It does little to establish that a baker, a customer and an operator have a fair say. A change enriching incumbents at customers' expense may command a majority.

A system could count stake, use of the service or fees paid. Each measure favours a different group. Granting votes for another issuer's tokens also gives that issuer influence over who qualifies. Separate the right to check transfers from the right to revise the protocol. For example, [Ethereum describes its protocol governance](https://ethereum.org/en/governance/) as a process outside the ledger even though its validators put ether at risk.

## Could tokens replace the network coin?

A network can use another network's coin. For example, [Base charges transaction senders in ether](https://docs.base.org/specifications/transactions/network-fees), the coin of Ethereum, where Base publishes transaction data. A service can therefore have its own fee rules without needing a new asset for fees. Anyone who needs to move proceeds between the two networks still depends on a [route for transferring the asset](https://docs.base.org/base-chain/network-information/ecosystem-bridges) and the time it takes.

An existing transferable token can pay operators directly if the network can check ownership and final payment. Every operator could agree on one asset and one price. That choice involves no comparison of exchange rates at the moment of payment. The issuer, redemption terms and ability to change the asset's rules now matter to everyone.

Interoperable services can go further. A provider can sell access in its local currency, recognise a receipt from another provider and settle the difference at the end of each day. Require deposits to cover unpaid balances, set a limit on outstanding credit and stop accepting new instructions if settlement fails. This keeps everyday conversion out of the network. It leaves the providers to agree on membership, guarantees and which receipts count.

A prepaid right to send 100 standard instructions can also suffice. If it expires, belongs to one named customer and cannot be resold, there is no market in a separate transferable coin. The operator has cash in advance and owes service later. Who honours unused credits when the provider leaves? A shared reserve or an obligation for another firm to take over those credits has a cost.

## Token governance risks

When different assets can settle the same fixed fee, the protocol may have to choose which qualify and which price to trust. An oracle supplies data, such as a price, that a ledger cannot establish for itself. If an oracle quotes a token at £1 after its redemption value has halved, an operator receiving ten tokens may recover only £5 of a £10 bill. Pausing acceptance protects that operator but strands a customer relying on the token.

Even a single token can expose the network to an issuer's decision. For instance, [Circle's USDC terms for holders outside the European Economic Area](https://www.circle.com/legal/usdc-terms) reserve powers to block specified transfers. The existence of that power matters if a network promises independent payment. It gives no estimate of how often a legitimate operator would be affected.

## What if each operator chooses what to accept?

An operator could quote its own price and accept a token it knows how to spend. Other participants could simply verify that the operator accepted the job. This can work when the operator alone bears the conversion risk and a separate rule limits the amount of work other participants must do for free.

If the submitting operator can accept a worthless payment for work that every other operator must repeat, the network still needs a common limit or shared compensation rule. Customers can also wait a long time for an operator willing to accept an uncommon token. Measure the time to a usable quote as well as the fee.

## Wallet token conversion

A wallet can arrange a conversion, or a sponsor can pay on the user's behalf. The [ERC-4337 specification](https://eips.ethereum.org/EIPS/eip-4337) describes a paymaster, a contract that can cover the cost of a user's operation from a deposit. A provider could recover that cost in tokens, through a subscription or from a merchant. This design can spare the user the trouble of buying the native coin. It still needs a funded payer.

Check what happens when the deposit runs out. Can Bob change wallets, ask another sponsor or pay directly before the mill closes? If every service uses the same conversion venue, the convenience of choosing a wallet may conceal a [single point of refusal](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md).

## Could external funding replace the network coin?

A public authority can buy universal access, merchants can contract for capacity and a foundation can guarantee payment while use grows. This may be the cheapest way to provide a service with large fixed costs and benefits extending beyond its direct users. Commitments lasting several years and a reserve for renewal can provide more predictable income than volatile fees.

## External funding and control

A sponsor able to withdraw at short notice may influence admission, even without a formal vote. Split funding between independent purchasers, make service conditions public and give another provider a right to take over on agreed terms. Test who can afford to exercise it. A treasury supported by one large coin buyer or dependent on one exchange may face the same pressure.

Commercial customers might prefer to let others pay while they continue to benefit. A consortium can give contributors guaranteed capacity while keeping a basic service available to others. Open admission then depends on the minimum level of service and on who decides which orders can wait.

## Could node operation be voluntary?

A bank may keep its own copy of a ledger to check settlements, just as a merchant may run a server to keep taking orders. The commercial benefit can pay for the work.

[Stellar's validators](https://stellar.org/blog/ecosystem/the-hidden-risks-of-proof-of-stake) receive no protocol reward for validating. Each chooses which other validators to trust. A newcomer can start a machine immediately but gains influence only if others rely on it. Holding more lumens gives no corresponding right to decide which payments count. This is a working alternative to paying for agreement through coin rewards, even though Stellar uses a coin for fees.

The arrangement still needs enough reliable operators whose choices overlap. In its [account of a 67-minute halt in May 2019](https://stellar.org/blog/developers/may-15th-network-halt), the Stellar Development Foundation describes one validator going offline for maintenance while others were already unreliable or unavailable. Operators coordinated a change to the groups they relied on. The record stayed consistent while payments stopped. The foundation [later described how operators added monitoring and agreed redundancy requirements](https://stellar.org/blog/developers/decentralization-double-time). The incident shows the importance of who relies on whom. It cannot tell us whether paying those same validators would have prevented the halt.

Ask who would still operate a second site during a long outage, maintain software used by rivals and answer complaints from people who bring in no revenue. Contract for the uncovered work. The need to pay somebody leaves the choice of asset open.

## How much extra is independent payment worth?

Take the [£10,000 annual programme](../choosing-a-network/who-pays-and-who-gains-control.md) with 100 members and 100,000 transfers. Keep the same operators, admission rules and technical service. Assume the service can verify work without staking a native coin. Change only how operators collect their pay. These hypothetical costs are additional to the £10,000 and include running the payment routes, converting receipts and financing any reserve. Allow one day for payment, then pay £100 for each additional day of replacement cover. Count overlapping failures just once.

| Payment route | Extra annual cost | Days needing cover | Total cost including the service |
| --- | ---: | ---: | ---: |
| Invoice and settle through one bank | £200 | 8 | £10,000 + £200 + £800 = £11,000 |
| Accept receipts from two independent providers | £500 | 2 | £10,000 + £500 + £200 = £10,700 |
| Pay directly in an existing token or on a shared layer-2 network (with enshrined fee sponsorship) | £300 | 5 (or 1–2 on an independent L1/L2) | £10,000 + £300 + £500 = £10,800 (or £10,400–£10,500) |
| Use a native coin with independent buyers | £800 | 1 | £10,000 + £800 + £100 = £10,900 |

For most new services, deploying as a **layer-2 network inheriting consensus security from an existing open ledger**—and settling fees in that base ledger's coin or through protocol-level multi-token paymasters—captures independent operator entry and automatic penalty enforcement without forcing users to hold a brand-new volatile coin. Vary the cost per day of cover and keep every route in the comparison. Divide the extra running cost by the days saved to find where two options tie.

* At £20 per day, invoicing costs £10,360 and wins. An existing token costs £100 more to run and saves three days. The two tie at £33⅓ per day.
* Above £33⅓ the existing token leads until £66⅔. At £50 per day the bank and the pair of providers both cost £10,600. Stopping at that comparison misses the existing token at £10,550.
* The two-provider route costs £200 more to run than the existing token and saves three days. Above £66⅔ per day it wins until the cost of cover reaches £300.
* The native coin costs £300 more than the two-provider route and saves one further day. At £300 per day they tie at £11,100. At £400 the native coin wins at £11,200 against £11,300.

Change the delay assumptions instead. At the same £400 per day, an existing token that operators can spend directly with no delays costs only £10,300.

Give every route the chance to buy the same backup. If a £150 extra reserve facility removes the last two days of delay for the two providers, their annual total falls to £10,650. If the same facility removes all eight days for the bank, invoicing plus the reserve costs £10,350. A token that incurred no delays even without the reserve would still cost less at £10,300. If the native coin depends on the original bank to reach suppliers, replace its one-day assumption too. If an excluded operator has a right to prompt payment, reject any arrangement that cannot deliver it, even if it is cheaper on average.

The figures identify what to measure. Compare actual invoices, firm conversion offers and missed payment deadlines, including operators who could never register. Where the only workable protection against a common veto is the ability to earn and spend independently, the extra asset can be worth its cost. Otherwise retain the simpler payment route and examine [which other jobs, if any, require the coin](responsibilities-goals-and-constraints.md).

## What if the coin becomes money?

A dealer buying a coin at the instant of payment can hide the need to use it from the customer. That still leaves the dealer dependent on whoever supplies the coin. Compare several dealers, direct payment in another asset and reducing the minimum balance. If a supplier can still exclude rivals, change the access rule or [the allocation of control](../governance-and-exit/who-can-change-the-rules.md).

Before issuing even a fee or staking coin, trace [what ownership can buy](../choosing-a-network/can-ownership-pay-for-more-ownership.md). Suppose users pay in pounds, operators borrow their stake and the same family can use the guaranteed return to acquire the next operator. Start by removing the guarantee or opening the contract. If a lasting advantage survives and [demurrage](the-case-for-demurrage.md) can curb it fairly, set predictable terms from issue. If the bond bears real risk and confers no such advantage, paying for its use can suffice.

Revisit the decision when people regularly quote prices, settle debts and keep reserves in the coin itself. The case for [charging holders of shared money](the-case-for-demurrage.md) then applies even if fees already pay every operator. A network can avoid the additional task of managing money by continuing to accept other issuers' claims. It then depends on their ability to deliver what they promise.

Reverse the test if people [lose confidence in the coin](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md). Try admitting a new operator, paying a supplier and allowing a member to leave using a different settlement asset. If all three work at lower cost with comparable independence, retire the payment requirement under agreed terms. Resolve outstanding loans, votes and claims to fees before withdrawing the coin's other uses.

## What if the work becomes cheap and the coin still works?

Give the bakeries free copies of the software that matches orders. A new shop needs the catalogue, a way to place an order and someone to correct a mistake. Competing suppliers could provide those services without making every shop agree on one history of every order.

Now add a single right to collect a scarce delivery slot from any depot. Two depots must be able to establish whether it has already been used. They could recognise one operator, keep a register together or admit independent operators. The [US Government Accountability Office](https://www.gao.gov/products/gao-22-104625) discusses when the cost of a blockchain might be justified by the difficulty of relying on one party. Test whether a shop the incumbents dislike can still join, trade and obtain a remedy.

Keep the arrangement that secures those rights at the lowest full cost. If the open network wins, repeat the comparison while paying operators in the money shops already use. If it wins again without the native coin, remove the requirement to buy the coin once old obligations have been settled. Conversely, a common maintenance budget can pay for the catalogue even if the depots stop sharing a ledger. Test the need for the [treasury](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md) separately from the need for the record.
