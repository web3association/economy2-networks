---
description: "Follow £2 from the till to the flour mill and distinguish approval, settlement, access and delivery."
---

# Payment authorisation, settlement and availability

Alice has £2 to spend. Bob has a loaf. The flour mill will sell Bob another bag for £2 before eight in the morning. At 7.55 Alice pays. What must happen in the next five minutes for Bob to buy the flour?

## Which promise changes hands?

Assume the mill accepts cash and bank transfers. Ignore fees for the moment.

| How Alice pays | What Bob can rely on at the till | What still has to happen |
| --- | --- | --- |
| Two genuine £1 coins | Bob has the money | He must get it to the mill in time |
| Transfer between accounts at one bank | The bank can reduce what it owes Alice and increase what it owes Bob | Bob must be able to use the credit and reach the mill's account |
| Debit card | An approval under Bob's agreement with his provider | The provider must make funds available and the institutions must settle |
| Bob lets Alice pay on Friday | Alice owes Bob £2 | Bob needs savings, credit or someone willing to take her promise today |

The shop can deliver the loaf in every case. A sale on credit may need nothing more than a bill that both parties recognise. It shifts the wait and risk of non-payment to Bob. If Alice uses a credit card instead, her agreement with the card issuer can let her pay later while Bob looks to his own provider for the proceeds. Identify each promise before comparing how fast the services are.

If Alice pays in cash, assume delivery of the coins settles her bill. No outside register needs updating. Bob checks the coins and can pass them on immediately. Carrying them next door might be easy. Collecting money from a thousand distant buyers, checking it and keeping it safe could dominate the cost. Even a final payment leaves Bob responsible for delivering the right loaf.

Now give Alice £20 and Bob £8 at the same bank. After the £2 transfer the bank owes Alice £18 and Bob £10. The total is still £28. A payment message on Alice's phone might show only that she gave an instruction. Bob can check with his own bank whether the credit is available.

