# Sources and further reading

These sources describe different arrangements. A technical design can establish that a feature is possible. It takes separate evidence to judge cost, access and control in sustained use.

## Core reading

[**The Economy 1.0, Unit 2**](https://books.core-econ.org/the-economy-v1/book/text/02.html) **(2017), The CORE Team**

Section 2.3 introduces economic rent using the next best opportunity. In the [access price example](../understanding-networks/when-does-a-network-earn-economic-rent.md), the alternative must allow for the cost of investment and the risk of connecting customers who might never arrive.

[**Online platforms and digital advertising**](https://assets.publishing.service.gov.uk/media/5fa557668fa8f5788db46efc/Final_report_Digital_ALT_TEXT.pdf#page=133) **(2020), UK Competition and Markets Authority**

Compare the arguments about opening access to social connections with the costs of sharing information about other people. [A public protocol](../understanding-networks/what-should-a-public-protocol-guarantee.md) still leaves decisions about consent, control of distribution and exclusion.

[**Distributed ledger technology in payment, clearing and settlement**](https://www.bis.org/cpmi/publ/d157.pdf) **(2017), Committee on Payments and Market Infrastructures**

An assessment framework for payment, clearing and settlement. Use it to identify operational dependencies, settlement rules and legal questions before comparing technologies. Its focus on restricted arrangements matters when extending the questions to open participation.

[**Project Hamilton Phase 1 Executive Summary**](https://www.bostonfed.org/publications/one-time-pubs/project-hamilton-phase-1-executive-summary.aspx) **(2022), Federal Reserve Bank of Boston and MIT Digital Currency Initiative**

Compares two architectures for one trusted processor. The different transaction histories help explain the performance results. [The operator decision](../choosing-a-network/who-should-keep-the-record.md) identifies what this experiment leaves unresolved.

## Social media and discovery

[**ActivityPub**](https://www.w3.org/TR/activitypub/) **(2018), World Wide Web Consortium**

The specification describes how independent servers exchange content. [Mastodon's migration guide](https://docs.joinmastodon.org/user/moving/) explains what a move preserves and where the old host is needed. The [AT Protocol overview](https://atproto.com/guides/overview) describes separate responsibilities for hosting, relaying updates and presenting a view of the network. Try [moving after a host closes](../social-media-networks/can-i-change-apps-and-keep-my-audience.md) in each arrangement.

[**The Effects of Group Sanctions on Participation and Toxicity**](https://arxiv.org/pdf/2404.02109) **(2024), Carl Colglazier, Nathan TeBlunthuis and Aaron Shaw**

A comparison of previously connected accounts after servers cut ties. It helps distinguish [changes in the amount people post](../social-media-networks/who-decides-what-people-see.md) from changes in what other people encounter.

## Commerce and reputation

[**The value of reputation on eBay**](https://rzeckhauser.scholars.harvard.edu/sites/g/files/omnuum4441/files/rzeckhauser/files/reputation_ebay.pdf) **(2006), Paul Resnick, Richard Zeckhauser, John Swanson and Kate Lockwood**

The researchers compared sales by the same dealer using different identities. Their experiment on vintage postcards gives a reason to test [what a seller loses on moving](../commerce-networks/can-buyers-trust-a-seller-who-changes-apps.md). Other markets, identities and ways of carrying evidence need their own comparisons.

[**Amazon's marketplace commitments**](https://ec.europa.eu/commission/presscorner/api/files/document/print/da/speech_22_7850/SPEECH_22_7850_EN.pdf) **(2022), Margrethe Vestager, European Commission**

The explanation covers how Amazon can use sellers' information, select offers and set delivery conditions. Compare a change in those terms with [multiple shops able to sell the same stock](../commerce-networks/can-one-listing-reach-many-shopfronts.md). The commitments themselves do not measure the gains to customers or sellers.

[**Open Network for Digital Commerce and access for small sellers**](https://www.pib.gov.in/PressReleasePage.aspx?PRID=2204664&lang=8&reg=20) **(2025), Ministry of Commerce and Industry, India**

Reports the number of live retail sellers and describes help with joining. The network explains the responsibilities of [buyer apps](https://www.ondc.org/pages/buyer-network-participants.html), [seller apps](https://www.ondc.org/pages/seller-network-participants.html) and [the complaints process](https://www.ondc.org/pages/complaint.html). Compare those promises with [what it would cost to honour a guarantee](../commerce-networks/who-refunds-the-buyer-when-an-order-fails.md).

## Computing, storage and recovery

[**The LHC enters a new phase**](https://home.cern/the-lhc-enters-a-new-phase/) **(2010), CERN**

Reports daily computing activity across independent centres. Compare [annual resource pledges](https://wlcg.web.cern.ch/reporting/) with a [market for leases](https://akash.network/docs/learn/core-concepts/providers-leases/). Check which arrangement serves an occasional customer and [who pays for a failed job](../distributed-computing/what-computing-work-should-earn-a-payment.md).

[**Filecoin News 94**](https://filecoin.io/blog/filecoin-news-94) **(2024), Emily Vaughan**

Reports Spark measurements of retrieval from Filecoin providers. Read alongside [the reward mechanism](https://docs.filecoin.io/reference/built-in-actors), [IPFS guidance on retaining data](https://docs.ipfs.tech/concepts/persistence/) and the [LOCKSS community preservation model](https://www.lockss.org/about/frequently-asked-questions). Compare the work each rewards or supports with [recovering an entire archive](../distributed-storage/will-the-archive-be-there-when-i-need-it.md).

[**Cloud services market investigation**](https://assets.publishing.service.gov.uk/media/688b8891fdde2b8f73469544/final_decision_report.pdf#page=354) **(2025), UK Competition and Markets Authority**

Paragraphs 6.439 to 6.444 distinguish customers deterred by data transfer charges from those for whom technical difficulties or a weak case for moving mattered more. [Work through an exit bill](../distributed-storage/can-i-afford-to-move-or-delete-my-records.md) before deciding which change would help.

[**Private cloud deletion**](https://cloud.google.com/blog/products/infrastructure/details-of-google-cloud-gcve-incident) **(2024) and [Regional service interruptions](https://status.cloud.google.com/incidents/ow5i3PPK96RduMcb1SsW) (2025), Google Cloud**

Two provider reports describe [why physical distance alone can mislead](../evidence-and-adoption/what-real-networks-show.md). In the 2024 UniSuper incident, a shared control-plane error deleted both geographic regions simultaneously, and restoration relied on independent backups kept with an additional third-party provider outside Google Cloud alongside Google Cloud Storage. In the 2025 incident a change in policy reached services across many regions.

## Access, competition and cost

[**Central banks, the monetary system and public payment infrastructures**](https://www.bis.org/publications/bulletin-52-central-banks-monetary-system-and-public-payment-infrastructures-lessons-brazils-pix) **(2022), BIS Bulletin 52**

Describes the participation rules and reach of Brazil's Pix. The [central bank's management report in Portuguese](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/relatorio_de_gestao_pix/relatorio_gestao_pix_2023.pdf) compares merchants' charges in chart 3.5.3. [Apply the rates to the same sales](../evidence-and-adoption/what-working-networks-deliver.md) and check what further costs a merchant would face.

[**Fast payments, design and adoption**](https://www.bis.org/publications/qr-202403/fast-payments-design-and-adoption) **(2024), BIS Quarterly Review**

Compares the growth of fast payments in 13 jurisdictions. Participation by non-bank providers and public ownership are among the features associated with higher growth. The study measures transactions per person, which can increase even if the same people make all the payments.

[**Integrating Fragmented Networks**](https://www.imf.org/-/media/files/publications/wp/2025/english/wpiea2025126-print-pdf.pdf) **(2025, revised 2026), Alexander Copestake, Divya Kirti, Maria Soledad Martinez Peria and Yao Zeng**

Pages 3–5 compare digital payment use across Indian districts with different levels of fragmentation before platforms connected. Distinguish the observed differences from the model used to estimate the effect across India.

[**Mobile Money, Interoperability, and Financial Inclusion**](https://www.nber.org/papers/w31696) **(2023), Markus K. Brunnermeier, Nicola Limodio and Lorenzo Spadavecchia**

The authors compare fees and mobile network coverage as African mobile money systems connect. [Tables 7 and A.36](https://www.nber.org/system/files/working_papers/w31696/w31696.pdf) examine differences between districts and the role of rural subsidies. Compare [who can still connect](../evidence-and-adoption/what-working-networks-deliver.md#who-can-still-connect-after-prices-fall) with the price paid by remaining users.

[**Market review of card scheme and processing fees**](https://www.psr.org.uk/media/sogjjvl4/mr22-110-card-sp-fees-mr-final-report-publication-redacted-mar-2025-updated.pdf) **(2025), Payment Systems Regulator**

Sections 6 and 7 examine prices and the explanations for changes in fees. Compare the regulator's evidence for weak competition with the limits of the cost data when judging [the income an incumbent can retain](../choosing-a-network/who-should-own-the-network.md).

[**Financial reporting by card schemes**](https://www.psr.org.uk/media/e4rar4ho/ps26-3-card-scheme-and-processing-fees-rfr-final-decision-dec-2026.pdf) **(2026), Payment Systems Regulator**

The regulator's decision explains why a charge for a shared service can be hard to assess. Compare [the UK fee findings](../evidence-and-adoption/what-working-networks-deliver.md#can-a-widely-accepted-service-still-face-too-little-competition) with the schemes' case for allocating some costs across the whole network.

[**Access to UK payment systems for non-bank payment service providers**](https://www.bankofengland.co.uk/payments/access-to-uk-payment-systems-for-non-bank-payment-service-providers), Bank of England

The conditions for direct participation help a smaller firm [compare joining in its own right with relying on a bank](../choosing-a-network/can-separate-providers-work-together.md). Permission to join leaves the cost of operating the service and committing funds to be assessed.

[**Reimbursement for authorised push payment scams**](https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/) **(2026), Payment Systems Regulator**

The dashboard distinguishes closed claims from those covered by the rules. Use the share of covered losses returned to assess [what a remedy pays for](../governance-and-exit/when-a-transfer-goes-wrong.md). It leaves open the losses people never report.

[**Evaluation of UNHCR's policy on cash-based interventions**](https://www.unhcr.org/sites/default/files/docs/default/2026-11/full-report-cash-evaluation.pdf) **(2026), UNHCR Evaluation Office**

A wider view of cash assistance against which to consider [the Ukraine pilot](https://ukraine.un.org/en/211593-unhcr-launches-pilot-cash-based-intervention-using-blockchain-technology-humanitarian) and [Stellar's report of the first year's disbursements](https://stellar.org/resilientblockchain). The pilot demonstrates delivery through a shared network. The evaluation explains why digital delivery alone cannot be assumed to save money.

[**Complaint, United States v. Visa Inc. and Plaid Inc.**](https://www.justice.gov/atr/case-document/file/1334736/dl) **(2020), US Department of Justice**

Sets out why a firm might buy a rival to protect its existing income. These are one side's allegations and the companies [ended the deal](https://www.justice.gov/atr/division-operations/division-update-spring-2021/protecting-nascent-competition-visa-and-plaid-abandon-anticompetitive-merger) before a trial. Compare them with [what an incumbent could afford to pay](../choosing-a-network/who-should-own-the-network.md#how-can-control-of-infrastructure-be-limited).

[**NPCI extends 30% UPI market share cap deadline**](https://www.businesstoday.in/amp/tech-today/news/story/npci-extends-30-upi-market-share-cap-deadline-on-3rd-party-apps-to-december-2026-459171-2024-12-31) **(2024), Business Today**

A news report on India's limit on the share of any one payment application. It shows the difficulty of enforcing a ceiling after two firms have come to serve most customers. Check whether the deadline has moved again.

[**Artificial Intelligence, Algorithmic Pricing, and Collusion**](https://econpapers.repec.org/RePEc:aea:aecrev:v:110:y:2020:i:10:p:3267-97) **(2020), Emilio Calvano, Giacomo Calzolari, Vincenzo Denicolò and Sergio Pastorello**

In a simulated market, pricing programs learned to keep prices above the competitive level without communicating. [Agents choosing networks](../choosing-a-network/what-could-superintelligence-change.md#could-the-agents-raise-prices-together) could face the same temptation. A simulation cannot tell us how common the behaviour would be in a real market.

## Participation and payment

[**Introduction to Hyperledger Fabric**](https://hyperledger-fabric.readthedocs.io/en/latest/whatis.html) by the Hyperledger Fabric contributors

An example of a permissioned ledger able to operate without a native cryptocurrency. It presumes a way to establish membership and responsibilities. It supplies no estimate of the cost of resisting exclusion by all members.

[**Bitcoin: A Peer-to-Peer Electronic Cash System**](https://bitcoin.org/bitcoin.pdf) **(2008), Satoshi Nakamoto**

A proposal for a common record with proof of work, coin issuance and fees. A design for rewarding operators leaves open how much future users will pay.

[**Ethereum Whitepaper**](https://ethereum.org/whitepaper/) **(2014), Vitalik Buterin**

Explains programmable applications on a shared network. Read it as a design proposal. Later changes to [how charges are allocated](https://eips.ethereum.org/EIPS/eip-1559) matter when comparing income with spending.

[**EIP-1559**](https://eips.ethereum.org/EIPS/eip-1559) **(2019), Vitalik Buterin and co-authors**

Specifies a base fee removed from circulation and a separate priority fee. The [worked comparison](../choosing-a-network/who-pays-and-who-gains-control.md) assumes that fees go to the service. Check that assumption before applying it elsewhere.

[**Ethereum Proof-of-Stake Consensus Layer**](https://arxiv.org/pdf/2306.10777) **(2023), Dominic Grandjean, Lioba Heimbach and Roger Wattenhofer**

Figures 6 and 7 compare the distribution of influence when operators are grouped differently. [Lido's report for the first half of 2026](https://lido.fi/ldo-hub/reports/h1-2026) gives later shares by service. The [operator comparison](../web3-network-coins/responsibilities-goals-and-constraints.md#how-many-independent-operators-are-there) asks when independent names actually represent independent decisions.

[**Blockchain Censorship**](https://arxiv.org/pdf/2305.18545) **(2023), Anton Wahrstätter and colleagues**

Compares the time before transactions appeared in Ethereum blocks in 2022. [The inclusion comparison](../evidence-and-adoption/what-working-networks-deliver.md#does-an-open-network-guarantee-prompt-service) explains why an eventual success can conceal a delay and why a refused attempt may be missing altogether. The transactions involved a service under [US sanctions from August 2022](https://home.treasury.gov/news/press-releases/jy0916) until [March 2025](https://home.treasury.gov/news/press-releases/sb0057).

## Exposure across systems

[**In the Shadow of Bank Runs**](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) **(2025), Chuan Du, Ria Sonawane and Cy Watsky**

Reconstructs the effect of Silicon Valley Bank's failure on USDC and the connection to Dai. Compare [links between issuers](../web3-networks/division-of-responsibilities.md) with a failure of common infrastructure. The researchers observed the same episode as the issuer and the other studies of March 2023.

[**Update on RTGS**](https://www.bankofengland.co.uk/news/2014/october/boe-statement-update-on-rtgs) **(2014), Bank of England**

Compare the number of payments completed after the operating day was extended with the delays to house purchases recorded in the [independent review](https://www.bankofengland.co.uk/news/2015/march/boe-publishes-independent-review-of-rtgs-outage). The two measures answer different questions about [whether people could trade in time](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#what-can-we-learn-from-real-systems).

[**USDC Terms**](https://www.circle.com/legal/usdc-terms) **(2026), Circle**

The section on blocked addresses describes the issuer's powers for holders outside the European Economic Area. Use it to distinguish control over a token from control over the network carrying it. Terms can change. They do not measure the incidence of mistaken refusals.

[**Sanctions against Russia: the role of SWIFT**](https://www.banque-france.fr/en/publications-and-statistics/publications/sanctions-against-russia-role-swift) **(2022), Banque de France**

Explains why a cooperative owned by its member banks had to exclude some of them. Compare [what the exclusion changed](../evidence-and-adoption/what-real-networks-show.md#what-happens-when-a-shared-service-is-told-to-exclude-a-countrys-banks) with [the signs of a legitimate refusal](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#when-is-a-refusal-legitimate). The author is a central bank within the European Union and describes the measures from that position.

## Evidence, privacy and delegation

[**Model Law on Warehouse Receipts**](https://uncitral.un.org/en/mlwr) **(2024), UNCITRAL and UNIDROIT**

Chapters II–V separate the receipt, transfer, rights in the goods and delivery. Compare the model offered to legislators with [a baker's purchase on credit](../how-transfers-work/who-can-collect-the-flour.md) and enacted statutes such as the UK [Electronic Trade Documents Act 2023](https://www.legislation.gov.uk/ukpga/2023/38/contents/enacted), which recognises exclusive electronic control of warehouse receipts without mandating a single central registrar.

[**United States Warehouse Act regulations, 7 CFR part 869**](https://www.govinfo.gov/content/pkg/CFR-2026-title7-vol7/xhtml/CFR-2026-title7-vol7-subtitleB-chapVIII.html) **(2026), US Department of Agriculture**

Sections 869.303 and 869.401 describe electronic warehouse receipts and providers under the US federal scheme. Check who can transfer a receipt, who may see the holder's identity and what notice precedes a change of provider.

[**Digital Pound Lab, Phase 2 update**](https://www.bankofengland.co.uk/the-digital-pound/lab/digital-pound-lab-phase-2-update) **(2026), Bank of England**

The experimental payment references illustrate how a shop could issue a refund without retaining a reusable address. [Try a refund after the payer moves](../how-transfers-work/who-needs-to-see-a-payment.md) and the original provider is unavailable.

[**Project Tourbillon**](https://www.bis.org/publications/project-tourbillon-exploring-privacy-security-and-scalability-cbdcs) **(2023), BIS Innovation Hub**

Tests two forms of digital cash that hide the payer from the shop, the banks and the central bank. Chapter 3 reports how much slower payments became with signatures designed to resist quantum computers. Compare [what each technique leaves visible](../how-transfers-work/who-needs-to-see-a-payment.md#can-a-payment-be-checked-without-being-seen).

[**Financial Lives 2024**](https://www.fca.org.uk/publication/financial-lives/financial-lives-survey-2024-key-findings.pdf) **(2025), Financial Conduct Authority**

Chapter 4 describes internet use, skills and digital exclusion among UK adults. Include people unable to start a transaction when assessing the need for assisted access.

[**Variable Recurring Payments**](https://standards.openbanking.org.uk/get-started/propositions/p26/) **(accessed 2026), Open Banking Standards**

Section 3.2 explains how to limit the amount or number of payments under a consent. Compare this with [a total across several agents and providers](../governance-and-exit/can-i-stop-every-agent-and-still-buy-directly.md) that includes purchases on credit.

## Joining and leaving a service

[**Nexus: enabling instant cross-border payments**](https://www.bis.org/publications/nexus-enabling-instant-cross-border-payments) **(2024), BIS Innovation Hub**

A design for connecting existing instant payment systems. Compare its governance, business model and allocation of responsibilities with the [two cooperatives settling a day's business](../choosing-a-network/can-separate-providers-work-together.md). The number of technical connections alone cannot settle that comparison.

[**Current Account Switch Service dashboard, third quarter**](https://www.currentaccountswitch.co.uk/media/verb2etj/cass-dashboard-q3-2026.pdf) **(2026), Pay.UK**

Reports completed switches and redirected payments in the UK. Follow [a bakery changing provider](../governance-and-exit/can-users-really-switch-providers.md#can-a-service-move-the-payments-for-bob) to see which obligations a redirection can preserve and which still need an agreement.

[**Hard Fork Completed**](https://blog.ethereum.org/en/2016/07/20/hard-fork-completed) **(2016), Vitalik Buterin**

An account of the change made to Ethereum's record following the DAO incident. Read it alongside [Ethereum's account of the continuing split](https://ethereum.org/ethereum-forks/) when considering [how far a change of rules can bind dissenters](../governance-and-exit/who-can-change-the-rules.md#what-if-the-rules-themselves-are-disputed).

## Interruptions and replacement

[**TSB fined for operational resilience failings**](https://www.fca.org.uk/news/press-releases/tsb-fined-48m-operational-resilience-failings) **(2022), Financial Conduct Authority**

The 2018 migration moved the data successfully while several channels failed. [Compare a planned switch and a migration](../evidence-and-adoption/what-real-networks-show.md#can-the-record-move-while-customers-lose-access) before relying on a rapid replacement.

[**Transition to Post-Quantum Cryptography Standards, IR 8547**](https://csrc.nist.gov/pubs/ir/8547/final) **(2026), National Institute of Standards and Technology**

Sets dates for retiring the digital signatures most networks use today under US standards. Use it to plan [a move while the record is still trusted](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md#how-could-the-evidence-stop-being-reliable). An open network must agree its own dates and decide what happens to owners who never respond.

[**P vs NP, Clay Mathematics Institute**](https://www.claymath.org/millennium/p-vs-np/)

The mathematical question and [Stephen Cook's account of possible consequences](https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf#page=91). [The two successor networks](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md) are an illustration of what a prolonged dispute would cost, with cheaper computation considered separately.

[**RTGS and CHAPS Annual Report 2024/25**](https://www.bankofengland.co.uk/report/2025/rtgs-and-chaps-annual-report-2024-25) **(2025), Bank of England**

The incident record distinguishes extensions to the time available for settlement from the loss of service during the day. [Compare the outcome for the operator and the customer](../evidence-and-adoption/what-real-networks-show.md).

[**Solana Mainnet Beta Outage Report**](https://solana.com/news/02-06-24-solana-mainnet-beta-outage-report) **(2024), Anza**

Describes how operators restored service after block finalisation stopped. The [March 2024 network performance report](https://solana.com/news/network-performance-report-march-2024) covers the same incident in its annual figure for availability.

[**Reassessment of the CHESS replacement project**](https://announcements.asx.com.au/asxpdf/20221117/pdf/45hpl05h1dvvjn.pdf) **(2022), Australian Securities Exchange**

ASX's account of the independent assessment and the decision to pause work. Its estimate of the software written off illustrates a cost of changing direction after considerable development. Its [2026 roadmap](https://www.asx.com.au/content/dam/asx/markets/clearing-and-settlement-services/chess-public-roadmap-update-report.pdf) describes the replacement now under way in two stages, with clearing already moved and settlement planned for 2029.

## Charges and funding

[**TARGET services pricing guide**](https://www.ecb.europa.eu/paym/target/coco/shared/docs/ecb.pricingcoco_target_2026_v3.0.en.pdf) **(2026), European Central Bank**

The real-time settlement account options in section 3.2 give [two banks a reason to choose different tariffs](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md#what-if-businesses-subscribe). Compare that choice with the Bank of England's [2023 decision to use earlier payment values to allocate part of the cost of CHAPS](https://www.bankofengland.co.uk/paper/2023/rtgs-chaps-tariff-consultation-response).

[**DeFi Lending**](https://www.bankofcanada.ca/wp-content/uploads/2026/04/sap2026-13.pdf) **(2026), Jonathan Chiu and Furkan Danisman**

The study of Aave links incentives, borrowing and liquidation. Read section 5.5 alongside [evidence about prices after liquidations](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#borrowing-against-staked-coins) to distinguish losses for individual borrowers from effects across markets.

[**Uniswap Liquidity Mining Analysis**](https://gov.uniswap.org/t/uniswap-liquidity-mining-analysis/21416) **(2023), Gauntlet**

Compares the performance of five pools receiving rewards with that of other pools. Mixed results help explain why [additional liquidity that survives withdrawal of a subsidy](../web3-network-coins/stable-demand-incentives-and-network-effects/README.md) needs its own test.

[**Decentralised dealers?**](https://www.bis.org/publications/working-paper-1227-decentralised-dealers-examining-liquidity-provision-decentralised-exchanges.pdf) **(2024), Matteo Aquilina and colleagues**

Research on the distribution of liquidity provision on decentralised exchanges. Figure 7 informs the [comparison of who supplies liquidity and who receives income](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md).

[**Inflation and demurrage**](https://aboutcircles.github.io/circles-contracts-v2/candidate-stable/advanced-topics/inflation-demurrage/) by Circles

A technical example of [calculating charges over time](../web3-network-coins/demurrage-implementation-approaches.md). The accounting rules alone cannot establish the value of a holding charge to users or whether a service could fund itself this way.

[**Heterogeneity and Persistence in Returns to Wealth**](https://web.stanford.edu/~pista/FGMP.pdf#page=44) **(2020), Andreas Fagereng, Luigi Guiso, Davide Malacrino and Luigi Pistaferri**

Table 10 compares returns on Norwegian deposits. [Compare access at different holding sizes](../choosing-a-network/can-ownership-pay-for-more-ownership.md#can-a-small-holder-get-the-same-terms) before assuming that a published rate gives all owners the same opportunity. Account terms, other services and the ability to find a better offer can differ.

[**Compounding of Wealth in Proof-of-Stake Cryptocurrencies**](https://arxiv.org/abs/1809.07468) **(2018), Giulia Fanti and colleagues**

Shows how the size and timing of rewards can spread owners' shares apart by luck alone, and proposes a schedule that limits the effect. Read it with the two studies below when asking [who would keep paying](../choosing-a-network/can-ownership-pay-for-more-ownership.md#who-would-keep-paying).

[**Evolution of Shares in a Proof-of-Stake Cryptocurrency**](https://ideas.repec.org/p/ebg/heccah/1339.html) **(2021), Ioanid Roşu and Fahad Saleh**

Finds that owners who keep their rewards staked can expect the share they started with. This is the strongest argument against assuming that staking concentrates ownership. It leaves open what happens when other people pay the fees or terms differ between owners.

[**Coin concentration of Proof-of-Stake blockchains**](https://ideas.repec.org/a/eee/ecolet/v229y2023ics0165176523002446.html) **(2023), Felix Irresberger and Ruomei Yang**

Attributes changes in concentration on working networks to investors entering and leaving. Compare who produces blocks with who ultimately owns the stake before applying the result to a particular holder.

[**The response of household customers to negative deposit rates**](https://www.nationalbanken.dk/media/lfxfr1sz/analysis-no9-the-response-of-household-customers-to-negative-deposit-rates.pdf) **(2021), Danmarks Nationalbank**

Compare the evidence on household deposits with [the Swiss study of different exemptions for banks](https://www.snb.ch/en/publications/research/working-papers/2021/working_paper_2021_10). The people affected and their alternatives differ. [Neither setting directly estimates what network coin holders would do](../web3-network-coins/risks-and-challenges.md).

[**Household Behavior Below the Zero Lower Bound**](https://www.econtribute.de/RePEc/ajk/ajkdps/ECONtribute_418_2026.pdf) **(2026), Asger Lau Andersen, Niels Johannesen and Jens Brøndum Petersen**

An analysis of individual responses in Denmark during the same period covered by the central bank. Changes across a person's accounts help distinguish moving to another bank from reducing deposits overall. A [choice of accounts on one network](../web3-network-coins/risks-and-challenges.md#adoption-and-substitution) could produce different responses.

[**About Freicoin**](https://freico.in/about/) by the Freicoin project

The project describes [replacing coins removed by a charge](../web3-network-coins/demurrage-implementation-approaches.md) with rewards to operators. Compare the timing and recipients of the two flows before assuming a particular effect on supply or control.

[**The Natural Economic Order, Part IV**](https://www.community-exchange.org/docs/Gesell/en/neo/part4/1.htm) by Silvio Gesell

The proposal to attach a cost to holding money inspired the network question. Financing operators and changing a seller's bargaining position are separate tests. The [worked rate comparisons](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md#explore-other-rates-and-ownership-outcomes) model possible charges and returns under stated assumptions. Comparing live networks requires observations of what participants do.

[**High-level recommendations for global stablecoin arrangements**](https://www.fsb.org/2023/07/high-level-recommendations-for-the-regulation-supervision-and-oversight-of-global-stablecoin-arrangements-final-report/) **(2023), Financial Stability Board**

Recommendation 9 covers redemption rights. Compare those terms with the [proposed backing for immediately spendable claims](../how-transfers-work/when-can-the-baker-spend-the-money.md#what-backs-a-payment-balance).

[**Leverage Staking with Liquid Staking Derivatives**](https://arxiv.org/pdf/2401.08610) **(2024), Xihan Xiong and colleagues**

Pages 12–13 compare returns on completed positions. Review the selection of 289 out of 442 positions before applying the results to [repeated borrowing against stake](../web3-network-coins/recommended-demurrage-implementation.md#can-two-losses-leave-a-gain). The observed use of leverage leaves its future cost and risks open.

[**Liquid and pooled staking, Ethereum.org**](https://ethereum.org/en/staking/pools/)

Describes a tradable claim on committed stake. Its [use as collateral](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#can-one-asset-earn-several-rewards) raises a question about who can withdraw during a shortage.
