---
description: "Distinguish the information people must exchange, the decisions they must agree on and the promises someone must honour."
---

# What do different networks need to share?

The bakery posts "one loaf left". A hundred people can read the message. Two may want to buy the loaf. Only one can take it home.

The people who carry the message need to know where to send it. Whoever accepts the orders needs a way to tell which customer has secured the loaf. The payment provider needs to know who authorised a charge. The same purchase gives each party a different reason to share information and a different reason to keep some of it private.

## What does agreement achieve?

Start with the smallest set of people who need the same answer. The baker can give two shopfronts different prices for the last loaf. Once one of them sells it, the other has to stop promising delivery. They need one answer about availability. Neither shop needs the other one's price list.

| What the bakery wants to do | What the parties must recognise | What other participants can decide for themselves |
| --- | --- | --- |
| [Reach a follower](../social-media-networks/can-i-change-apps-and-keep-my-audience.md) | Whose account published a post, who may receive it and how to end contact | Whether to recommend, hide or reply to it |
| [Sell a loaf](../commerce-networks/can-one-listing-reach-many-shopfronts.md) | Which offer the customer accepted, the stock committed and who owes delivery or a remedy | How to display offers and which other suppliers to include |
| [Receive £2](../how-transfers-work/when-can-the-baker-spend-the-money.md) | Which instruction counts, who owes the money and when the baker may spend it | Which app to use and how to present the statement |
| [Hire a computer](../distributed-computing/can-a-different-provider-finish-the-job.md) | The work or capacity promised, deadline, acceptance test and price | How to schedule other work on the same machine within those commitments |
| [Keep an archive](../distributed-storage/will-the-archive-be-there-when-i-need-it.md) | Which versions to retain, who may retrieve them, how quickly and until when | How to organise copies within the agreed safeguards |

The common ground can be a way to exchange messages, a rule for resolving conflicting decisions or a commitment to act later. Having one does little to supply the others. A shop can receive an order it has no authority to accept. A payment service can settle exactly the right amount for goods that never arrive.

## Can the parties work independently?

Suppose the bakery has ten loaves. One shop expects to sell six and the other four. The baker could allocate six to the first shop and four to the second. Even if the shops lose contact, each can fulfil its promises within its allocation. Customers need only the shop and the bakery to honour the sale.

Now eight customers turn up at the first shop and two at the second. The first shop turns two away while two loaves wait at the second. A common stock record could let all ten buy. The shops must agree who reserves the last loaf and when an unused reservation expires. If the record goes offline, both shops could lose sales.

A compromise is to allocate four loaves to each shop and let either request one of the remaining two from the bakery. During an outage eight loaves can still sell. With the connection working, demand of six and four can be met, but eight and two still leaves two customers without bread unless stock is reassigned. A rule that allows access to the other's allocation must also prevent the first shop from selling it after giving it up.

A further option is to accept both orders whenever the bakery expects to be able to bake more. An extra hour's wait might be acceptable for a loaf. A second ticket for a seat already taken is a different promise. Decide how costly a conflict would be, whether someone can put it right in time and who will pay before insisting on [a shared record](../choosing-a-network/who-should-keep-the-record.md).

## When does sharing create a new risk?

The bakery needs a delivery address for an order. The driver needs it for the journey. A second shop may need to learn that the last loaf has gone. Giving all three the buyer's name, address and order history would help someone copy the customer list or track the household's routine.

Share a change in stock with the second shop. Give the driver the details needed for delivery. Let the buyer retain a receipt that identifies the order and the firm responsible for a refund. Agree who can inspect [additional evidence in a dispute](../how-transfers-work/who-needs-to-see-a-payment.md), how long each party keeps it and how to correct a mistake.

Keeping too little can also harm the buyer. If the shop closes without passing on a complaint, a receipt stored only in that shop's app is poor protection. An independently usable copy helps when the next provider or reviewer has agreed to honour it.

## What can travel from one service to another?

An **interoperable** pair of services lets people deal with one another while each stays with their own provider. A **portable** account lets someone take useful information, rights or relationships to a replacement. Each can exist without the other.

A shop might accept orders from every buying app while refusing to release a seller's trading history. Conversely, a baker might export every past order yet be unable to receive the next one from customers using the old app.

Test both directions. Ask a customer who stays put to place an order after the bakery moves. Then ask the new provider to resolve a complaint about an earlier sale. Where a relationship depends on another person's choice, such as a reader's decision to follow the bakery, check that they can still refuse. The test is whether [the people involved can continue on terms they agreed](../governance-and-exit/can-users-really-switch-providers.md).
