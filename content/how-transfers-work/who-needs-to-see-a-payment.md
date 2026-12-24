---
description: "Trace a refund after a customer switches providers, compare ways to check a payment without seeing it and test what each party can learn."
---

# Payment privacy and verification

Bob charged Alice twice for one loaf. She notices a week later. She has changed payment provider, lost her phone and wants £2 back. Bob needs to find the extra payment. He has no reason to know where else she shopped.

## Which evidence is enough?

Start with the facts in dispute. There was one sale, two successful payments and no refund. Bob needs the order and payment references, amounts, times and confirmation from his own provider. Alice needs an independent way to check both debits. A repeated notification could describe one debit twice. A second payment could be for a second loaf. Ask for the till record before deciding.

| Arrangement | What the shop can connect | What makes a refund possible? |
| --- | --- | --- |
| Cash and a paper receipt | The purchase, time and whoever presents the receipt, possibly linked to other records at the till | A receipt and the shop's evidence can support a cash refund. A lost receipt or disputed amount may leave little evidence |
| One reusable account address | Purchases using that address, sometimes a name and links to records held by other shops | A payment back to a verified address, with redirection if the account has moved |
| A reference used for one payment | The original sale, a second attempt on that order and the refund | A provider can route money back using the reference while its link to the customer survives |
| Public transaction history | Anyone can follow visible amounts, times and repeat addresses, including dealings outside the shop | The history can show a transfer. Someone still has to establish who is entitled to the refund and where to send it |

