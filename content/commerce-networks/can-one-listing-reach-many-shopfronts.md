---
description: "Let competing shops sell from the same stock, then follow the charges and the right to confirm the last order."
---

# Shared product listings and competing shopfronts

Bob lists a loaf for £2. A neighbourhood shopping app displays it beside the collection times. A national shop shows a delivered price. A [purchasing agent](../choosing-a-network/what-could-superintelligence-change.md#who-controls-the-agent-that-chooses) finds it while looking for bread for a school. All three can use the same offer if they agree how to identify the product, check availability and place a binding order. Each can decide independently whether to recommend it.

Keeping the bakery's offer available across shops gives Bob another route to customers when one increases its charges. That advantage disappears if all three must buy placement from the same search service—or if one default purchasing agent collects commissions to steer orders towards preferred shops.

## Who can sell the last loaf?

Start with one catalogue maintained by the bakery or someone it appoints. Give each offer a stable reference, a version, a price, a quantity, terms for collection or delivery and an expiry time. Let competing services copy offers that the seller has made public. Reserve customers' names and addresses for the providers that need them to complete an order. Beyond simple items like bread, comparing identical products across thousands of shops requires **canonical product identifiers** (such as GS1 barcodes) and counterfeit checks—a curation layer that can become a new central bottleneck unless governed openly.

At 7.54 am both shops see one loaf left. Alice presses "buy" in the local app just as another customer orders through the national shop.

1. Each shop sends a request with its own order reference and the terms its customer saw. The bakery's stock service grants one short reservation. The other customer can join a queue or decline.
2. The successful shop arranges payment. The bakery confirms one sale against the reservation. If the reply is lost, the shop asks about the same reference before trying again. A repeated message should return the original decision.
3. If the time limit expires, check whether the sale was already confirmed before releasing the loaf. Cancel an unused payment authorisation. If money has already moved for an order that failed, [agree who returns it](who-refunds-the-buyer-when-an-order-fails.md).

Only the parties selling that last loaf need to share this decision. The bakery could also allocate ten loaves in advance to each of two shops. They could sell during a connection failure, but one might turn people away while the other has bread left over. Use separate allocations where continuing to sell matters more than directing the final units to whoever asks first.

An agent could reserve the whole stock at every nearby shop to guarantee one order. Limit how much can be reserved, charge for scarce capacity that goes unused where the loss warrants it and [count outstanding commitments across shops](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md).

## How much does the bakery keep?

An integrated marketplace can provide a familiar checkout, delivery, refunds and a single support service. Give the competing shops the same obligations. Suppose 1,000 customers each buy eight £2 loaves and pay £4 for delivery. Each pays £20. The same delivery costs £4 under either arrangement.

| Cost to the bakery per order | Integrated marketplace | Independent services |
| --- | ---: | ---: |
| Marketplace charge including checkout, support and protection | £3.00 | — |
| Listing and stock management | Included | £0.50 |
| Buyer app | Included | £0.80 |
| Handling payment | Included | £0.20 |
| Running the shared service | Included | £0.10 |
| [Support, returns and buyer protection](who-refunds-the-buyer-when-an-order-fails.md) | Included | £0.40 |
| Extra work for the bakery coordinating suppliers | — | £0.40 |
| Total before delivery | £3.00 | £2.40 |
| Left after delivery and these costs | £13.00 | £13.60 |

The bakery gains £600 on 1,000 orders before any cost of joining. Ingredients and baking cost the same in both cases. An extra 60p per order for the only search listing that reaches customers would absorb the whole gain. Alternatively, an integrated shop that can provide equally reliable delivery for £3.40 and pass the saving to the seller would draw level. That is a real saving in the service if less work delivers the same result.

Now test the strongest real-world advantage of integrated marketplaces: **multi-seller baskets and customer acquisition**. Suppose Alice buys bread from Bob, milk from a dairy and apples from a farm shop in one order. An integrated fulfilment network can ship all three in one £4 van drop; three unbundled sellers dispatching separate £4 couriers cost £12—an £8 logistics penalty that swamps Bob's 60p fee saving, especially if Alice already holds a free-delivery subscription. Similarly, the 80p buyer-app allowance omits **customer acquisition cost**: attracting buyers from scratch is expensive, which pushes open buyer apps either towards heavy launch subsidies or towards re-concentration in a few existing super-apps. Open commerce can narrow the logistics gap only through **shared local consolidation hubs** and open courier networks available to independent sellers on equal terms.

Give the bakery the opportunity to **use both**. Suppose joining costs £180 and the saving applies only to orders that move to the new service. It takes 300 such orders to recover the cost. If only 100 move, the bakery loses £120. Extra sales require a separate comparison using the contribution after ingredients, labour and any unsold bread.

## What could keep one marketplace in control?

A shop running a delivery fleet may offer genuinely faster service. Let buyers choose by delivered price, reliability and returns. Give an independent courier the opportunity to qualify on the same evidence. If only the shop's own fleet can obtain the badge required for prominent placement, ask what protection the restriction supplies beyond an independently checked delivery record.

In 2023 the [UK Competition and Markets Authority accepted commitments from Amazon](https://www.gov.uk/cma-cases/investigation-into-amazons-marketplace) addressing seller information, selection of the offer in the Buy Box and negotiation of delivery prices for Prime orders. These are examples of decisions that can shape competition inside an integrated service. Accepting commitments leaves open how the same customers would fare under a different design.

An open network can reproduce every one of those problems. Try listing through a second supplier, compare response times for identical stock changes and record how often an available product disappears before a buyer sees it. Distinguish paid placement from the results the buyer requested. Let sellers choose whom to share detailed sales information with and [take evidence of past performance](can-buyers-trust-a-seller-who-changes-apps.md) to competing shops.

India's Open Network for Digital Commerce (ONDC) describes [seller services](https://www.ondc.org/pages/seller-network-participants.html) that help suppliers put their catalogues online and [buyer apps](https://www.ondc.org/pages/buyer-network-participants.html) that handle shopping and customer support. That division is feasible, yet operational experience shows real friction too: high buyer-acquisition costs concentrated retail traffic in a few large buyer apps, stale small-seller stock records raised cancellation rates and [retail order volumes contracted once launch subsidies tapered](../evidence-and-adoption/what-working-networks-deliver.md#could-sellers-reach-buyers-without-surrendering-the-shopfront). Establishing a gain for small sellers requires actual receipts after promotion, logistics, rejected orders, support and any temporary subsidy.

Start by opening listings and order confirmation to competing shops, with payment through an existing service. Keep the integrated option for buyers who value its guarantee or lower total price. Extend shared rules where they make that guarantee available from more suppliers. Buyers should be able to change shop without requiring every seller to join a new marketplace or acquire its coin.
