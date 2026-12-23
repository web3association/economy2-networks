---
description: "Follow the same £2 loaf through cash, a bank transfer, a card payment and two ways to use a shared ledger."
---

# From cash to Web3 payments

Alice pays Bob £2 for a loaf. Bob needs £2 he can pass on to the mill. At what point can he hand over the loaf, what has he received and when can he use it?

Cash, bank accounts and shared digital ledgers solve a common problem in different ways. Bob needs to know that Alice cannot spend the same £2 elsewhere and leave him empty-handed. He may accept some risk if someone he trusts will pay him when that happens. The examples below assume the bread is satisfactory and Alice intends to pay.

## Physical exchange

Start with [what the baker can spend before eight](../how-transfers-work/when-can-the-baker-spend-the-money.md). Changing the method of exchange can change the promise, the evidence or the number of people whose cooperation is needed.

Alice gives Bob a £2 coin. He checks it and hands her the loaf. He has the coin and she can no longer give that same coin to another shop. If the mill accepts it, he can spend it immediately.

The two traders need no online connection or external record of this transfer. The coin still depends on acceptance and confidence in its authenticity. Bob must transport it to the mill or find someone to accept it on his behalf. For a nearby sale that may be trivial. For a thousand distant customers, collection, counting and safe transport could dominate the cost.

## Physical money and final settlement

Suppose the parties agree that handing over an authentic coin discharges the price. Alice cannot recall the payment remotely. A refund would require another transfer. If the bakery discovers that it supplied the wrong loaf, it may still owe Alice a remedy.

Separate three events in every comparison. Bob accepts evidence of payment. The obligations between the parties responsible for paying are finally discharged under their rules. Bob obtains something he can spend. With cash these can coincide. With another method, Bob may have usable funds before the institutions settle between themselves, or a final entry that he cannot yet turn into spendable funds.

## Digital fiat exchange

Suppose Alice has £20 at a bank and Bob has £8 at the same bank. Ignoring fees, an internal payment reduces what the bank owes Alice to £18 and raises what it owes Bob to £10. The bank owes its two customers the same £28 in total.

With different banks, Alice's bank reduces its obligation to her and Bob's bank increases its obligation to him. The banks now need a way to settle between themselves. If customers send £102 in one direction and £100 in the other, an agreement to offset the two flows leaves £2 to settle. Doing this can reduce the funds the banks need immediately. Until settlement, someone must cover the risk that a participant cannot pay its share. [The order in which the payments arrive](../choosing-a-network/can-separate-providers-work-together.md) can make the exposure during the day much larger than £2.

## Account-based ownership

