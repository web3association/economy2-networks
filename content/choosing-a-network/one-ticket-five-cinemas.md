---
description: "A transferable cinema ticket shows when a shared record helps, what happens offline and who should bear a mistake."
---

# Single-use rights and conflicting claims

A festival sells tickets to a live performance shown at five cinemas. One ticket lets its holder attend once, at any cinema with a spare seat. Friends can give tickets to one another. The organiser wants to honour every valid booking without building a permanent record of who went where.

A [warehouse receipt](../how-transfers-work/who-can-collect-the-flour.md) can be pledged and partly redeemed over time. Here the whole right expires tonight. Each cinema could check that the organiser issued a ticket. That leaves two questions unanswered. Has somebody else already used it? Is there a seat at this cinema?

## Which promise is the festival selling?

Suppose each cinema has 100 seats. Selling 450 tickets leaves 50 seats free across the town. If 150 people arrive at the first cinema, at least 50 need a different venue. A register showing exactly 450 valid tickets gives no guarantee of 150 seats at one venue.

A booking for a specified seat gives the customer certainty. A ticket valid anywhere gives the customer flexibility. To promise both, the festival would have to reserve space at every possible venue or guarantee an acceptable alternative, such as a second screening. Give people a way to reserve a venue before travelling and disclose what remains uncertain. Customers unable to reach another cinema have the most to lose from a promise subject to capacity.

## What does the network need to remember?

Imagine Alice gives Bob a copy of her ticket and goes to another cinema with the original. The two doors open at the same time.

| Rule | Decision at the door | Cost of the rule |
| --- | --- | --- |
| Assign each ticket to one venue | Check a local list and mark it used once | A change of venue needs a confirmed release or a new ticket |
| Check a common register | Admit the first accepted instruction and reject a second use | Each door needs access at the busy moment and a way to resolve a disputed refusal |
| Accept some tickets offline | Keep a local record and reconcile later | Two cinemas can admit against one ticket and the organiser needs a budget for conflicts |
| Allow a named transfer before entry | Cancel the first ticket and issue a replacement for Bob | A service must be available to transfer it and handle lost credentials |

The first entry in a register can still be the wrong admission. A person who copied a ticket could arrive before its owner. Cryptography alone stops someone forging an unissued ticket, and rotating short-lived codes can deter static screenshots, yet neither stops a valid holder double-spending one ticket across two disconnected doors—only a shared online state or venue-specific assignment resolves that conflict. Keep evidence of authorised transfers, set a time by which a steward can admit a wrongly excluded person and state which costs the organiser will cover if the hall is full. A refund may mean little once a unique performance is over.

Organisers also sometimes look to shared ledgers to enforce **secondary-market resale price caps** against scalping. A protocol rule can cap the on-chain transfer price, but cannot prevent a reseller from transferring the ticket at face value while collecting an extra cash side-payment—or selling the whole wallet holding the ticket—off-chain. Enforcing non-resale or face-value resale depends on identity checks at the door or an organiser-controlled refund-and-reissue queue, not merely a shared ledger.

## Can the door stay open during an outage?

Try two ways to handle a ten-minute interruption. In this hypothetical screening, 100 genuine customers are waiting and there are also six attempts to reuse tickets at different venues. Assume there are enough seats at the affected cinemas.

* Waiting for the register makes 30 people miss the opening. At £8 of lost value each the estimated loss is £240.
* Local checks admit everyone, including the six repeat users. If each extra admission entails £2 of staff time at the door and sorting out the records costs £60, the extra cost is £72. Immediate admission saves £168 on this measure.

Now let all six repeat users arrive at a single cinema with 100 seats already reserved. Admitting them early displaces six people with legitimate bookings. Assume each displacement adds £40 of harm to the same £72 cost, and the delayed customers under the waiting rule still have reserved seats. The offline option costs £312. Waiting saves £72. If even one displacement breaches the festival's guarantee, the organiser has a reason to exclude that option before doing the sums.

A compromise is to admit offline only against an advance venue reservation, with all entrances at that cinema sharing one local list. Customers who keep their choice of venue wait. Check who tends to need that flexibility. A worker who learns their finishing time just before the performance may bear most of the cost.

With the same six repeat admissions, how many genuine customers could lose a seat before waiting costs less? Four displacements cost £72 + £160 = £232. Five cost £272. The choice changes between four and five. An usher who can see how many seats remain might safely admit flexible ticket holders at a nearly empty venue while directing a full one to protect its reservations. A person sent elsewhere needs enough time to arrive before the performance.

## Does every cinema need a copy of every sale?

The door needs to know whether a ticket is eligible, which show it admits someone to and whether it has been used. The box office may need to retrieve the purchaser's details for a refund. Other customers have little reason to know either. Keep contact details separately, restrict who can link them to admissions and decide when to delete the link after disputes close. Even a nameless public list can reveal attendance if buyers reuse identifiers.

If one festival runs every venue and can resolve disputes, start with its register and local reservations. Where independent cinemas need to check a festival's revenue split, signed admissions and a joint audit may be enough. A shared service becomes useful when the cinemas need to accept transfers between themselves while the festival is unavailable. An open record deserves the extra cost and privacy exposure only if additional operators can resolve a real exclusion problem.

Even then the venue controls its doors. A competing operator can record a transfer. It cannot find a seat in a full cinema or require a hostile steward to let someone in. The case for [changing who sets the rules](../governance-and-exit/who-can-change-the-rules.md) depends on who can deliver the promised admission.
