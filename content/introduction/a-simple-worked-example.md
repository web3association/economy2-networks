---
description: "Work out what a baker can spend from a £2 sale, then compare ways to pay for the network and see who can end up owning it."
---

# A simple worked example

Alice buys a loaf from Bob for £2 at 7.55. Bob needs £2 for flour by eight. Assume the mill is next door, accepts pounds in cash or by bank transfer and has the flour ready.

## Can Bob buy the flour?

| Alice's payment | What Bob can use before eight | What he still needs |
| --- | ---: | --- |
| Two £1 coins handed over now | £2 | Nothing else |
| Immediate bank credit with a 2p fee | £1.98 | 2p |
| Card approval with payment tomorrow and no advance | £0 | £2 until tomorrow |
| A promise to pay on Friday | £0 | £2 until Friday, or longer if Alice cannot pay |

Ignore the cost of baking the loaf and assume Bob has no other funds. In the last two cases the mill might let Bob take the flour and settle later. Who can pay the driver in the meantime? [Changing the payment method](../how-transfers-work/when-can-the-baker-spend-the-money.md) helps only if it changes what the right person can do in time.

## What did Bob earn?

Now Alice pays with two digital tokens. Their issuer promises to exchange each for £1. A separate network records the transfer and charges Bob 0.02 of its own coin for the work. A coin costs £1 today. Nobody promises to buy it for that price tomorrow. Ignore delays and exchange costs for now.

| Account | Before the sale | After the sale |
| --- | ---: | ---: |
| Alice's tokens | 2 | 0 |
| Bob's tokens | 0 | 2 |
| Bob's network coins | 10 | 9.98 |
| Operator's network coins | 0 | 0.02 |

The issuer still owes £2 in total. The right to collect it has moved from Alice to Bob. The fee moved from Bob to the operator in a different asset.

If the issuer pays in full, replacing the 0.02 coin costs 2p and leaves Bob with £1.98. A cooperative that moved £2 between accounts and deducted 2p would leave him with the same amount. If the issuer can pay only 90p per token, Bob receives £1.80 and keeps £1.78 after the fee. A faster operator would not help if it relied on the [same issuer](../web3-networks/division-of-responsibilities.md).

## How can the network pay for its work?

Suppose running the network costs £10,000 a year. It has 100 members who make 100,000 sales and hold one million coins between them. A 2p fee raises only £2,000. Here are three ways to cover the full cost, with Bob making 500 sales and keeping ten coins.

| Source of the £10,000 | Calculation | What Bob pays in a year |
| --- | --- | ---: |
| A fee on every sale | 100,000 × 0.10 coin | 50 coins, or £50 |
| Equal subscriptions | 100 members × £100 | £100 |
| A charge of 1% a year on coins held | 1,000,000 × 1% | 0.1 coin, or 10p |

The last charge is called **demurrage**. It looks cheapest for Bob because other people hold more coins for longer. A business keeping 2,000 coins for wages pays 20. If a wallet service holds coins on Bob's behalf, it may add the cost to his bill.

Each choice has a weakness. Change one thing at a time and see how much of the £10,000 is left.

| What changes | Fee | Subscriptions | Holding charge |
| --- | ---: | ---: | ---: |
| Half the sales disappear | £5,000 | £10,000 | £10,000 |
| The coin falls to 50p | £5,000 | £10,000 | £5,000 |
| Half the members leave but the coins stay | £10,000 | £5,000 | £10,000 |
| Half the coins qualify for a rate of 0.2% | £10,000 | £10,000 | £6,000 |

The third row assumes the remaining members make all the sales. A fee quoted in pounds would survive the fall in the coin's price, but each sale would cost Bob twice as many coins. The [full comparison](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md) follows more kinds of user and combines the changes.

## Who can buy more of the network?

Now assume subscriptions pay every operating cost and Bob's customers pay in pounds. An operator still has to set aside coins to guarantee it will do the work. A family supplies 100 of them. Users pay enough in fees for the family to keep four coins a year after all costs. Assume it does no work, can withdraw immediately and bears negligible risk.

| Annual charge on the opening balance | Coins after a year |
| --- | ---: |
| None | 104 |
| 3% | 101 |
| 5% | 99 |
| 5%, with the coins left idle | 95 |

At 3% the family still ends with more coins than it started with, for doing nothing. At 5% it slowly loses ground, though it does better than an owner who offers no service. [Follow this for twenty years](../choosing-a-network/can-ownership-pay-for-more-ownership.md) to see how the shares change.

**Where do the collected coins go?**

Suppose one owner has 400,000 of the million coins. A 1% charge takes 4,000 from that owner and 6,000 from everyone else. If all 10,000 go to other people for work, the owner is left with 396,000, or 39.6%. If the owner's firm wins 4,000 of them and keeps the lot, its share returns to 40%.

A charge can stop coins from paying for more coins. It cannot stop the owner from [buying more with other income](../choosing-a-network/can-ownership-pay-for-more-ownership.md#what-can-a-holding-charge-not-stop) or winning the contracts it pays for. [Whether to charge](../web3-network-coins/the-case-for-demurrage.md) and [who awards the work](../governance-and-exit/who-can-change-the-rules.md) are separate decisions.
