---
description: "What people can own, check and move independently when different services use a shared record."
---

# Introduction to Web3

A mill issues a receipt entitling its holder to collect one sack of flour. A bakery buys the receipt through an online marketplace. The marketplace closes overnight. Can the bakery still show that it holds the receipt, transfer it to another baker and collect the flour?

If the mill keeps its own register and accepts instructions from bakers directly, the bakery can go straight to the mill. If only the marketplace knew who held each receipt, even a copy of the original sale might leave the mill unsure whether the bakery had since sold it.

Web3 offers another way for several services to recognise the same current holder. They can use a shared record that survives the loss of any one service. The bakery must still control the receipt independently of the failed marketplace and the mill must honour it.

## What is a Web3 network?

Here, Web3 means services built around a record that independent participants can maintain and check under common rules. The record is a **distributed ledger**. The rules for exchanging instructions and deciding which changes to accept form the **protocol**. A **blockchain** is one way to organise a ledger. It groups changes into batches called blocks and links each block to the one before it.

The strongest case for sharing the work arises when a participant could benefit from excluding a rival or changing the record and the others cannot rely on a single authority to stop it. A rival bakery might run the marketplace. A separate register kept by the mill would remove that bakery's control. If the mill also competes with its customers, the bakeries may want a register they can check and update without its individual approval.

Would that help if the mill could simply refuse delivery? Suppose an independent warehouse holds the flour and releases it to the holder shown on the register. The mill can now refuse to cooperate and the baker can still collect. If only the mill can deliver, a guarantee or an effective appeal against the mill may do more for the baker than a new register.

[Compare who should keep the record](../choosing-a-network/who-should-keep-the-record.md) before choosing a technology. Several copies of a database can protect against a broken computer while leaving every decision with the same firm. Conversely, independent providers can accept one another's records under an agreement without sharing a single database.

## How much control can an open protocol give people?