A bank deposit records a claim on the bank. Central bank reserves, which banks can use to settle with one another, are a different claim. The [Bank of England's account of these forms of money](https://www.bankofengland.co.uk/quarterly-bulletin/2014/q1/money-in-the-modern-economy-an-introduction) explains why amounts denominated in the same pounds can be obligations of different institutions.

Alice could instruct her bank to send £2 to Bob's account. Bob can check the credit with his own bank before handing over the loaf. Seeing a screen on Alice's phone that says she has sent £2 gives him less information. It may show that she instructed her bank while his bank has yet to accept the payment.

With a debit card Bob might hand over the loaf on the strength of an approval at the till. The [Bank of England's UK card example](https://www.bankofengland.co.uk/explainers/how-do-card-payments-work) follows the message at the till, the calculation of amounts between institutions and the transfer between their accounts. Bob relies on his agreement with his provider. To compare it with an immediate transfer, check when the provider must pay, what it can reclaim and who bears a disputed payment.

## Authorisation and access

Alice might value a bank's ability to stop a suspect payment and restore access when she loses her card. A wrongful refusal can also leave her without food despite an adequate balance. Two cards linked to the same blocked account offer little protection against that refusal. A second account elsewhere can help if she has funds there and the shop accepts it.

An offline digital payment is another possibility. Suppose Bob accepts an instruction now and forwards it later. What happens if other shops have already accepted instructions against the same balance? A system could reserve funds on a device, cap what a shop accepts or have an institution guarantee payment. Each shifts the cost or limits how much Alice can spend. [Project Polaris](https://www.bis.org/publ/othp64.htm) examines offline central bank digital currency designs and their implications for resilience, privacy and inclusion. The designs illustrate choices for systems that cannot consult a common record at the till.

## Transaction fees

Use hypothetical charges and assume immediate access to the proceeds. The figures compare what Bob retains after paying the charge, leaving aside the cost of baking the loaf. For the last row, assume Bob can redeem the tokens in full and replace the coin he spends at the quoted price.

| Payment method | Bob's charge | Available to Bob |
| --- | --- | ---: |
| A £2 coin that the mill accepts | No charge for handing it over | £2 |
| A bank transfer included in a monthly account fee | No extra charge for this sale | £2 |
| A card with a 1% merchant fee | £2 × 1% = 2p | £1.98 |
| A shared payment service charging 2p | 2p | £1.98 |
| Two tokens redeemable for £1 each, with a fee of 0.02 network coin worth £1 per coin | 0.02 × £1 = 2p | £1.98 |

If Bob pays £10 to deposit the proceeds of 250 identical cash sales, that adds 4p per sale. A £10 monthly account bought solely to receive 250 transfers also costs 4p a sale. If he already needs the account to pay staff and can receive transfers at no extra cost, dropping that payment option saves nothing. Compare both the next sale and [the cost of a year of trading](../introduction/a-simple-worked-example.md).

## Centralised ledgers

A bank can run a central register for its customers while trading with independently operated banks. Bob can change banks without asking all his customers to join his new bank, provided their banks can reach it and agree how to settle. Call this **interoperability**. It requires agreement about messages, obligations and failures. The providers can keep separate records.

A cooperative could go further and give each bakery a copy of the day's invoices to check against signed receipts. It could give an independent adjudicator power to correct the record. If the existing operator alone can admit a newcomer or decide which invoices to include before the deadline, however, keeping copies leaves that power intact. [Test whether another provider could complete the order](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md).

## Web3 exchange

Now Alice transfers two tokens to Bob using a ledger maintained by independent operators. A token is a unit recorded on the network. Suppose a separate issuer promises £1 to the eligible holder of each token. In this example the service lets Bob pay the processing fee. He spends 0.02 network coin from a balance he already holds. His payment balance rises by two tokens and his coin balance falls by 0.02. The £1.98 in the table is the combined change in value.

Alice's wallet authorises the instruction. Operators check it and agree where it belongs in the record. Bob checks that the right tokens reached his address and that the transfer has reached the [degree of finality he requires](how-web3-networks-operate.md#consensus). The issuer still has to provide the promised pounds if Bob wants to cash out.

* If the mill accepts the tokens in full, Bob can pass them on without first obtaining pounds. Include the cost of that onward payment when comparing routes to the mill.
* If the issuer pays only 90p per token, Bob realises £1.80. After allowing for the 2p network charge, he has £1.78.
* If the issuer pays in full tomorrow and the mill insists on pounds today, the transfer can leave Bob short today. A lender or a buyer of the tokens may be willing to help for a price.

Change just the asset. If Bob accepts two network coins worth £1 each and pays a fee of 0.02 coin, he keeps 1.98 coins. At £1 per coin that is £1.98. At 75p when he pays the mill it is £1.485 before rounding. A coin with no redemption promise removes the risk that a particular issuer breaks that promise. Bob takes the risk that someone else will pay him less than he expected.

An immediate conversion could limit that risk. If a dealer guarantees Bob £1.98 for the 1.98 coins and charges 3p, Bob secures £1.95 provided the dealer performs. To do better by waiting, he must be able to sell his 1.98 coins later for more than £1.95 after costs. With no further fees that requires just under 98.5p per coin. The full comparison depends on when he needs pounds.

## International digital payments

Distance matters if Bob buys flour overseas. A [chain of correspondent banks](https://www.bis.org/publ/qtrpdf/r_qt2003h.pdf) can connect institutions that have no account with one another. Each link can add processing time, checks and cost. Linking existing domestic payment systems through common rules, as in the [Project Nexus design](https://www.bis.org/about/bisih/topics/fmis/nexus.htm), offers a competing way to shorten the chain. A shared token can bypass some links if both parties can hold it and local providers can convert it when required.

Suppose Bob can spend £100 and the mill needs euros. Use a hypothetical reference rate of €1.20 per pound. Assume any pound fees come out of the £100 first.

| Route | Terms | Euros the mill can use |
| --- | --- | ---: |
| Bank transfer | £2 charge, then €1.20 per pound | £98 × 1.20 = €117.60 |
| Linked domestic services | £1 charge, then €1.19 per pound | £99 × 1.19 = €117.81 |
| Shared token | £0.10 total entry and network charges, then €1.17 per pound on exit | £99.90 × 1.17 ≈ €116.88 |

At an exit rate of €1.18 the last route delivers €117.88, rounded to cents. A one-cent change in the quote reverses the ranking. If the mill can spend the token directly at the reference rate, it obtains the equivalent of €119.88. That comparison holds only if its suppliers also accept that value. Check who guarantees the quote, how long it lasts and what happens if one transfer completes and the other stalls.

## What if only half the exchange happens?

Suppose a dealer receives Bob's £100 but fails before sending the euros. Bob risks the full £100. Under [payment versus payment](https://www.bis.org/committees/bcbs/basel-consolidated-guidelines/module/rma/20), the two transfers settle together or neither settles. Banks can agree such an arrangement. A [program on a common ledger](how-web3-networks-operate.md#smart-contracts) can also exchange two tokens in one operation.

If the exchange fails and Bob gets his £100 back, he still needs euros before the mill's deadline. Replacing an agreed €120 at a new rate of €1.15 per pound costs €120 ÷ 1.15, or about £104.35 before fees. If the exchange succeeds but delivers a euro token that the mill cannot redeem, Bob has solved a different problem from the one he faced. Establish exactly which two transfers the guarantee covers. If the mill will accept £102 in full settlement today, Bob saves £2.35 against buying the replacement euros. The mill now bears the cost of converting the pounds. Check what it can buy from its own suppliers before counting that saving for the two businesses together.

## The asset and the exchange infrastructure

In a card purchase the customer pays with a deposit and banks can settle in another asset. In a token transfer the payment asset, the means of paying the processing fee and the asset the recipient ultimately wants can all differ. The currency on the price label tells us little about who can stop the payment.

The distinction also matters for a holding charge. Suppose a network automatically collects 1% a year on its own coin. A wallet that holds an average of 100 coins for fees would owe one coin under a simple annual calculation. The rule alone takes nothing from the two payment tokens. A charge on those tokens would require a rule covering their balances, and a wallet might pass its own costs on to customers. [Compare the two assets](network-coins-and-tokens.md#demurrage-and-relative-desirability) before assuming a change to the network coin changes the money carried over it.
