---
description: "How operators validate a transaction, choose between competing instructions and decide when others can rely on the result."
---

# How Web3 networks operate

Alice has two payment tokens. She sends both to Bob for a loaf. Before the payment reaches him another instruction sends the same two tokens to Charlie. Both instructions carry the required authorisation. Which payment should a shop accept?

A Web3 network gives participants rules for checking instructions and settling on a common history. To see how much protection that gives Bob, follow a payment from his customer's wallet to the point at which he can safely release the goods.

Bob needs to check [who authorised the payment](#wallets-and-authorisation), [which instruction took effect](#preventing-conflicting-transactions) and [when he can rely on the result](#consensus). If another service handles his payments first, he also needs to know [whether he can still collect if it stops](#can-one-service-process-payments-for-many-shops).

## The distributed ledger

A **ledger** records transactions and rights. The current **state** is what follows from the accepted transactions so far. Alice controls two tokens and the other two traders hold none. The state can also record rules about who can create further tokens, which receipts have been used and what an application may do next.

Several participants keep copies. They need an agreed starting point, the rules for updating it and access to the information needed to check each change. A participant who has been offline may have an accurate copy of yesterday's state. A seller needs to know which later changes that copy misses.

On a blockchain, participants group changes into blocks, each linked to its predecessor. A proposed block gives others a sequence of instructions to check. Several proposals can build on the same earlier block. Each could be internally consistent even though their results conflict.

## Transactions

A transaction is an instruction submitted under the rules of the network. It can request a simple transfer or ask a program to act. In the example a separate sponsor covers the network fees, so Alice's two tokens are available in full. Assume that no new tokens arrive and each payment must either transfer the full amount or fail.

1. Alice's wallet prepares the amount, asset and destination. She authorises payment to Bob.
2. A service passes the instruction to participants in the network. At this point Bob may already see it marked as pending.
3. A participant proposes a sequence of transactions. Others check that the proposal follows the agreed rules, including any restrictions on who can move the asset.
4. The network settles on a history. Bob checks whether the transfer succeeded in that history and whether it is sufficiently settled to rely on.

A request can fail before it reaches the network, wait for space, fail a validity check or reach a program that cannot complete the requested action. A gateway saying it has stopped waiting leaves Bob unsure whether to ask for payment again. Another gateway may already have passed the same instruction on. A replacement is safe from duplicate collection once he knows the first attempt cannot take effect or the service guarantees only one collection against the order.

## Wallets and authorisation

A wallet lets someone inspect a balance and authorise instructions. Most open ledgers use **public-key cryptography**: Alice keeps a secret **private key** that produces a verifiable **digital signature**, while anyone can check that signature against her public address without ever learning the secret key. Alice can keep the key herself, entrust it to a provider or use a programmable wallet that requires more than one approval—or issues scoped **session keys** with spending caps for [automated agents](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md) that her root key can revoke immediately.

Suppose Alice needs her own approval and that of a second signer. That can prevent an unauthorised payment if one signer is compromised. It also lets either signer block every payment. Requiring two of three approvals can tolerate the absence of one person. It gives any two acting together the capacity to act against the third. Two devices managed by the same firm may give one firm both approvals.

A valid authorisation proves only what the rule checks. A transaction can satisfy the rule even if Alice misunderstood the address displayed, somebody else used her credentials or the sale was fraudulent. Decide in advance who can suspend further transfers, investigate a mistake, restore access or compensate the injured party. If nobody can, the user bears the risk. If a provider can act unilaterally, users have to trust its decisions.

## What if every operator agrees and Alice still disputes the payment?

Return to the loaf. Everyone agrees that Bob received the two tokens. Alice says she never approved that instruction. Suppose the usual digital signature check no longer establishes who sent it—whether because someone stole her private key or because a deeper cryptographic failure broke signatures across the network. A thousand copies of the transfer preserve what the network accepted. None supplies a second account of what Alice agreed to.

Three questions can have different answers. Did the network agree on a history? Did the person entitled to spend approve this transfer? Does anyone owe a remedy? Waiting for more confirmations may resolve a disagreement over the first question while doing nothing about the other two.

Several signers can protect against a mistake by one person. If every signer relies on the same disputed check, counting more approvals gives little extra assurance. Ask what evidence the shop, the customer and an independent party retained and [who could honour a decision](../governance-and-exit/when-a-transfer-goes-wrong.md).

If agreement on the history itself also fails, even Bob's balance may be uncertain. Establish [who can recognise a replacement record](../governance-and-exit/who-can-change-the-rules.md) before relying on a change of software to resolve that conflict. [Two successor networks](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md) might agree on all later payments and still claim the same reserve.

A customer who successfully challenges the instruction has established what happened in one sale. If the wallet showed the wrong recipient to every customer that morning, ask the provider to identify the other affected instructions and contact those customers privately. They may need different remedies. Reversing every payment could deprive a shop of money for goods it actually supplied.

## Node operators

A **node** is a computer running network software. An operator supplies computing capacity, connectivity, storage and maintenance. Distinguish the work involved.

| Role | What it can decide | Limit of that power |
| --- | --- | --- |
| A gateway connecting a wallet to the network | What to relay and what to show the wallet | Another route can bypass it if the user can authorise the transfer independently |
| A proposer or the party assembling transactions for it | Which eligible instructions to include in a proposal and in what order | Others can reject a proposal that breaks the rules |
| A participant in consensus | Which proposed history to support, with influence determined by the protocol | Others can reach the required agreement without it if enough independent influence remains |
| A verifying node | Whether to accept a history under its own copy of the rules | It cannot force other participants to include a particular payment |
| An archive service | Which historical records to supply to clients | A rival can supply the same information if it has retained it |

One firm can perform all five roles. Counting machines gives a poor estimate of how many independent decisions stand between Bob and the loss of his sale.

## Full nodes and verification

A full node checks changes for itself. [Ethereum's account of node types](https://ethereum.org/developers/docs/nodes-and-clients/) distinguishes verifying changes, retaining old states and starting from a recent state someone else has already accepted. A shop may want today's balance. An auditor investigating a dispute may need a particular earlier state and the rules in force at the time.

Bob can run a node or ask someone else what happened. Two services that both quote the same provider offer little independent confirmation. A **light client** offers an intermediate choice. In the [design described for Ethereum](https://ethereum.org/developers/docs/nodes-and-clients/#light-node), it checks summaries of blocks and asks other nodes for particular data with evidence that the data match a summary. This reduces the work Bob must repeat. He still needs an up-to-date summary he can rely on and someone willing to supply the data.

Requiring every shop to store every past transaction can make independent verification too expensive. One alternative is to let specialist archives keep old records while a wider set of participants checks new activity. The cost is the possibility that evidence needed years later becomes inaccessible. Decide who must preserve which records, for how long and at whose expense.

## Consensus

**Consensus** gives participants a way to settle on a history. In a group of known institutions, membership can determine who participates. An open network needs some other basis for allocating influence. Giving every new account a vote would allow one participant to create more votes simply by opening more accounts.

* In [Bitcoin's proof-of-work design](https://bitcoin.org/bitcoin.pdf), participants choose between valid competing histories by the accumulated computational work behind them. Producing that work consumes resources. A recipient gains confidence as more work builds on the block containing the payment, under assumptions about how much work follows the rules and how proposals reach participants.
* In [Ethereum's proof-of-stake design](https://ethereum.org/developers/docs/consensus-mechanisms/pos/), validators commit the network coin and vote on periodic **checkpoints** (agreed milestone blocks) in the history. Finality depends on votes representing at least two-thirds of the relevant stake across checkpoints. Specified conflicting votes put committed funds at risk. A transfer can appear in a block before that block becomes final.

Each design places weight on a resource that can be concentrated or delegated. Work requires equipment and energy. Stake requires access to capital. Both can allow participants to pool their resources and employ the same operator. Count who actually directs the activity and how readily those supplying resources can switch.

**Finality** concerns the point at which a recipient can rely on settlement. A network might make a reversal progressively less likely or designate a point after which a conflicting result would require a serious breach of its assumptions. A merchant can accept a smaller payment earlier and bear the residual risk or pay a guarantor to cover it.

Suppose waiting would cost a shop 2p per order in staff time. Assume waiting eliminates the particular risk of losing the whole payment and ignore other costs. For a £2 sale, one lost payment in 100 early releases costs 2p a sale on average. For a £2,000 order, just one in 100,000 costs the same. These are break-even figures. The shop needs evidence of the actual difference in risk between releasing now and waiting, and enough reserves to survive several losses together.

The [Committee on Payments and Market Infrastructures](https://www.bis.org/cpmi/publ/d157.pdf) separates the asset transferred, the operating procedure and the legal basis for final settlement. A transaction can be final on the ledger while the issuer still owes redemption or the seller still owes a refund.

## Preventing conflicting transactions

Return to the two instructions. Evaluate each against the state left by the preceding instruction. In this example the network permits either payment on its own.

| Order applied | Alice | Bob | Charlie |
| --- | ---: | ---: | ---: |
| Before either instruction | 2 | 0 | 0 |
| Bob first, then Charlie's payment fails | 0 | 2 | 0 |
| Charlie first, then Bob's payment fails | 0 | 0 | 2 |

The last two rows are alternative histories. Both conserve the same two tokens. Agreement about order prevents both shops relying on incompatible results once settlement is final. It cannot establish which request reached every computer first. Two computers can each honestly report seeing a different instruction first.

The example needs one decision about Alice's two tokens. A sale between two other people using unrelated balances could settle independently. A single order for all transactions simplifies checking when a program combines several payments, but it can also [limit how much work the service handles](../evidence-and-adoption/what-real-networks-show.md#how-much-of-the-replacement-has-actually-been-proved).

Preventing a repeated instruction is a separate problem. Suppose Alice acquires two more tokens tomorrow. The service should distinguish a fresh purchase from somebody resending yesterday's instruction. One approach is the sequence number that [Ethereum transactions](https://ethereum.org/developers/docs/transactions/) use for a sending account. An application taking orders on several systems also needs to recognise when two valid payments concern the same invoice.

## Malicious and unreliable participants

Consider a hypothetical register with five operators. Each proposal needs three approvals. Each operator promises to approve at most one proposal for the same place in the history. Can one dishonest operator get two conflicting results accepted?

Suppose A, B and C approve the first result. C, D and E approve the second. Only C needs to break its promise. Raising the requirement to four means that any two approving groups share at least three members. If at most two break their promise, two conflicting approvals of that kind cannot occur. But two absent members can now halt the service. This example isolates one decision with fixed membership. A continuing system must also coordinate retries, changes of membership and recovery when an earlier vote is uncertain.

A network therefore needs both **safety**, so participants avoid incompatible settlements, and **liveness**, so the system continues to make progress. Stopping during a disagreement can preserve the first while losing the second. Even a network that keeps adding blocks can leave out Bob's payment indefinitely. Check whether his particular instruction can get through. If the same identity service is essential to all five operators, independent voting cannot ensure that [orders arrive before a deadline](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md).

## Who benefits from choosing the order?

Imagine the mill offers its final sack for £20. Two bakeries offer to buy. Whoever can determine which order goes first can favour a customer, seek a priority payment or buy the sack on its own account. Every instruction could be valid. [Ethereum's discussion of value from transaction ordering](https://ethereum.org/developers/docs/mev/) explains how the opportunity can arise on a programmable network.

A rule that awards the sack to the highest bidder favours willingness and ability to pay. A draw among eligible orders received in the same interval can protect smaller buyers but requires a way to prevent one buyer entering many times. A queue based on arrival at a designated server gives that server power over timing. Choose the allocation rule to match the purpose of the sale. Check who can omit an order before the rule applies—modern open protocols counter single-proposer censorship with **forced inclusion lists** (requiring block builders to include valid pending transactions) and encrypted transaction pools that hide order details until sequencing is fixed.

## Incentivising node operation

A bakery might pay for verification because it avoids accepting bad payments. A consortium might contract with operators to keep the service available. An open network might issue new coins or distribute fees to participants who propose and confirm updates. A reward for producing blocks can leave archive services, software maintenance and work on disputes unfunded.

Suppose an operator needs £500 a month. A payment of 250 coins covers that cost at a net sale price of £2 each. At £1.50 it yields £375. A guarantee to pay £500 in coins moves the shortfall to whoever supplies the extra coins. If every operator needs to sell simultaneously, use the prices they can collectively obtain. [Compare funding arrangements](../choosing-a-network/who-pays-and-who-gains-control.md) after any initial subsidy ends.

## Paying for network usage

Suppose a service can handle 100 equal requests a minute and receives 130. Funding the full year's operating costs leaves 30 requests still waiting at the end of that minute. If demand stays at 130 the queue grows by 30 every minute. A temporary burst can be absorbed if users can wait and spare capacity returns. A persistent excess requires more capacity, less demand or a rule for turning requests away.

A fee per request makes repeated use costly but may exclude a low-value purchase before it deters a well-funded sender. Membership quotas need rules about who counts as one member. Reserved capacity for urgent payments can sit idle unless other users can borrow it when spare. Charging by work done makes complex requests more expensive. A limit on the work allowed per request can also prevent one instruction consuming a whole minute's capacity.

[Under Ethereum's fee rule](https://eips.ethereum.org/EIPS/eip-1559) the base fee is destroyed and a separate priority payment can reward inclusion. A price that manages congestion need not finance the whole service. A charge for holding coins can help meet a budget while leaving a person with almost no balance free to submit many requests through a sponsor.

## Does every payment need its own entry on the blockchain?

Suppose Alice buys twenty £2 loaves from Bob over a month. At 2p per transfer she or her sponsor spends 40p on fees. Bob could keep a tab and collect £40 in a single transfer for 2p. He now needs enough working capital to wait and risks an unpaid bill of up to £40. A prepayment shifts the exposure to Alice if the bakery closes.

A [payment channel](https://ethereum.org/developers/docs/scaling/state-channels/) offers another arrangement. Suppose Alice sets aside 40 tokens worth £1 each under rules that let either party settle using the latest agreed division. After each sale they both approve the new balances. After twelve loaves Alice can claim 16 and Bob 24. If they agree to close then, only opening and closing need entries on the blockchain. At the same hypothetical 2p per entry, that costs 4p.

At twelve sales the saving over separate payments is 24p − 4p = 20p. At twenty it rises to 36p. The calculation assumes the two entries cost no more than ordinary payments and the channel closes by agreement. Alice has to tie up funds and Bob may need to close early to pay the mill. In a dispute one party may have to produce the latest agreement within a deadline. Include the cost of watching for a claim, keeping records and settling it. Where an ordinary tab is acceptable, it still costs less in fees.

## Can one service process payments for many shops?

A **rollup** processes transactions together and submits batches to an underlying blockchain for settlement. The service that orders them, often called a **sequencer**, can tell Bob quickly that it has included his payment. He needs to know what happens if that service stops before publishing the batch.

* In an [optimistic rollup](https://ethereum.org/developers/docs/scaling/optimistic-rollups/), the proposed result stands unless successfully challenged within a set period. Someone needs the data, time and incentive to check it. A withdrawal to the underlying network may have to wait through that period.
* A [rollup using validity proofs](https://ethereum.org/developers/docs/scaling/zk-rollups/) supplies a compact cryptographic proof (vastly cheaper to verify than re-running every transaction) that the underlying network checks before accepting the result. This can remove the wait for challenges. Producing the proof and getting it accepted still take time and money.

Check two further dependencies before trusting a rollup: **data availability** and **upgrade keys**. If transaction data are published to the underlying ledger, users can reconstruct balances and force an exit even if the sequencer vanishes; if data sit off-chain (a *validium*), withholding them can trap funds despite validity proofs. Likewise, many live rollups retain upgradeable bridge contracts controlled by a small security council—so check whether an admin committee can still change the rules faster than users can withdraw.

Compare both with an intermediary that keeps a private record and settles only its net obligations. Publishing data and checking batches can justify the extra cost where customers would otherwise lose access to their balances. Ask who can submit a delayed payment, obtain the records, complete a withdrawal and change the rules for doing so. A separate dealer offering immediate cash takes on some of that delay for a price.

Suppose 6,000 shops each need one withdrawal and the underlying network has room for 100 of them a minute after its other commitments. Even with no challenge period, the last shop waits at least an hour if all apply together. If one entry can settle ten withdrawals at the same cost in capacity, that falls to six minutes. Check whether anyone can assemble the combined withdrawals when the usual service has failed.

## The network coin

A network's own coin can pay for use, reward operators and give participants something to put at risk. A user can pay a wallet in pounds while the wallet obtains the coins. If the wallet's supplier closes, a user with an adequate pound balance may be unable to send anything.

[Assess each proposed use of the coin separately](../web3-network-coins/role-and-necessity-of-the-network-coin.md). The case for a common means of paying unknown operators leaves open whether holders should also decide protocol changes or receive continuing income.

## Smart contracts

A **smart contract** is a program that applies rules to recorded inputs. Suppose Bob buys a transferable receipt for flour. A program can transfer the receipt to Bob and the tokens to the seller in one operation, completing both transfers or neither. If participants deposit assets in advance, the rules must also say when a deposit can be reclaimed if the other party never deposits.

The network can charge for work even when the requested exchange fails. [Ethereum's examples of computation limits](https://ethereum.org/developers/docs/gas/) distinguish rejection before inclusion from running out of the allotted computation while a program is executing. In the latter case the program's changes can be reversed while the user still pays for the work performed. Bob should check the resulting balances and receipt, as well as the record that the request was processed.

## Deterministic execution

Where several nodes repeat a calculation, the same starting state, agreed inputs and rules must give the same result. Imagine each computer independently asking a weather service whether rain spoiled the flour. Two computers could obtain different reports and pay different parties.

An [oracle](https://ethereum.org/developers/docs/oracles/) supplies an external fact for use by the program. Participants could agree to record a named inspector's report and use that same report everywhere. Three inspectors relying on one photograph could all repeat the same error. An appeal period lets a party supply better evidence but delays payment. For a sale that relies mainly on judgement about quality, ordinary inspection and arbitration may do most of the useful work.

## What can operators check about a service?

Suppose the bakery pays for a forecast by five in the morning and for an archive of its orders for three years. All the operators can agree that the payments went through. What would they have to check to release the supplier's reward?

| Promise | Evidence a shared program could check | What the customer still needs |
| --- | --- | --- |
| Transfer two tokens | The transfer was authorised, the sender had them and the recipient now has them | The recipient can use or redeem them |
| Reserve a machine | Both parties accepted a specification, a price and a deadline | The supplier actually makes the machine available |
| Run the agreed forecast | Evidence that a specified calculation ran on the agreed inputs | The inputs were complete and the bakery received a usable result in time |
| Retain the archive | Repeated evidence that the supplier still holds the agreed data | An authorised person can recover and open the complete archive by the deadline |

[Akash's account of bidding](https://akash.network/docs/learn/core-concepts/providers-leases/) describes providers bidding to host a customer's work and the customer choosing a provider. A recorded lease can tell the parties what they agreed. Giving every operator the original data to repeat the whole computation exposes private orders and could cost more than buying the work from two suppliers. Where results are costly to verify, compare [paying for reserved time, checked work or an accepted result](../distributed-computing/what-computing-work-should-earn-a-payment.md).

[Filecoin describes checks on retained data](https://docs.filecoin.io/basics/the-blockchain/proofs) and [how its network allocates rewards](https://docs.filecoin.io/reference/built-in-actors). A successful check on stored data and [restoring the bakery's records under time pressure](../distributed-storage/will-the-archive-be-there-when-i-need-it.md) answer different questions. Test recovery through another provider before relying on the arrangement.

Where customers must confirm delivery, a dishonest customer might withhold payment after receiving the work. Where a supplier's report suffices, a dishonest supplier might collect early. Agree what evidence each can supply privately, who decides a dispute, how long the money can be held and which parts of the bill can be paid while they wait.

## Tokens

A **token** can record the right to receive the flour or a unit of money used to buy it. The network may recognise instructions for creating and moving tokens directly or run a program that keeps their balances. The issuer's ability to create more, suspend transfers or change the terms depends on the particular rules. [Examine the rights attached to each asset](network-coins-and-tokens.md) before treating two similar balances as interchangeable.

## Network operation and application activity

An exchange, lending service and bakery can all use the same infrastructure. A rule about how to resolve a disputed delivery can usually sit in the sale agreement. Making every operator enforce it for every application increases the cost of changing the rule.

A common rule makes sense where applications need a shared guarantee. The bakery and a lender accepting the same receipt as collateral must agree whether a pledge prevents a sale. If one service records the pledge privately and another can transfer the receipt free of it, each application can follow its own rules and still leave two parties expecting the same flour. Either share enough state to enforce the restriction or agree who will cover the competing claim.

## Governance and protocol changes

An operator can change the software it runs. Other participants must accept compatible rules for the change to affect them. Developers decide what software to offer. Operators decide what to run. Wallets, exchanges, issuers and users decide which result they will recognise. Each group can have influence independently of a formal vote.

When participants adopt incompatible rules, a network can split. [Ethereum's account of the 2016 DAO decision](https://ethereum.org/governance/) describes a change made to allow recovery of funds and the alternative history maintained by people who opposed the change. The ability to continue with the old rules matters only if [others recognise the resulting claims](../governance-and-exit/who-can-change-the-rules.md#what-if-the-rules-themselves-are-disputed).

## Open-source software

Publicly inspectable software gives outsiders a way to examine a proposed rule and, under an appropriate licence, maintain an alternative implementation. A shop also needs access to the relevant data, a trustworthy version of the software and people able to check what runs in practice. If every provider depends on the same implementation, one mistake can affect them all.

Independent implementations can reveal mistakes and preserve choice. They also have to agree on difficult cases. If two versions round a fee differently, the discrepancy can change whether the next transfer has sufficient funds. Running common examples against both implementations can reveal a disagreement before either handles real payments.

## Permissionlessness and decentralisation

Ask who can join as a user, submit an instruction, verify a result, propose the next update and change the rules. **Permissionless** entry means a participant who meets published conditions can enter without individual approval. **Decentralisation** concerns how control is actually distributed. There may be many eligible entrants and very few independent decision-makers.

Verification has a privacy cost where the whole record is public. [Ethereum's privacy overview](https://ethereum.org/privacy/) describes that tension. A customer who knows which address belongs to a baker may be able to link other public payments to the same business. Publishing invoices could expose suppliers, wages or a household's purchases. One alternative is to keep invoice details with the parties and share only what others need to prevent conflicting transfers. This leaves a separate task of retaining and disclosing evidence in a dispute.

For Bob, the decisive test is practical. Can he check the result, finish a legitimate sale when one provider refuses and obtain a remedy without disclosing unrelated transactions? The answers may depend more on [who controls each responsibility](division-of-responsibilities.md) than on the number of nodes.