With two banks there is another obligation. Alice's bank owes her £2 less, Bob's owes him £2 more and the banks must settle with each other. The [Bank of England's introduction to money](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-in-the-modern-economy-an-introduction) explains the distinction between a customer's claim on a bank and the bank's own balance at the central bank.

## What happened at 7.55?

Suppose Alice approves a debit card payment and the till displays success. Her bank sets £2 aside. Bob trusts his provider's promise and hands her the loaf. The provider credits Bob tomorrow. It might instead advance the money now, charging for the service and retaining a right to recover it if the payment is disputed.

The [Bank of England's account of UK card payments](https://www.bankofengland.co.uk/explainers/how-do-card-payments-work) distinguishes the messages at the till from the later calculation and transfer between institutions. Times and guarantees depend on the service. Ask four questions about any offer.

1. **Who authorised what?** Can Alice and Bob verify the amount, recipient, currency and order? Was a second message a new sale or a request to check the first?
2. **Who still owes whom?** The providers can compare instructions and calculate what they owe each other. This is clearing. Settlement discharges the obligations. Find the point at which that transfer becomes final under their rules.
3. **Who can spend now?** Bob may have a usable advance before institutions settle. He can also have a final credit he cannot reach because his provider is offline.
4. **What was delivered?** Match the sale to the loaf. If it was never delivered, a refund can create a new payment after the first one became final. Preserve evidence of both.

If a provider reports settlement within a second, start its clock when Alice tries to pay. Stop Bob's when the mill can use the proceeds. Count customers who could never start the clock as well as payments that were delayed.

Check which kind of **finality** the payment has reached before treating it as settled:

* **Deterministic finality:** once settled under the rules, a transfer cannot be undone without breaking the protocol's core security assumptions (common in central-bank settlement systems and many proof-of-stake ledgers).
* **Probabilistic finality:** reversal grows less likely as more blocks or confirmations accumulate (as in proof-of-work networks), so a merchant weighs confirmation wait time against transaction value.
* **Soft confirmation versus base-layer finality:** a batching service or rollup can promise sub-second confirmation while base-layer settlement waits minutes for a validity proof or days for a challenge window.
* **Legal finality:** technical irreversibility on a ledger does not by itself prevent a court or insolvency administrator from ordering restitution or clawing back a disputed transfer.

Crossing a border adds another layer of delay and cost: correspondent-bank chains tie up pre-funded accounts, apply foreign-exchange spreads and cross differing settlement hours and finality laws. Compare linked domestic instant rails (such as Project Nexus) with [shared digital tokens across borders](../web3-networks/from-physical-exchange-to-web3-exchange.md#international-digital-payments) before assuming domestic speed carries abroad.

## Can the bank move less money?

Suppose Alice's bank owes Bob's bank £102 across many orders, including this loaf. Bob's bank owes Alice's £100. If they agree to cancel matching obligations, they need to transfer only £2 between them. They still have to credit the individual recipients correctly. If the bank owing £102 fails before the two amounts can be offset, the promise to pay out early needs funding.

[Try sending the same transfers in a different order](../choosing-a-network/can-separate-providers-work-together.md#how-much-must-change-hands). Money needed at the busiest moment can far exceed the final difference. [Changing the dates of the flour bills](../evidence-and-adoption/when-should-the-bakeries-pay.md) can reduce borrowing even if every individual order stays the same.

## What did Bob earn?

Now Alice pays with two digital tokens, transferable claims on an issuer. Their issuer promises to exchange each for £1. A separate network records the transfer and charges a fee of 0.02 of its own network coin (the asset the ledger uses to pay operators). Here Bob covers that 0.02 fee as a merchant-sponsored or forwarding charge so Alice can pay an exact £2. A coin costs £1 today. Nobody promises to buy it for that price tomorrow. Ignore delays and exchange costs for now.

| Account | Before the sale | After the sale |
| --- | ---: | ---: |
| Alice's tokens | 2 | 0 |
| Bob's tokens | 0 | 2 |
| Bob's network coins | 10 | 9.98 |
| Operator's network coins | 0 | 0.02 |

The issuer still owes £2 in total. The right to collect it has moved from Alice to Bob. The fee moved from Bob to the operator in a different asset.

If the issuer pays in full, replacing the 0.02 coin costs 2p and leaves Bob with £1.98. A cooperative that moved £2 between accounts and deducted 2p would leave him with the same amount. If the issuer can pay only 90p per token, Bob receives £1.80 and keeps £1.78 after the fee. With full redemption but a doubling of the network coin's price, replacing the fee costs 4p and leaves £1.96. The issuer can honour its promise even while the cost of using the network changes. A faster operator would not help if it relied on the [same issuer](../web3-networks/division-of-responsibilities.md).

## What backs a payment balance?

Suppose a new wallet tells Bob he can withdraw £100 at any time. First ask who made that promise.

* **An instruction to a bank.** Bob still holds his deposit at his bank. The wallet sends orders on his authority. A second £100 kept by the wallet would duplicate the funds tied up in this payment. Bob needs an independent way to reach the bank if the wallet fails.
* **A new promise from the wallet.** Bob pays the wallet £100 and the wallet owes him £100 on demand. If it lends out £80 for a year, it has only £20 immediately available. It might obtain credit or sell the loan. When many holders withdraw together, either offer may disappear just when it is needed.
* **A transferable investment.** A fund commits the £100 for a year and Bob can sell his receipt to another investor. A bid of £92 gives him £92 today. A promise that everyone can sell at £100 immediately needs someone with the means and obligation to pay the difference, even when no buyer comes forward.

For a new payment balance redeemable on demand at face value, keep one accessible unit of the promised settlement asset for every unit owed. Reconcile the total across wallets, protect the assets from the provider's other creditors and arrange who can honour withdrawals during an outage. Keeping a network coin worth £100 today cannot guarantee £100 tomorrow. Even backing in pounds can fail Bob's deadline if the only institution holding it is closed.

Full backing ties up funds. A lender with diverse customers can often meet withdrawals from cash coming in while lending part of its deposits at interest. That can reduce the price of payments, at the cost of relying on borrowers, access to emergency funds and protection against the lender failing. Distinguish three real-world tiers of protection: **central-bank settlement money** (no commercial-bank default risk), **insured bank deposits** (protected up to statutory caps such as £120,000 per eligible person per firm under the UK Financial Services Compensation Scheme from December 2025) and **safeguarded e-money wallets** (which segregate customer funds without statutory deposit insurance and can still freeze during an insolvency). Where people already have a bank account with safeguards they accept, a new network can offer access to that account. Where it creates a separate promise of immediate redemption, keep the risk of its own lending with people who [commit their funds for the term](../web3-networks/network-coins-and-tokens.md#what-can-holders-recover-in-a-rush-to-redeem).

A wallet displaying the market value of a coin makes no promise to buy it by displaying a price. If the issuer charges holders over time, [check that a custodian passes on the charge only once](../web3-network-coins/recommended-demurrage-implementation.md#what-backs-a-payment-balance).

## What could still stop the next purchase?

Return to the original sale and assume Bob starts with nothing to spend. A 2p fee deducted from an immediate credit leaves £1.98, just 2p short. Approval with payment tomorrow leaves him £2 short until then. Suppose he finds the extra 2p. If the mill requires cash at a depot ten minutes away, the sale still fails. A guarantee for the shortfall, an agreement to supply on account or a closer collection point solve different problems. Work out which promise failed before buying a faster register.

Give both parties a way to [check the payment and correct it privately](who-needs-to-see-a-payment.md). The same distinctions matter when people transfer [a ticket](../choosing-a-network/one-ticket-five-cinemas.md), [a right to goods](who-can-collect-the-flour.md) or [two currencies that must change hands together](../web3-networks/from-physical-exchange-to-web3-exchange.md#what-if-only-half-the-exchange-happens).