An address that omits a name can still identify someone if the shop knows how much they spent and when. Issuing a fresh reference helps little if a loyalty number joins all the sales again. The [Bank of England's Digital Pound Lab](https://www.bankofengland.co.uk/the-digital-pound/lab/digital-pound-lab-phase-2-update) demonstrates a one-time alias usable for refunds. Its examples allow different choices about revealing a name. A demonstration leaves open whether the link survives a provider's failure.

## Can a payment be checked without being seen?

Bob needs to know that Alice's money is good and that she cannot spend it twice. Neither fact requires her name. Two techniques can separate the check from the details.

**Digital cash signed blind**

Imagine a bank stamping a banknote through a sealed envelope lined with carbon paper. The stamp is genuine and the bank never sees the serial number. A **blind signature** does this with digital money. Alice's bank deducts £2 from her account and signs two digital coins without seeing their numbers. Bob passes the coins to his bank, which confirms that they are genuine and unspent. Nobody can match them to Alice's withdrawal by their numbers.

The Bank for International Settlements built two prototypes in [Project Tourbillon](https://www.bis.org/publications/project-tourbillon-exploring-privacy-security-and-scalability-cbdcs). The payer was anonymous to the shop, the banks and the central bank. The shop's own bank still saw what the shop received. Every user first had to prove their identity to a bank to open an account. Privacy in spending can therefore exist alongside checks on who may join and what a business earns.

**Proof without the details**

A **zero-knowledge proof** shows that a statement is true without revealing why. Alice's wallet could prove that her balance covers the payment and that these coins are unspent, while the public record hides the amount and both parties. Operators check the proof instead of the figures. This suits a shared record where no bank is trusted to issue the coins.

| Technique | Who can still learn what? | What happens to Alice's refund? | Main weakness |
| --- | --- | --- | --- |
| One-time reference | Alice's provider sees the shop and amount | The provider routes it back | The provider knows every purchase |
| Blind-signed digital cash | Bob's bank sees his takings. Alice's bank sees her withdrawals | Alice shows the two receipts and Bob pays out new coins | Coins on a lost phone may be gone, like cash |
| Hidden amounts with a proof | Operators see that a valid transfer happened; network gateways may still see IP addresses and timing | Alice reveals one payment to the reviewer using a selective viewing key | Soundness bugs could hide illicit minting, small anonymity sets leak links and exchanges may refuse funds without proof of lawful origin |

Neither technique hides everything. Two payments of an unusual amount a few seconds apart may still point to the same person, and wallet connections can leak network metadata (such as IP addresses) to gateways even when ledger amounts are hidden. A loyalty number undoes both. Public privacy systems also face anti-money-laundering rules when users convert back to bank money; newer designs pair zero-knowledge proofs with **selective viewing keys** (disclosing one payment to an auditor) or **association-set proofs ("Privacy Pools")** that prove funds did not originate from sanctioned or stolen addresses without exposing unrelated spending. The extra calculation costs time too. In the Tourbillon tests, versions designed to resist quantum computers took more than five seconds for a payment that had taken just over one. The most payments the system could handle fell from more than 2,200 a second to 20 or fewer.

Use a one-time reference where people trust their provider and can replace it. Prefer blind-signed cash where a dependable issuer exists and spending should stay private even from that issuer. Consider hidden amounts with proofs where the record itself is public. In every case let Alice reveal **one** payment to **one** reviewer without opening the rest.

## Can the refund follow Alice?

Suppose the shop can return at most the amount paid against each original reference. A directory routes messages to providers. Alice moves to another provider while the time for making a claim is still open.

1. The old provider knows which customer paid and can link the reference to her account. At the move, give Alice a record of open claims and an independently verifiable receipt for the transfer of refund rights.
2. Let the directory locate the provider responsible for a return. Where possible give it only a routing reference, the destination service and an expiry. It can still infer relationships from the timing of lookups. Restrict searches and keep an account of who requested information.
3. The new provider checks Alice's entitlement, credits her and acknowledges the reference. It needs the amount and enough information to explain the credit. Bob can receive confirmation without learning her new account number. A return sent to both providers must result in one credit.
4. If Alice disputes the outcome, let an independent reviewer request the specific order, debits and credits under the agreed complaints procedure. Record the authority and reasons for any wider disclosure. Let Alice challenge a wrong link, correct the destination and see the decision.

These steps assume a provider that knows who paid. A central directory able to trace every purchase makes recovery easier for some users and surveillance easier for its operator. Compare having the shop issue a refund voucher redeemable once through a choice of providers. It reduces reliance on the old address but adds the risk of loss, resale and duplicate claims. For a small purchase, a cash refund at the till may cost less.

Agree who has to retain each item for settlement, disputes and applicable record-keeping duties. Separate the link to Alice from the shop's accounts. Delete unnecessary links when their purpose ends, including in recoverable copies on the agreed schedule. Preserve the evidence needed for a pending complaint. If details are public and freely copied, correcting the balance cannot recall earlier disclosures.

## What if the phone and the old provider are both gone?

Try the move with an uncooperative former provider. Can Alice use a paper reference, a staffed desk or a telephone service to recover a claim without giving a stranger control over her whole account? Test a false claimant too. If the only proof was on the missing phone, establish who can compare the shop's records with the independent copy and fund the remedy. If the evidence remains inconclusive, give reasons and a route to [challenge the decision](../governance-and-exit/when-a-transfer-goes-wrong.md).

Where a connection fails, a cash payment and paper receipt can work without an account. Digital offline payments split into two distinct architectures compared in [Project Polaris](https://www.bis.org/publ/othp64.htm): **deferred offline instructions** forwarded once connectivity returns (which carry double-spending risk and need holding caps or an institutional guarantee) and **hardware-enforced offline value** stored on tamper-resistant secure elements or smart cards (which can support consecutive offline hops between devices at the cost of hardware counterfeiting risk and permanent loss if the device is destroyed). Rehearse what happens when two shops depend on the same remaining balance. Assistance that relies on the same failed connection offers little protection.

The [Financial Conduct Authority's Financial Lives survey, chapter 4](https://www.fca.org.uk/publication/financial-lives/financial-lives-survey-2024-key-findings.pdf) estimated that 1.2 million UK adults met its definition of digital exclusion in May 2024. That estimate reflects internet use and skills. Transaction failure rates miss people who never reached a payment screen. Compare how long it takes them to recover the same £2, how much it costs and whether they can choose whom to trust. Keep an assisted route where it makes access possible and [test it during a mass move](../governance-and-exit/what-if-the-largest-operator-leaves.md).