[One account of Web3](https://ethereum.org/web3/) associates Web 1.0 with reading, Web 2.0 with writing and Web3 with ownership. All three activities overlap. Even the [first web browser](https://www.w3.org/People/Berners-Lee/WorldWideWeb.html) included an editor. A bakery that controls its web address and keeps its own pages can change hosts without a shared ledger.

Consider what would let the bakery keep trading if a marketplace disappeared at midday. In each case require the replacement service to work by opening time tomorrow, keep private orders confidential and let a customer challenge a mistake.

| Arrangement | What can survive closure? | What must already be in place? |
| --- | --- | --- |
| [Public protocol](../understanding-networks/what-should-a-public-protocol-guarantee.md) | Another app can display the bakery's offers | The bakery can obtain its listings and prove its identity elsewhere |
| Federation of providers | A customer on another service can still reach the bakery | The surviving providers recognise its address and have a route for delivering orders |
| Evidence held independently by each party | Another shop can check that someone bought a loaf and wrote a review | The customer consented to reuse and the shop can check origin, corrections and [omitted complaints](../commerce-networks/can-buyers-trust-a-seller-who-changes-apps.md) |
| Register run jointly by several warehouses | The next warehouse can refuse a receipt already used elsewhere | The warehouses agree on updates, honour the result and admit replacement shops |
| Shared ledger open to independent operators | A new service can submit the next transfer even if the original providers will not help | Someone outside that group can include it in time and the warehouse accepts the result |

These arrangements can work together. A ledger that records a pledge against a receipt can leave the catalogue, private messages and complaints with the services people choose. If a federation can restore every right by tomorrow on equivalent terms, the extra work of maintaining a ledger needs another justification. If all its members can benefit by refusing the next entrant, test what an independent operator could accomplish without them.

## When can the same evidence be used twice?

Imagine a training college issues a baker a certificate. Two prospective employers can both accept it. Showing it to one leaves it just as useful to the other. Each needs to know whether the college issued it to this person, whether it still stands and whether the course matters for the job.

The [W3C model for verifiable credentials](https://www.w3.org/TR/vc-data-model-2.0/) describes how an issuer can supply a claim that a holder presents for others to check. The college could publish the information needed to check certificates on a website or use a shared register. Employers could download a list of withdrawn certificate numbers without disclosing which one they need to check. Asking the college about each certificate individually might tell it where a former student hopes to work.

Now let the certificate entitle the baker to **one** subsidised place on a further course at any participating college. The colleges need a common answer about whether that place has been taken. They can share that decision while keeping the rest of the education record private. A [ticket accepted by five cinemas](../choosing-a-network/one-ticket-five-cinemas.md) raises the same question.

## Web3 and ownership

A transferable receipt raises a further difficulty. A bakery and a buyer can each keep an accurate copy of yesterday's receipt. Someone must establish who can use it today. A shared record lets both check the same sequence of transfers. An open system can also let a new provider submit the next transfer without the original marketplace's consent.

Separate control of the entry from the rights it represents. Can the bakery act without the marketplace, can it prevent someone else acting in its place and will others recognise the result? The answers can differ. A customer could control a transferable token for an item in a game yet lose all use of the item if the game closes. Conversely, a baker could have a valid claim against the mill even after losing access to the record. The agreement needs a way to [settle that dispute](../governance-and-exit/when-a-transfer-goes-wrong.md).

A separate idea, the [Semantic Web](https://www.w3.org/DesignIssues/Semantic.html), concerns how machines interpret linked information. Two systems can understand each other's descriptions of a receipt and still disagree about who holds it.

## Common characteristics

Ask what each feature allows someone to do and where it stops.

| Feature | What the bakery can gain | What might still prevent it |
| --- | --- | --- |
| A verifiable record | Check that the mill issued this receipt and that it remains unused | The bakery can only see information selected by the marketplace |
| Independent operation | Submit a transfer to another operator | The same company controls both operators or their only route into the network |
| Open-source software | Inspect the rules and run a compatible service | The bakery cannot obtain the current records or afford to process them |
| Permissionless participation | Join under published rules without individual approval | The cost of joining is prohibitive or the issuer restricts transfers |
| Direct control | Authorise a transfer using credentials the bakery holds | The shop's only authorised employee loses access and nobody can restore it |

These choices can be made separately. The [Hyperledger Fabric design](https://hyperledger-fabric.readthedocs.io/en/latest/whatis.html) allows identified organisations to maintain a shared ledger under membership rules and can operate without a native cryptocurrency. Membership gives participants identifiable parties to hold responsible. An outsider may still have no way to join against their wishes.

## Building blocks

In [Bitcoin's 2008 proposal](https://bitcoin.org/bitcoin.pdf) participants agree which transfers of the network's own coin count. The [Ethereum proposal](https://ethereum.org/whitepaper/) extended the idea to a general platform for applications. Programs called [smart contracts](https://ethereum.org/developers/docs/smart-contracts/) can keep records and apply rules for other assets. A payment service and a market for flour receipts can use the same network while setting different rules for their customers.

* A **wallet** helps the user inspect holdings and give instructions. A custodian can also hold the credentials on the user's behalf.
* A **node** is a computer running network software. Its operator may check changes, pass them on or take part in deciding their order.
* **Consensus** is the procedure for agreeing which history to follow when computers see different proposals.
* A **network coin** is a unit the protocol can use to charge for work, reward operators or require a financial commitment from them.
* A **token** records an asset or right using the network. The entitlement to flour could be a token. Its issuer can be quite separate from the people running the network.
* An **application** lets customers use these arrangements, for instance to offer receipts for sale.

The diagram shows one possible division. A single company could run the application and a widely used token could expose several services to [the same failure](division-of-responsibilities.md#can-a-failure-cross-the-boundary). Community control, predictable rules and containment of losses each require a separate explanation.

![For applications and tokens, ask who can join, set rules and bear losses. For the network coin and infrastructure, ask who may operate, who pays for work and who can object.](../../assets/images/web3-network-layers.svg)

## A simple example

Alice holds a receipt for one sack and wants to sell it to Bob. She instructs her wallet to transfer the receipt to Bob's address, the identifier he uses on the ledger. Operators check that her instruction is authorised and that the receipt is still available. Once the transfer is accepted and settled under the network rules, Bob can verify that his address controls the receipt.

If Alice tries to transfer the same receipt twice, the [network's ordering rules](how-web3-networks-operate.md#preventing-conflicting-transactions) decide which transfer succeeds. If she promised the flour to both buyers, one of them may still have a claim against her. If the sack was empty, every operator may have followed the rules perfectly. Bob needs evidence about the flour and someone with the power to put things right.

## Can a new service combine existing rights?

Suppose every operator is honest. A baker wants to buy a [£100 warehouse receipt for flour](../how-transfers-work/who-can-collect-the-flour.md). She has £20. A lender will advance £80 if the receipt secures the loan. The seller wants the full price before releasing it. The lender wants the pledge before advancing the money. Someone has to go first.

A trusted intermediary could hold the receipt and both payments until the terms are met. This is **escrow**. A common register with an open interface could also provide a single instruction for the exchange. If either method is affordable and available to a new lending service, it may be enough.

Now suppose each marketplace will connect only to lenders it has approved. A group of warehouses could instead recognise receipts issued under a common set of rules. The baker, seller and lender can authorise a program to check their terms on the same ledger. In one update it transfers £100 of payment tokens to the seller, records the baker's purchase and prevents release of the receipt without settling the lender's claim. If any condition fails, none of those changes takes effect. The three changes are **atomic**. Someone may still have to pay for the unsuccessful attempt.

The advantage for a new lender is being able to offer the combination to any consenting customer whose receipt and payment terms permit it. It can use an existing market without first persuading each marketplace to support its service. This ability to build new services from existing ones is often called **composability**. It can matter even when the previous arrangements never lost a payment.

Sharing a decision also shares failures. If the payment token is paused, neither the sale nor the loan goes through. If the warehouse recognises the receipt but ignores the pledge, the lender has paid for a protection it cannot enforce. If a program misstates the repayment condition, every operator could apply that mistake consistently. Compare the cost of reviewing the program, recovering from an error and enforcing delivery with the cost of escrow.

What can the baker actually do with the flour? If the pledge locks the receipt until repayment, the baker cannot bake with it to earn the money to repay the loan. The arrangement may suit a trader expecting to resell the receipt and repay the lender from the sale. A baker who needs the flour now would need different security or a lender prepared to release it on credit.

Opening the service to new applications need not change who validates transactions. A consortium can offer the same instruction. Opening validation matters separately if that consortium can block a legitimate use. Paying operators with [a coin of their own](../web3-network-coins/role-and-necessity-of-the-network-coin.md) requires a further decision.

## Where would a shared ledger help?

A person can [follow the bakery's posts](../social-media-networks/can-i-change-apps-and-keep-my-audience.md) without asking every other subscriber to agree that the post exists. Two shops trying to sell the last loaf need one answer about availability, but the bakery can often supply it. If neither shop can obtain a trusted answer, a common reservation service may help. It still needs to hear from the baker when a loaf is damaged.

For computing and storage, distinguish an exclusive right from the work it buys. A register that rejects overlapping bookings can prevent two brokers from confirming the same slot on the last available machine. The operator could still offer the machine outside the register. A common history helps settle disputes about the promise. [Checking that the supplier delivered](how-web3-networks-operate.md#what-can-operators-check-about-a-service) takes further evidence.

A right to collect £1 presents much the same problem as a right to collect flour. [Follow the same £2 sale](from-physical-exchange-to-web3-exchange.md) to separate the transfer from what the recipient can obtain afterwards.

A community could issue its own tokens while paying operators in a different asset. It could also fund the very same work through [subscriptions or service contracts](../choosing-a-network/who-pays-and-who-gains-control.md). Choosing a shared ledger leaves open who should issue money, whether the network needs a coin and who should pay to keep it running.
