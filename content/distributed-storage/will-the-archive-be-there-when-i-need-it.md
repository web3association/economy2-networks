---
description: "Try recovering a year's invoices after the supplier that arranged the copies has closed."
---

# Data retention, availability and recovery

Alice questions a second £2 charge. Bob can see the name of her invoice and a message saying three providers are storing it. The company that ran the search service closed last week. Can Bob open the right invoice, find the original order and check what Alice paid?

Keeping a file, locating it, delivering it in time and restoring a working system are separate services. Agree who is responsible for each one. The best evidence of recovery is to restore the records under the conditions that would cause the loss.

## What exactly should survive?

Suppose the bakery needs to answer one complaint within ten minutes and to restore a year's invoices by 1 pm after a failure at 9 am. It can reconstruct yesterday's orders from receipts if it must, but it cannot reconstruct an entire month. Those requirements imply different choices.

* **A record of what belongs in the archive.** Keep an up-to-date list of files, versions and related orders away from the service most likely to fail. Check the totals against the bakery's own records. Three copies of an incomplete export can agree perfectly.
* **A copy old enough to undo a mistake.** If an incorrect update replaces every invoice on Monday and nobody notices until Friday, yesterday's copy is of little use. Retain earlier versions for an agreed period and check that the last correct version can be identified.
* **A copy recent enough to restart.** Saving changes once a day can leave almost a day's work to repeat. Give the people doing that work the receipts and time they need. If the bakery cannot tolerate that gap, record new orders independently as they are accepted.
* **A route back into service.** Somebody must find the records, authorise access, retrieve them and load them into software the bakery can use. Include the permissions that let the accounts team correct an invoice without giving every employee access to it.

A small independent set of recent receipts could settle most complaints while the full archive is being restored. Copy only the necessary information and include that set in the [retention and deletion arrangements](can-i-afford-to-move-or-delete-my-records.md).

## Are three providers three chances to recover?

Ask each provider which equipment, administrator, software and route to the bakery it relies on. A **gateway** lets people reach stored data through a common service. If it alone knows where to find every file, its failure can make every copy inaccessible.

Suppose two providers each fail to deliver on time on one request in 100. If the failures are independent and either copy will do, both fail on one request in 10,000 on average. Now require the same gateway for both and let the gateway fail on one request in 100. Even perfect storage would leave one request in 100 unanswered. Buying a third copy behind the gateway cannot fix this.

The same reasoning applies to a command that deletes all live copies, a single bill that suspends every account or a common software update that stops every provider reading yesterday's files. Where these failures matter, arrange separate control of a recovery copy, another way to locate it and a route to restore access if the person who usually approves it is unavailable.

Redundancy also need not mean storing three complete copies. Many distributed storage systems use **erasure coding**—splitting an archive into fragments so that any *k* of *n* fragments can rebuild the whole file (for example, 10 of 16 uses 160% storage instead of 300% for three full copies, survives six simultaneous provider losses instead of two and ensures no single host holds a readable file). Erasure coding brings two distinct operational risks: **tail latency** (recovery waits for the *k*-th slowest provider) and **repair-bandwidth cascades** (if a coin crash or shared fault knocks out many providers at once, reading surviving fragments to rebuild replacements can saturate bandwidth before repair finishes). Compare full copies with erasure coding under correlated churn, not just single-drive failure.

## Can the bakery finish by 1 pm?

Use a test archive of 180 gigabytes—covering invoices, delivery photographs and order logs across a group of bakeries—counting 1,000 megabytes per gigabyte. Allow 20 minutes for an authorised person to start the transfer and 40 minutes to load the files, check totals and test access afterwards. That leaves three hours for the transfer.

| Sustained rate to the bakery | Time for 180,000 megabytes | Ready after the other hour of work |
| --- | ---: | --- |
| 15 megabytes a second | 12,000 seconds, or 200 minutes | 1.20 pm |
| 20 megabytes a second | 9,000 seconds, or 150 minutes | 12.30 pm |
| 50 megabytes a second | 3,600 seconds, or 60 minutes | 11 am |

The minimum rate is 180,000 divided by 10,800 seconds, about 16.7 megabytes a second (roughly 135 to 150 megabits a second of real broadband throughput after protocol overhead). Measure what reaches the bakery when other customers are recovering too. Paying two suppliers for 20 megabytes a second each buys no extra speed through a single 15 megabyte a second connection.

Remove the largest provider and the account used to manage it. Recover the archive to a clean system. Ask an authorised employee to find Alice's order, compare the two entries and correct an error. Check that a former employee cannot open either record. Then replace the lost copy so that a second failure next week is covered.

## Which arrangement should keep the copies?

**One managed backup service** can be the most economical way to get a single recovery deadline, support and regular tests. Ask what happens if the firm itself closes. A usable independent export and another supplier able to restore it may be enough. A service credit after a missed deadline has little value if the bakery loses the records.

**Shared preservation** can suit institutions with long obligations and a common interest in continuity. [LOCKSS](https://www.lockss.org/about/frequently-asked-questions) describes how participating systems compare copies to check their integrity and how membership fees support maintenance and technical help. A community can keep expertise available for longer than a single contract. It must still decide who takes over when a member leaves and whether the participants may hold one another's material.

**A market of independent providers** can let users spread copies across operators and replace one at a time. Require evidence of independence and name whoever is responsible for the complete recovery. Under [IPFS](https://docs.ipfs.tech/concepts/persistence/), a computer may discard a cached file to make space. An operator can choose to retain it by pinning it. The reason that operator will keep doing so matters as much as the address of the file.

[Filecoin describes rewards linked to evidence of storage](https://docs.filecoin.io/reference/built-in-actors) and [separate arrangements for retrieving data](https://spec.filecoin.io/systems/filecoin_markets/retrieval_market/). That split stems from a core security problem: without unique cryptographic **sealing** (**Proof of Replication**), three apparently independent providers could collude to store one shared physical copy and collect three rewards, while periodic audits (**Proof of Spacetime**) confirm ongoing retention without downloading the whole archive. Sealing deters fake duplication at the direct cost of slow unsealing—so a provider can satisfy every storage proof while the bakery misses its 1 pm recovery deadline. Pay separately for unsealed retrieval capacity or keep an immediately accessible copy where deadlines matter.

Choose the least costly arrangement that actually meets the requirements for recovery, confidentiality and [eventual removal](can-i-afford-to-move-or-delete-my-records.md). When common failures dominate, spend the next pound on an independent way to recover. When one service already provides that at a lower cost, multiplying suppliers can add work without improving the result.
