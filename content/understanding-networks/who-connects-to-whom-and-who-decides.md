---
description: "Trace one order through four ways of connecting buyers and sellers and find who can stop the sale in each."
---

# Network structures and control

Two neighbours can use different shopping apps to order from the same bakery. They may have a choice of two independently run markets. They may also have a choice of two ways to see the same market, run by one firm with the power to remove the bakery from both.

To distinguish the two, trace an order from the customer's screen to the baker's counter. Then follow a request from a new supplier to join.

## Four ways to order the last loaf

Suppose the customer knows the bakery's name and wants confirmation that a £2 loaf will be waiting at noon. Each route below carries the order in one direction and a reply in the other. Each can work with ordinary money.

| Arrangement | Route to the bakery | Who can prevent a sale? |
| --- | --- | --- |
| One service | Customer → marketplace → bakery | The marketplace can remove the listing or block the customer |
| A direct connection between two providers | Customer → buying app → bakery's order service → bakery | Either provider can refuse the connection |
| A federation of independently run services | Customer → local service → bakery's service under common rules → bakery | Each service chooses which others it deals with, subject to any agreed duties |
| Independent publishing with competing aggregators | Customer → chosen search engine or reader → bakery's own web address → bakery | Whoever controls domain resolution or the dominant search index can hide the bakery |
| A jointly maintained market | Customer → chosen app → shared order book → bakery | Those who decide which orders enter the book, or who may use it, can exclude a participant |

A customer could also telephone the bakery. That route needs no common marketplace and may be enough for a regular order. It helps less when the customer is looking for an unfamiliar supplier or depends on the marketplace for a guarantee.

## Which decision needs to be made together?

**One service.** In a centralised market one operator can check stock, reserve the loaf and tell the buyer where to complain. The bakery need learn only one system. Where it can list elsewhere as well, and customers can easily compare offers, this may serve both well. If every useful listing depends on one operator, a refusal there can end the bakery's trading day.

**Direct connections.** A neighbourhood buying club can agree terms with the bakery's supplier of ordering software. The club can take responsibility for refunds and the supplier for reserving stock. They can adapt the rules to local needs. A second club may have to negotiate all over again. A large supplier can give its own app a year of advance access to a new booking system before allowing any club to connect.

**Federation.** Independent services adopt common rules for finding one another, exchanging orders and reporting the result. A new club can use the same method to reach many participating shops. The shops keep their own stock records. Federation can use direct connections. Its advantage here comes from reusing a common agreement across many relationships. If each provider can still demand a separate negotiation, much of that advantage disappears.

**Joint operation.** Several providers might maintain a common book of reservations. They agree which entry counts when two customers ask for the same loaf. The bakery can use another operator if its usual one disappears, provided the others can keep accepting entries. The participants now need to agree how to correct mistakes, cover the costs and admit an operator. If the bakery can reliably confirm each reservation itself, a market-wide order book may add little.

A federation can share a directory without sharing stock records. A joint order book can belong to one cooperative that contracts the work to a single provider. A buyer and seller can exchange messages directly, keeping their own copies, while using a common payment network. These combinations let the parties share just the decision that would otherwise fail.

## How many independent decisions are there?

A service can be **distributed** across many machines. If one firm controls them all, each may stop accepting the bakery's orders at the same time. Distribution can help with a broken machine while leaving a disputed refusal untouched.

Control is **decentralised** to the extent that separate people or organisations can make decisions independently. It can vary within the same network. A thousand shopkeepers may decide their own prices while a single operator decides which shops a customer can see. Even if each shop runs its own search service, the supplier of the buyer's app might select the default and make it difficult to change.

Try three changes to the example.

1. **The marketplace removes the bakery.** Can an existing customer still place the order elsewhere? Can someone who has never heard of the bakery find it? A working link for regulars and a choice of search services solve different problems.
2. **The largest software supplier leaves.** Can someone else implement the [protocol](what-should-a-public-protocol-guarantee.md), import outstanding orders and issue confirmations the shops will accept? A public description of the messages may be available while authority to issue confirmations stays with the departing supplier.
3. **The bakery repeatedly accepts money and fails to deliver.** Who can warn customers, stop further orders and hear the bakery's appeal? A second route that bypasses every protection can move the loss to the next buyer.

## When is one shared facility worth keeping?

Where a single service can be held to its promises and replaced in time, start by comparing the cost of [enforcing fair access](../choosing-a-network/who-should-own-the-network.md) with the cost of duplicating the work. When many independent providers can each answer for their own customers, try common rules for [connecting them](../choosing-a-network/can-separate-providers-work-together.md).

If independent answers could leave two people with incompatible claims, establish [which decision must be consistent](../choosing-a-network/who-should-keep-the-record.md) and how quickly. Then ask who can be trusted to make it. Opening the work to additional operators helps when they can carry out a legitimate order over an unjustified refusal. It does little when every one of them still needs the same firm's permission.
