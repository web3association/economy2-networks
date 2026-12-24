---
description: "Price the full move, trace the obligations after a supplier leaves and decide what can safely be copied."
---

# Data migration costs and limits on deletion

A storage provider offers to cut the bakery's bill from £12 to £9 a month. Bob can take the files whenever he likes. To find out whether the offer is worth accepting, he needs the price of leaving, the time to make the new service work and a way to end the old provider's access.

There is a further cost to keeping many independent copies. Every copy that can survive a supplier's disappearance may also survive a request to delete it. Decide which promise matters for each kind of record before distributing it.

## What does leaving actually cost?

Take the [180 gigabyte archive](will-the-archive-be-there-when-i-need-it.md). Suppose both providers meet the same recovery deadline and include one full annual test in the monthly charge. The current supplier bills separately for exporting the data to a competitor. Start the comparison when the new contract begins and keep the old one for one more month.

| Additional expense of moving | Calculation | Cost |
| --- | --- | ---: |
| Transferring the complete archive out | 180 gigabytes × 10p | £18 |
| Importing it and setting up the replacement account | Fixed fee | £10 |
| Keeping the old service until the bakery checks the move | One further month | £12 |
| Checking records, permissions and new invoices received during the move | One hour at £20 | £20 |
| Total | £40 paid to providers and £20 of staff time | £60 |

At £3 a month saved, Bob breaks even after 20 months. Over two years, staying costs £288. Moving costs £216 + £60 = £276. A second hour of staff time would turn the £12 saving into an £8 loss.

Now let the new supplier charge £15 for each full recovery test. Two tests over the same period add £30. Moving now costs £306. If the bakery can make the bill look lower only by giving up the tests, it is buying a different service.

A provider may incur real costs transferring a large archive. Ask for the charge in advance and compare what it costs to move the same data to another service the provider owns. A fee high enough to prevent a move can help sustain the monthly price even if the supplier never collects that fee.

The [UK Competition and Markets Authority's 2025 cloud investigation](https://assets.publishing.service.gov.uk/media/688b8891fdde2b8f73469544/final_decision_report.pdf#page=354) records different experiences in paragraphs 6.439 to 6.444. Charges for taking data out discouraged some customers. In the interviews conducted by Jigsaw, technical difficulties and a weak business case were more often decisive. Ask for a working import as well as a price. A free download in a format only the original supplier can read leaves much of the obstacle intact.

## Who will pay for the last year of storage?

A customer who pays for ten years in advance gives a supplier money to invest in equipment. If it spends the full payment early and fails in year three, the remaining seven years still need funding. Compare three arrangements.

* **Prepayment with staged release.** Hold enough funds independently to pay for future service. Release a portion for equipment where necessary, then pay as the supplier keeps its commitments. Give a replacement a claim on the remaining budget if the first provider fails. Recalculate what that budget can buy as costs change.
* **Renewable contracts or membership.** Pay in ordinary money while the records remain available. Institutions needing the same service could jointly fund recovery staff and a reserve for replacing lost copies. Put someone in charge of renewing the contract when the original customer retires or the funder leaves.
* **Continuing network rewards.** Let independent suppliers earn a network coin for evidence of storage. A supplier can put some of its coins at risk for failing an agreed obligation. The network could use an existing asset or [issue its own coin](../web3-network-coins/role-and-necessity-of-the-network-coin.md). [Filecoin's specification](https://spec.filecoin.io/systems/filecoin_mining/miner_collaterals/) describes the trade-off between requiring enough of a pledge to discourage failure and asking so much that new providers struggle to participate.
* **Storage endowments.** A customer pays one upfront lump sum into a protocol endowment intended to fund centuries of storage on the assumption that storage cost per gigabyte keeps falling over time (the model pioneered by Arweave). This directly addresses what happens after the original customer retires, at the cost of severe failure risk if hardware, energy or retrieval costs stop falling fast enough or if the endowment's native coin loses purchasing power.

Rewards could maintain a pool of independent suppliers even where no single buyer can coordinate them. Check who will pay for keeping **this** archive if more profitable work appears. A penalty that goes to the network still leaves Bob to finance a replacement unless the rules direct funds to that purpose. Paying a penalty cannot reproduce the only surviving copy.

Suppose an emergency replacement costs £40 in provider charges. A deposit of 50 coins worth £1 each initially covers it, provided the bakery can claim the proceeds. At 50p each it covers £25. [The provider's reward can fall at the same time](../web3-network-coins/can-a-coin-keep-the-service-running.md). Keep independent copies and enough readily available funds to meet the deadline. Compare the result with holding the deposit in the currency of the replacement bill.

Use a coin where it improves access to reliable suppliers enough to cover the extra risks and expense. Pay separately for keeping common software working, moving records and restoring service unless the supplier has explicitly included those costs. Give independent providers a route to serve users without paying a single gateway owner for access to every stored file.

## Can the bakery remove a record?

A public recipe that anyone may copy is a good candidate for wide distribution. A delivery address needed for a single order has a very different purpose. Keep those records separate even when they refer to the same sale. The bakery may need to retain the amount and date for an outstanding dispute long after it has finished using the delivery instructions.

Agree in advance who may hold each kind of record, for how long and under what conditions a dispute can extend that period. Include working copies, search indexes, temporary files and backups. Where an older backup must be retained for a time, restrict access, give it an expiry date and keep a record of withdrawals so that restoring it cannot silently republish information.

Removing a search result can make information harder to find while every copy remains. Withdrawing account access can stop future downloads through one provider while leaving earlier recipients in possession of the file. Where recipients can freely copy and redistribute a record, no operator can promise to recall every copy later.

One technical workaround for immutable or widely distributed storage is **cryptographic deletion (crypto-shredding)**: encrypt each customer's or order's records with a dedicated key and destroy that key when retention ends. Crypto-shredding has four sharp limits: (1) the key-management system becomes a new single point of failure or ransom target; (2) permanently stored ciphertext remains exposed to [future cryptographic or quantum decryption](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md#how-could-the-evidence-stop-being-reliable) ("harvest now, decrypt later"); (3) metadata such as file sizes, timestamps and access patterns stays visible; and (4) data-protection regulators under frameworks such as UK and EU GDPR Article 17 dispute whether permanently distributed ciphertext qualifies as legal erasure rather than pseudonymisation.

At the end of the move, ask the new provider to restore the archive with the old gateway unavailable. Check that withdrawn records stay withdrawn, review what the former supplier still holds and verify its agreed disposal process. If legal erasure by a deadline is essential, choose accountable providers whose physical copies can be deleted and audited, and keep the material out of an unrestricted public network even if that network offers the lowest price.
