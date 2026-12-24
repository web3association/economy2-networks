---
description: "Compare a managed service, a shared pool and competing suppliers when an overnight forecast is interrupted."
---

# Computing capacity and provider replacement

Bob needs a forecast by 5 am to decide how much bread to bake. At 1.30 am the machine doing the work stops. He can have his £12 back. Can he still have his forecast?

Another supplier can help if it has a suitable machine, permission to use the inputs, instructions it can run and enough time left to return a result. A market with hundreds of advertised machines may offer the bakery only one realistic choice once those conditions are applied.

## What would make the job worth sharing?

For one small bakery the best answer might be a calculation on a laptop, a standing order from the school or yesterday's sales with an adjustment for the weather. Compare those first. A cheaper way to run a forecast that never improves a baking decision saves very little.

Suppose a group of bakeries now wants to try thousands of production and delivery schedules each night. Each can provide sales totals without naming customers. Most of the alternatives can be evaluated independently and the results combined. Different firms could handle different batches. One could also repeat a failed batch while the others finish.

A task that requires every processor to exchange intermediate results constantly may run faster on neighbouring machines. Keep it together and let providers bid for the whole task. A network can let many firms compete to supply one job even if only one machine runs it.

How easily work can move across competing suppliers depends sharply on the **type of workload**:

| Workload type | How portable is it mid-run? | Main barrier to open competition |
| --- | --- | --- |
| Repeatable batch jobs and independent model inference | High: inputs are small and failed runs can restart or split across providers | Verification of results and peak-hour availability |
| Stateful databases and low-latency online services | Low: cannot simply restart from scratch in 15 minutes without dropping live requests | Continuous state synchronisation and sub-second failover |
| Data-heavy analytics | Medium to low: moving terabytes between clouds is slow and expensive | **Data gravity** and egress fees tying compute to where data already sits |
| Tightly coupled frontier superintelligence training | Very low: thousands of specialist processors must exchange gradients over high-bandwidth links | Co-location economies of scale and concentrated ownership of advanced chips and power |

## When is it too late to switch?

Suppose this job starts at midnight and takes three hours on either supplier's machine. The first machine fails halfway through. The bakery can start from scratch using the original instructions and totals.

| Step after the failure | A replacement already prepared | A supplier found after the failure |
| --- | --- | --- |
| Detect the failure and authorise the new supplier | 5 minutes | 15 minutes |
| Load the inputs and start the software | 10 minutes | 25 minutes |
| Run for three hours | Finish at 4.45 am | Finish at 5.10 am |
| Check the result for ten minutes | Ready at 4.55 am | Ready at 5.20 am |

There are 210 minutes left at 1.30 am. Running and checking take 190. Finding and preparing a machine can take at most 20 minutes. A prepared supplier that needs another ten minutes for permission misses the deadline too.

Suppose the first machine saved an hour's completed work in a form the second can use. Even the slower handover now finishes at 4.20 am. Count the time and cost of saving that work, checking it and keeping a copy away from the supplier that failed. For a task that cannot resume elsewhere, compare starting earlier, reserving a faster machine and running two copies from the beginning.

## What does a usable result cost?

Give three arrangements the same job, deadline and acceptance test for 100 nights. Suppose all deliver on time, with the following illustrative costs including transfers, checks and support.

| Arrangement | Cost over 100 nights | Cost per accepted forecast |
| --- | ---: | ---: |
| One cloud provider guarantees delivery and arranges its own backup | 100 × £14.50 = £1,450 | £14.50 |
| The group pays a share of a pool with spare capacity | £400 fixed share + 100 × £9 = £1,300 | £13.00 |
| Competing providers, with five replacements needed | £100 for preparation + 95 × £12 + 5 × £18 = £1,330 | £13.30 |

The £12 includes £1 for finding a supplier. Each failed supplier refunds the full £12. [The £18 emergency purchase](../web3-networks/division-of-responsibilities.md#who-owes-the-bakery-a-result) therefore adds £6 above the usual cost. The £100 covers preparing another route and securing access to replacement capacity at the stated price. Check whether a supplier will actually make that offer on busy nights.

The pool wins by £30. If the broker cuts its fee by 50p on each of the 95 ordinary jobs, independent provision saves £47.50 and wins instead. If the group needs only 40 forecasts and two replacements, the same fixed charges give £580 for the managed service, £760 for the pool and £592 for independent suppliers. The managed service wins even though its headline price per night is highest.

A broker might save £100 by dropping the arrangement for replacements. Suppose all five interrupted forecasts are lost. The bakery pays £1,140 for 95 results, or £12 each. At £50 of extra waste or missed sales for each of the other five nights, the total cost becomes £1,390. The saving on the invoices has cost £60 overall. Keep failed attempts in the comparison.

## Whose capacity is it?

The [Worldwide LHC Computing Grid](https://wlcg.web.cern.ch/reporting/) uses annual commitments of computing and storage resources from participating sites and groups. This lets a research community plan shared capacity. [Akash](https://akash.network/docs/learn/core-concepts/providers-leases/) lets providers offer computing resources and customers choose among bids for leases. A commitment to contribute capacity over a year and a lease for a particular machine confer different rights. Neither detail alone tells Bob that his forecast will arrive by five.

Ask which suppliers have independent equipment, power, software licences and staff. A broker can advertise several offers for the same machine. Two cooperatives can both depend on the same cloud. As [demand for superintelligence grows](../choosing-a-network/what-could-superintelligence-change.md), a supplier that owns scarce advanced processors and power connections could restrict them to one broker, collect the savings from better matching and use the income to acquire the remaining machines.

Let providers make comparable offers through several routes. Show all charges, when capacity becomes available and who controls it. Give customers a way to take their instructions, permitted inputs and unfinished work directly to another supplier. Where equipment really is scarce, compare a longer purchasing commitment that helps finance new capacity with [competing for the next slot](../choosing-a-network/who-gets-the-next-place.md).

Prefer a shared pool where demand is predictable and members can cover each other's peaks. Favour competing providers for movable jobs where quick substitution is credible. Keep one accountable managed service where handovers, confidentiality or scarce equipment make the others unreliable. The last choice still benefits from a tested exit when the contract comes up for renewal. In each case, agree [what earns the payment](what-computing-work-should-earn-a-payment.md) before work begins.
