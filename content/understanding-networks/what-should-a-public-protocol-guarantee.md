---
description: "See what two independently built apps must agree on to accept an order, honour a cancellation and keep working through a change of rules."
---

# What should a public protocol guarantee?

A buying app sends "one loaf, £2, collect by noon". The bakery replies "received". The customer sets off to collect it. At the counter the baker explains that the app merely joined a waiting list.

Both services understood the words. They disagreed over what the reply committed the bakery to do.

A **protocol** sets rules for how participants communicate and respond. A public protocol should allow independent providers to build services that work together and to check when another participant has broken the rules. A buyer still needs someone answerable for a loaf that fails to appear.

## What can another provider do without asking permission?

Consider four different freedoms.

| What is available? | What a newcomer can do | What may still be missing |
| --- | --- | --- |
| A public specification with permission to implement it | Read the rules and build compatible software | Enough detail to handle failures in the same way |
| Open-source software | Inspect, run, adapt and share the code under its licence | The records, equipment and authority needed to serve existing users |
| Independent operation | Run a service and answer to its own customers | A connection to the other providers its customers need |
| Fair access | Connect on terms it can check and challenge | The ability to replace whoever sets or enforces those terms |

A public protocol can support proprietary and open-source apps alike. Check patent and intellectual-property terms as well: a published specification encumbered by restrictive patent licences can still block independent implementations. An openly licensed working example lowers the cost of getting started. A second implementation built from the written rules exposes ambiguities that two copies of the same code could share. A standard defined in practice by whatever one program happens to do leaves its maintainer considerable power.

The [ActivityPub standard, section 2](https://www.w3.org/TR/activitypub/#conformance), allows a server to implement the rules for exchanging messages with other servers, the rules for communicating with a user's app or both. Two cooperating servers therefore tell us very little about which apps a person can choose. Ask separately whether a person can [move their account to another host](../social-media-networks/can-i-change-apps-and-keep-my-audience.md).

## What must the rules say?

Give the order a reference both sides can recognise. Identify the seller, the offer, quantity, total price, time zone and expiry. Distinguish an enquiry, a temporary reservation and an accepted order. Agree when the buyer may cancel, who can collect payment and which confirmation the seller must honour.

Now let two teams build the buyer's and seller's services independently. Test the following cases before relying on either.

| What happens? | What would count as agreement? |
| --- | --- |
| The baker accepts, but the reply goes missing | The app can ask about the same reference and learn the outcome without placing another order |
| Two customers request the last loaf | At most one receives an unconditional acceptance unless the baker has guaranteed another loaf |
| A cancellation and an acceptance cross | Both sides can identify which rule decided the outcome, who owes a refund and where to challenge it |
| The buyer orders privately | The seller can fulfil the order without publishing the buyer's name to every other shop |
| The seller changes provider after accepting | The new service can verify the order and the buyer can still claim the agreed remedy |

Publish example messages, expected replies and tests anyone can run without real customer information. Switch the two teams' roles. A provider can pass every example and still delay a rival's real orders. Compare the price, error rate and time to get a usable answer for the same request under the same load. Include attempts refused before reaching the queue.

## What can providers decide for themselves?

Keep the meaning of "accepted" common. Leave the appearance of the shop, recommendations, delivery options and additional guarantees open to improvement. A shop can offer a new service, such as reserving a loaf until closing time, if other apps can tell whether that option was accepted. A customer who asked for the longer hold must have a chance to decline a shorter one.

Adding every feature to the common rules can make a small shop pay for work it will never use. Standardising too little lets the largest service make an exclusive feature indispensable. If nearly every buyer comes to require the longer hold, check whether independent apps can obtain and offer it on comparable terms. That change could justify extending the common rules.

## Who can refuse a connection?

Publishing rules need not give strangers access to private messages, account balances or computing jobs. The UK's [Open Banking Directory](https://www.openbanking.org.uk/Directory/) illustrates an additional step. Participating organisations enrol and manage the credentials needed to connect to account providers. A developer can read a specification without receiving anyone's permission to act for them.

Require evidence proportionate to the risk. An app that displays public offers might need little more than a limit on repeated requests. A service able to charge customers may need to demonstrate consent, cover for losses and a route to refunds. Let a rejected provider learn what failed, correct it and seek [independent review](../governance-and-exit/who-can-change-the-rules.md). A community can refuse unwanted contact without giving up its own right to choose providers.

## What happens when the protocol changes?

Suppose a new version makes reservations expire after five minutes. An older app promises fifteen. If the seller silently switches, someone arriving after eight minutes could lose a loaf the shop had agreed to hold.

Identify the version on each accepted order and honour that commitment until it expires. For new orders, let both services confirm which terms they support. Reject incompatible requests before taking payment. Publish a change, its cost and test cases early enough for small providers to respond. Fund help with migration where the common benefit justifies it. Set a date to close the old route and check who would still lose access.

Keeping every old version indefinitely can make changes unaffordable. Urgent faults may require stopping new orders sooner. Provide a separate way to inspect earlier commitments, collect goods and settle claims. If the largest app alone can force a change by refusing the existing rules tomorrow, the network still needs an answer to [who can change the rules in practice](../governance-and-exit/who-can-change-the-rules.md).

## Why can open protocols still stall or re-centralise?

Two real-world pressures favour integrated platforms even when a public protocol is free to implement.

* **Protocol ossification.** Updating a standard used by hundreds of independent providers can take years of committee negotiation, whereas one integrated firm can ship new checkout flows, dispute safeguards or fraud controls in weeks. Design the protocol with a minimal, stable core and room for optional extensions so routine improvements do not require universal consensus.
* **Spam and deliverability moats.** Open email protocols (SMTP) allow anyone to run a mail server, yet a handful of large inbox providers now filter most messages to fight spam and phishing. New independent servers are routinely blocked or sent to spam folders, pushing senders back towards the largest hosts. As [superintelligence makes convincing fake messages and accounts cheaper](../choosing-a-network/what-could-superintelligence-change.md#how-many-of-the-participants-are-real), open networks need transparent sender-reputation appeals and independent verification routes so abuse prevention does not become a quiet barrier to entry.
