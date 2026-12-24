---
description: "Compare the ways digital signatures could stop being reliable, then follow a disputed payment through two successor networks."
---

# Network recovery after a loss of trust

Alice says she never approved the [two tokens paid to Bob for a loaf](../how-transfers-work/when-can-the-baker-spend-the-money.md#what-did-bob-earn). The operators can no longer establish whose instructions to recognise. The network splits. One group keeps the latest record, where Bob has the tokens. The other returns to an earlier record, where Alice has them. Both groups can run the software. Which of them can collect £2 from the issuer?

Now suppose the same dispute affects who controls the community treasury, who can vote on its future and who can give the operators their next instruction. The community may have to rebuild the service on different terms.

## How could the evidence stop being reliable?

A digital signature lets operators check that whoever sent an instruction holds a secret key. It says nothing about how they got the key. The evidence can fail in several ways and they call for different preparation.

| Cause | Whose payments are in doubt? | Is there something to move to? | How much warning? |
| --- | --- | --- | --- |
| Keys stolen from one wallet or custodian | Its customers | Yes, new keys, though the thief may move first | Usually none |
| A flaw in widely used software | Everyone using that version | Yes, once a corrected version is ready | Often none |
| Quantum computers able to break today's signatures | Anyone whose public key is exposed (reused addresses, active validator keys or dormant accounts that never migrate) | Yes, new kinds of signature are already standardised, though larger signatures cut throughput | Probably years for signatures; encrypted history is already exposed to "harvest now, decrypt later" |
| A mathematical result such as P = NP with a practical method | Potentially everyone, including users of replacement signatures, hashes and encryption | Perhaps not—hash-chained ledgers and proofs of storage would fail alongside signatures | Unknown |
| Consensus cartel, oracle corruption or hostile governance takeover | Every participant relying on the captured operators, price feeds or custodian-directed votes | Yes, via a community fork, replacement operators or a separate institutional record | Sometimes days; sometimes none |

The third row already has a timetable. The US standards institute, NIST, [plans to deprecate the signatures most networks use today after 2030 and disallow them under its standards after 2035](https://csrc.nist.gov/pubs/ir/8547/final). Its standards bind US government bodies. An open network has to agree its own dates, budget for the extra size and verification cost of post-quantum signatures (often kilobytes rather than 64 bytes) and remember that encrypted records already stored publicly can be copied today and decrypted once capable machines arrive ("harvest now, decrypt later"). Decide what happens to coins whose owners never respond, especially accounts whose public keys are already visible on the ledger. Leaving them lets the first person with a capable machine take them. Freezing them takes property from someone who may simply have missed the notice.

[P = NP](https://www.claymath.org/millennium/p-vs-np/) is the most far-reaching case. It would mean that any yes-or-no problem with short, efficiently checkable evidence for yes could always be decided in polynomial time. That still allows impractically long calculations. The [practical consequences](https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf#page=91) depend on what people can actually do at the scale and cost involved. If the method were practical, it could break cryptographic hash functions and symmetric encryption as well as replacement signatures—collapsing hash-chained ledgers and content addressing together and leaving only physically authenticated channels, information-theoretic schemes or accountable institutions.

In practice, non-cryptographic losses of trust—such as a validator cartel halting or censoring blocks, a corrupted price oracle or exchanges using customer balances to hijack a governance vote—occur far more often than broken mathematics, and trigger the same split over which record to recognise.

Take the hardest version: evidence used to authorise payments and changes of control stays unreliable across many services for years. The answers also help in the milder cases, where the dispute ends once people move to new keys or fork away from a captured operator group. A separate question is whether cheaper computation could help pay for the recovery. Test both while people can still agree on a starting record.

## What would a community have to recover?

A [blockchain](https://csrc.nist.gov/topics/technologies/blockchain) uses digital signatures for transactions and rules for reaching agreement on the record. If operators can still agree about what they received, they may be able to keep recording orders while [authority to spend remains disputed](../web3-networks/how-web3-networks-operate.md). If the order of events is also in doubt, even an instruction everyone accepts may have spent money already used elsewhere.

| Right at stake | What the two records leave open |
| --- | --- |
| Redeem a token | The issuer owes £2 in total under the original terms. It needs a rule for deciding which claim to honour and who bears any loss on the loaf. |
| Spend a network coin | Neither group has promised to buy Bob's fee coins. Their worth depends on which operators accept them, who still wants the service and what buyers offer. |
| Collect a debt | A lender may hold a claim against Alice and a recorded interest in her coins. Which record does the borrower recognise and can another lender claim the same security? |
| Direct an automated service | Alice may have cancelled a standing order after the earlier record. A return to that record could revive a permission she withdrew. |
| Govern and leave | Different owners could win each [vote on the disputed balances](who-can-change-the-rules.md). The old treasury may still owe a departing contractor for work already accepted. |

For global stablecoin arrangements the [Financial Stability Board recommends](https://www.fsb.org/2023/07/high-level-recommendations-for-the-regulation-supervision-and-oversight-of-global-stablecoin-arrangements-final-report/) a robust legal claim and timely redemption. Check the actual terms. The recommendation supplies no guarantee for a particular holder. Where the issuer recognises neither successor, a person may need to claim directly against it.

## Can the network afford to carry on?

Use the [100 members and £10,000 budget](../choosing-a-network/who-pays-and-who-gains-control.md) paired with the [10,000 coins from the holding charge example](../web3-network-coins/can-a-coin-keep-the-service-running.md#which-payments-reach-the-budget), worth £1 each. The treasury has already collected the coins. Keep the quantity fixed. Suppose cheaper planning brings a binding quote for the same year's service down from £10,000 to £6,000. In the two disrupted cases assume buyers still recognise the treasury's right to sell all its coins, but offer only 50p each. These are illustrative prices.

| Scenario | What the treasury can spend | Cost of the work | Result |
| --- | ---: | ---: | --- |
| Existing baseline | £10,000 | £10,000 | Covered |
| Cheaper computation | £10,000 | £6,000 | £4,000 left |
| Loss of trust | £5,000 | £10,000 | £5,000 short |
| Both together | £5,000 | £6,000 | £1,000 short |

In the last case a £10 contribution from each member could close the gap. Now suppose nobody can establish who may instruct the treasury. Until that changes, the members need £60 each from an independent source to keep the cheaper service running. A contractor can still demand payment under an existing agreement. A second copy of the 10,000 coins adds no second commitment from buyers.

Ask who can afford the contribution. If the mill covers £6,000 in exchange for exclusive access to every shop's orders, the service survives at the cost of the independence members wanted. Compare a smaller service, shared funding from several customers and a temporary subscription with a waiver for small traders. Keep enough independently accessible funds for claims and [exit](can-users-really-switch-providers.md) before commissioning improvements.

## Would open participation still be worth keeping?

**Keep open operation where members can independently recognise legitimate instructions.** The strongest reason is a seller who would otherwise be excluded by every incumbent. Test whether a stranger can join, receive payment and leave without a founding operator's permission. If a single committee must approve every new owner indefinitely, describe that power to customers even if anybody can run the software.

**Share responsibility among local associations where members can vouch for one another.** The associations could recognise local balances, set limits on trade between groups and guarantee agreed payments. A newcomer or a remote customer may have nobody to speak for them. Offer an independent appeal and publish refusal rates. If every association relies on one outside register, they may all lose the same customers at once.

**Separate the service from its money where a dependable issuer is available.** Keep an open market for bakery orders and let customers pay through competing providers, a public service or cash on collection. The mill can accept orders without controlling who joins. A payment provider able to bar the same shops can still defeat the arrangement. Compare the cost of a second route with the cost of restoring the coin.

An accountable single provider may be cheaper for a small group with enforceable rights and a credible way out. If none of these arrangements can honour existing commitments, stop accepting new balances and [settle outstanding claims](when-a-transfer-goes-wrong.md). Preserve the order service only if it can operate separately.

How much of the £60 advance could each member get back? If the treasury later releases only £5,000, it can return £50 each before any costs, assuming no other claims have priority. The remaining £10 each is a loss to the members unless somebody else pays. If ten members cannot advance anything, the other 90 must find an average of £66.67 each at the outset. A unanimous vote to continue provides no assurance that the people asked to advance funds can afford to do so.

Publish the terms of any advance before taking it. A financier willing to cover the whole interruption may seek permanent control of admissions in return. Compare a time-limited claim on future receipts, a smaller service and a move to another operator. Keep a way to challenge older claims even if members close the network.

## What would justify a move?

With advance warning, such as the timetable for quantum computers, let users confirm outstanding orders, repayment rights, votes and withdrawals through independent channels while the original record is credible. Verify that a rival can honour one of each. Set a date after which the former provider cannot act on a transferred permission. Allow for absent holders, minimise disclosure and fund a route for late claims.

With conflicting records, use the last agreed position as evidence and hear claims arising since then. Ask the issuer, the mill and the baker what each can establish independently. Restrict any temporary panel's power to the decisions members entrusted to it, disclose conflicts, set an expiry and provide review outside the panel. If no such mandate exists, seek fresh agreement or use the applicable dispute process.

Try the replacement with a new shop, a member overseas and someone who disputes the result. Compare time to spend, refusal, cost, privacy and the ability to reverse a wrong decision. Restore a shared currency only if it improves those outcomes enough to justify putting them at risk together again.
