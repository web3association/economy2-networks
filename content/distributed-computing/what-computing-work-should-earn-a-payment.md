---
description: "Choose between paying for availability, time and results, then test what a network coin could improve."
---

# Paying for computing capacity, time or results

A bakery books a machine, cancels the job and receives a bill. On another night it receives a forecast after the ovens are full and the provider wants the same payment. Both bills could be justified under one contract and neither under another.

Pay for capacity when keeping it ready is the service. Pay for machine time when the customer directs the work and can check the time used. Pay for an accepted result when a supplier can control delivery and both sides can tell whether it succeeded.

## Who bears the cost of a failed attempt?

Suppose a three-hour forecast costs £12 under each of three offers if everything goes well. The customer supplies valid inputs on time. Each supplier can charge for only one offer.

| What the bakery buys | It cancels after capacity is set aside | The machine breaks after 90 minutes | A valid result arrives late |
| --- | ---: | ---: | ---: |
| A machine reserved for an agreed window, with a full refund if unavailable during it | £12 | £0 | £12 if the machine was available throughout |
| Time used at £4 an hour | £0 | £6 | £12 for three hours used |
| An accepted forecast by 5 am | £0 | £0 if the job is lost | £0 |

Under the third offer the provider can earn the £12 by arranging another machine in time. Under the second, the bakery can pay £6 for the failed attempt and [£18 for the replacement](can-a-different-provider-finish-the-job.md). If the bakery often cancels, the supplier offering free cancellation must put idle time to another use, raise the price on completed jobs or stop reserving capacity.

For a specialised machine, a modest reservation payment plus a completion payment may work better. Agree what happens if the bakery supplies unusable data or keeps a machine idle. Price the extra administration against a simpler lease.

## What can someone else check?

Start with a calculation any provider can repeat. The bakery specifies the sales totals, software version, permitted rounding difference, deadline and format. It can check a few shops by hand. A reviewer can repeat a disputed calculation using the agreed inputs. If the same program contains a mistake every provider may reproduce it perfectly. Establish who was responsible for choosing the program.

On modern graphics processors used for machine learning and superintelligence workloads, exact repetition hits a technical barrier: **floating-point non-determinism**. Parallel reductions and subtle hardware differences between chip models can introduce tiny rounding discrepancies that compound across iterative training or long model generation, causing two honest machines to produce slightly different outputs. Verification then has to rely on deterministic execution subsets, agreed statistical tolerance bounds or hardware attestation rather than bit-for-bit equality.

Now ask the provider to find a cheaper delivery schedule. The bakery can check that every shop receives enough bread, that the vans have room and that the total cost falls below an agreed ceiling. That can be far easier than finding the best possible schedule. Pay for meeting the ceiling, or share a measured saving over an agreed alternative. Letting the supplier choose an expensive comparison would inflate its reward.

A forecast presents a further difficulty. Nobody knows tomorrow's exact demand by 5 am. A shop selling out at noon records 100 sales whether another ten customers or another hundred would have come. Compare accuracy across many days, account for shortages and judge the resulting waste and lost sales. A supplier can warrant timely delivery of the agreed calculation even when the bakery bears the risk of acting on it.

## Is checking worth the cost?

Suppose 100 independent results cost £8 each before checks. Running all 100 again elsewhere at £8 each costs £1,600 in total, more than buying 100 guaranteed results for £12 each. Two different answers also leave someone to settle the disagreement.

Networks do not have to choose only between blind trust and 100% duplication. Compare five verification mechanisms:

| Mechanism | Cost on 100 jobs at £8 each | Main strength | Main limit |
| --- | --- | --- | --- |
| Full redundant re-execution | £1,600 (doubles compute cost) | Simple to audit for deterministic jobs | Uneconomic when compute is expensive; still needs tie-breaking |
| Output constraint checking | £800 + £100 checks + £50 reviews = £950 | Cheap when checking a result is far easier than finding it | Works only for problems with verifiable constraints (e.g. delivery schedules) |
| Probabilistic spot-checking with a slashing bond | £800 + 5 random audits (£40) = £840 before bond capital cost | Slashes cost of checking while deterring cheating (a >£160 penalty makes a 5% audit rate unprofitable to cheat) | **Verifier's dilemma** (auditors lose motive to check if providers stay honest), bond capital costs and non-deterministic GPU outputs |
| Interactive fraud proofs (bisection) | Near £800 when unchallenged; small dispute cost on challenge | Resolves disputes by narrowing a long deterministic run to one disputed step | Requires deterministic execution, challenge windows and active watchers |
| Zero-knowledge execution proofs (zkVMs) | Tiny verification cost, but 10× to 1,000× proving overhead today | Mathematically proves exact execution without re-running | Economical today only for compact state transitions, not heavy simulations or large models |
| Trusted Execution Environments (TEEs) | Modest overhead (typically 5%–15%) | Combines remote attestation with encrypted inputs and outputs | Relies on trusting chip manufacturers and remains exposed to hardware side-channel exploits |

In the constraint-checking row, the £250 saving over the £1,200 guarantee disappears if missed mistakes, delays and unresolved claims cost another £250. Choose checks that can expose the mistake that matters. Repeating a calculation, auditing a random sample, attesting in hardware and checking a schedule for feasibility supply different assurances.

A buyer could reject good work to avoid paying. Give both parties evidence of the submission, the inputs used and the time of delivery. Limit the time to raise an objection, pay the undisputed amount and let an independent reviewer see only what the dispute requires. Keep sensitive customer details off a public record. Where even a reviewer cannot see the inputs, a trusted managed supplier or work on the customer's own equipment can be the better choice.

## Would a network coin help?

A network can match buyers and suppliers, pay for completed work, hold deposits and fund the people maintaining the rules. A broker can do all four in ordinary money. If it favours its own machines, compare changing broker, accepting deposits from several independent providers and letting participants settle under shared rules.

A network can use a coin to pay for operation or secure commitments. Where independent operators can check that a job met a public test, they could let suppliers put coins at risk and earn rewards without waiting for a particular broker to open an account. An existing coin could do that work. The case for [issuing a coin of the network's own](../web3-network-coins/role-and-necessity-of-the-network-coin.md) is stronger if whoever controls the existing asset can prevent an eligible provider collecting a reward or a buyer recovering an agreed penalty.

[Akash's description of provider leases](https://akash.network/docs/learn/core-concepts/providers-leases/) gives an example of suppliers locking its coin, AKT, during bids and leases. A deposit against the bakery's deadline would be a further contractual choice.

Suppose the bakery sets aside £12 for an accepted result and a supplier deposits £6 to cover the extra cost of a replacement. If the job fails, the bakery can recover its £12 and claim £6 towards the £18 emergency purchase. It still needs [someone ready to do the work](can-a-different-provider-finish-the-job.md) and the means to pay before the claim is decided.

Now replace the deposit with six coins worth £1 each. At 50p each the deposit covers £3. Requiring twelve coins restores the £6 cover but can force capable suppliers without spare funds to withdraw. If the reward was also fixed at twelve coins its purchasing power falls to £6 just as the supplier needs more collateral. Compare a guarantee priced in the currency of the replacement bill.

Use a coin where it demonstrably widens entry or sustains reliable provision beyond what existing payments and guarantees can achieve. Include the cost of exchange, rejected work, disputes and [funding maintenance after subsidies end](../web3-network-coins/can-a-coin-keep-the-service-running.md). If the only affordable machines still belong to one firm, changing the reward leaves its bargaining power intact. Give the people buying and doing the work a way to challenge charges and replace the broker irrespective of their coin balances.
