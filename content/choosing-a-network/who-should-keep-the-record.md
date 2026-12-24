---
description: "Decide which claims need one consistent answer and compare different ways of keeping that answer available."
---

# When do people need a shared record?

Two services carry the same post announcing the bakery's opening hours. One shows it immediately and the other ten minutes later. Readers can still use both. Now imagine two cinemas accepting the same [single-use ticket](one-ticket-five-cinemas.md) ten minutes apart. Each has checked the ticket. Between them they have sold one admission and provided two.

The cinemas need a consistent decision on whether the ticket is still available, or an agreement about who bears the cost of exceptions. They can ask the issuer each time, allocate each ticket to one cinema before the showing or maintain a common record of admissions together. Asking the issuer puts one service in charge. Allocating tickets in advance lets each cinema keep its own records but limits the holder's choice. A decision that everyone must recognise and a record that everyone can update are different things.

## What can a record settle?

Timing can matter for a post too. A bakery might withdraw a private invitation. Its host can stop new deliveries but cannot make readers forget what they saw. Agree which changes other hosts must honour, how quickly and what to do when a copy remains available. Putting every post on a permanent public record could make the harm worse.

Suppose five bakeries settle invoices with the same mill. The mill disputes the date on a delivery receipt. One bakery also owns the payment service. The [power to block a rival's payments](who-should-own-the-network.md) calls for a different remedy from a dispute about a delivery date. Several computers can agree on the time a receipt entered a register. Someone still needs evidence of when the flour arrived.

The same limit applies to a [computing job](../distributed-computing/what-computing-work-should-earn-a-payment.md) or a [storage contract](../distributed-storage/will-the-archive-be-there-when-i-need-it.md). Agreement that the provider was paid cannot establish whether the result was useful or the archive can be recovered. Specify what the provider can demonstrate independently before deciding how to record it.

## When is a shared record worth keeping?

If the only question is what the mill delivered to one bakery, signed receipts held by each can suffice. A neutral adjudicator can compare them. A transferable receipt raises a different issue. Two bakeries might present the same right to collect flour. Both need to know which transfer counts and whether the mill has already delivered. A single authoritative register, linked registers with a settlement agreement or one register maintained jointly can each answer that question. Only transfers that can conflict need a decision about which comes first. The bakeries can settle two unrelated invoices independently.

If only a daily net payment goes between the firms, compare exchanging invoices and settling the difference through a bank. The firms can keep individual prices private. If a receipt changes hands several times before collection and the mill must deliver immediately, waiting until evening can leave several buyers exposed. Establish the maximum value at risk during the delay and who guarantees it. Two [cooperatives settling the difference](can-separate-providers-work-together.md#how-much-must-change-hands) can owe £1,000 at the close of business and still need £9,000 of cover at noon if £9,000 goes out in the morning and £8,000 returns in the afternoon.

## Three ways to admit a new bakery

| Organisation | Who can admit the bakery and order its payments? | Strongest protection | What could still go wrong? |
| --- | --- | --- | --- |
| One operator with an enforceable duty | A provider under public or contractual rules | An identified party must restore service and compensate for a breach | An appeal that takes a week misses today's delivery |
| A consortium | Named operators under a membership agreement | Members can verify orders independently and continue after one leaves | Existing firms may agree to exclude competitors |
| An open network | Operators meeting published conditions can enter and propose updates | Traders can bypass an obstructive operator if other independent operators can finish the transfer | One provider can control the wallets, connections or resources required to join |

Suppose a consortium requires three of five firms to admit a member. If one firm objects, four remain. Three firms with the same owner can admit allies and exclude rivals. Requiring four votes gives any two firms a veto. Strengthening the admission rule can make exclusion easier. A right to join on published criteria, independent adjudication and a temporary route for disputed applicants may protect newcomers better. This voting example concerns membership. Keeping multiple copies of a transaction history consistent during failures needs a separate [agreement procedure](../web3-networks/how-web3-networks-operate.md).

An open network offers a stronger remedy if there is no credible body to enforce those rights. Test whether a new bakery can actually obtain service, afford the fees and find another operator. Sharing a record across untrusted operators is also inherently harder than running one database: tolerating malicious participants (not merely crashed machines) requires stronger agreement rules, and during a communications split operators must choose between halting updates or risking conflicting claims. A trusted issuer able to freeze its digital tokens—the payment claims recorded on the ledger—can still prevent the purchase. If the harm is a refusal by the mill to deliver flour, even a perfect transfer record cannot compel performance.

## What do existing systems demonstrate?

[Project Hamilton](https://www.bostonfed.org/publications/one-time-pubs/project-hamilton-phase-1-executive-summary.aspx) tested two designs for a payment processor under a single trusted operator. Both used multiple computers. One ordered transactions and peaked at about 170,000 per second. The design without a single ordering server reached about 1.7 million and did not produce the same ordered history. These were prototype results under the team's workload. They demonstrate a design trade-off within one trust model. They cannot rank a central bank against an open network serving strangers or tell a shop how often its customers will be refused.

[Hyperledger Fabric](https://hyperledger-fabric.readthedocs.io/en/latest/whatis.html) supports shared records among identified participants without requiring a native cryptocurrency (a ledger's own digital coin). The organisations can agree how to admit operators and pay for the service. Requiring agreement among known participants can be exactly what competing firms want. It cannot answer the objection of someone all those firms want to exclude. An [open network](../web3-network-coins/role-and-necessity-of-the-network-coin.md) must find another way to pay for the work and decide how much influence to give each operator. Open public ledgers such as Bitcoin, Ethereum and Solana demonstrate continuous global operation without a single gatekeeper, at the cost of fee volatility during congestion, public transaction visibility and dependence on external exchanges or wallets.

## How much is independence worth?

Suppose a dedicated local provider costs £6,000 a year, a consortium £8,000 and running a dedicated open network £10,000. Include equipment, dispute handling, privacy and backup services in each. Adding independent appeals and a fallback for £1,000 brings the first option to £7,000. The consortium must justify another £1,000. Avoiding 50 additional failed deliveries worth £20 each would just cover it. Count the loss after rescheduling and substitute supplies. Show separately who receives a refund.

In practice, a small group rarely builds its own global open ledger from scratch—a £10,000-a-year bespoke open network would lack the economic scale to resist takeover. Instead, small communities usually **share an existing public ledger** (paying modest per-transfer fees rather than a large fixed infrastructure bill), trading fixed operating costs for conversion spreads, custody work, external governance risk and global congestion spikes. Compare both the bespoke consortium and the full cost of using an existing open network on the same 10,000 orders.

If every participant must be able to make an essential purchase, an option that denies this to one bakery may be unacceptable at any saving. Specify that requirement first and compare the cost of meeting it. An open system earns the extra £2,000 over the consortium only if the access, resilience or independence it adds warrants the cost. Check the real distribution of operators. Repeating the same failure on five machines adds little. [Follow 300 orders at risk](can-people-still-trade-when-a-provider-fails.md) to see when an extra operator helps and when a faster appeal achieves more.

The £1,000 difference assumes the £8,000 consortium already includes protection as good as the improved single service. If it too needs the £1,000 addition to honour the same promise, compare £9,000 with £7,000. At £20 per recovered delivery it must now save 100 more orders to break even. The test changes again if the two services fail together. Pay for an alternative only after establishing which additional orders it can complete.

## What should each party be able to prove?

A customer needs evidence of the instruction, the amount and the outcome. An operator needs enough information to reject an invalid transfer. A reviewer needs evidence to decide a dispute. Other traders rarely need to see what the bakery paid for flour. Compare a shared total and private receipts with publishing every sale. Remember that copies kept by independent operators may be hard to recall after a mistake.

Before switching, rehearse an operator's departure, an incorrect payment, a contested order and a loss of connectivity. Specify which entries are final, how to make a compensating transfer, who can authorise it and where the funds come from. The [CPMI framework](https://www.bis.org/cpmi/publ/d157.pdf) gives questions for assessing settlement, governance and operational risk. Compare what it costs to [switch providers with orders still pending](../governance-and-exit/can-users-really-switch-providers.md). The [funding comparison](who-pays-and-who-gains-control.md) asks whether the proposed service can survive its first bad year.
