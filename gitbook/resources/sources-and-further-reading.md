# Sources and further reading

These sources describe different arrangements. A technical design can establish that a feature is possible. It takes separate evidence to judge cost, access and control in sustained use.

<br>

## Core reading

<br>

[**Distributed ledger technology in payment, clearing and settlement**](https://www.bis.org/cpmi/publ/d157.pdf) **(2017), Committee on Payments and Market Infrastructures**

An assessment framework for payment, clearing and settlement. Use it to identify operational dependencies, settlement rules and legal questions before comparing technologies. Its focus on restricted arrangements matters when extending the questions to open participation.

<br>

[**Project Hamilton Phase 1 Executive Summary**](https://www.bostonfed.org/publications/one-time-pubs/project-hamilton-phase-1-executive-summary.aspx) **(2022), Federal Reserve Bank of Boston and MIT Digital Currency Initiative**

Compares two architectures for one trusted processor. The different transaction histories help explain the performance results. [The operator decision](../choosing-a-network/who-should-keep-the-record.md) identifies what this experiment leaves unresolved.

<br>

## Access, competition and cost

<br>

[**Central banks, the monetary system and public payment infrastructures**](https://www.bis.org/publications/bulletin-52-central-banks-monetary-system-and-public-payment-infrastructures-lessons-brazils-pix) **(2022), BIS Bulletin 52**

Describes the participation rules and reach of Brazil's Pix. The [central bank's management report in Portuguese](https://www.bcb.gov.br/content/estabilidadefinanceira/pix/relatorio_de_gestao_pix/relatorio_gestao_pix_2023.pdf) compares merchants' charges in chart 3.5.3. [Apply the rates to the same sales](../evidence-and-adoption/what-working-networks-deliver.md) and check what further costs a merchant would face.

<br>

[**Fast payments, design and adoption**](https://www.bis.org/publications/qr-202403/fast-payments-design-and-adoption) **(2024), BIS Quarterly Review**

Compares the growth of fast payments in 13 jurisdictions. Participation by non-bank providers and public ownership are among the features associated with higher growth. The study measures transactions per person, which can increase even if the same people make all the payments.

<br>

[**Market review of card scheme and processing fees**](https://www.psr.org.uk/media/sogjjvl4/mr22-110-card-sp-fees-mr-final-report-publication-redacted-mar-2025-updated.pdf) **(2025), Payment Systems Regulator**

Sections 6 and 7 examine prices and the explanations for changes in fees. Compare the regulator's evidence for weak competition with the limits of the cost data when judging [the income an incumbent can retain](../choosing-a-network/who-should-own-the-network.md).

<br>

[**Financial reporting by card schemes**](https://www.psr.org.uk/media/e4rar4ho/ps26-3-card-scheme-and-processing-fees-rfr-final-decision-dec-2026.pdf) **(2026), Payment Systems Regulator**

The regulator's decision explains why a charge for a shared service can be hard to assess. Compare [the UK fee findings](../evidence-and-adoption/what-working-networks-deliver.md#can-a-widely-accepted-service-still-face-too-little-competition) with the schemes' case for allocating some costs across the whole network.

<br>

[**Access to UK payment systems for non-bank payment service providers**](https://www.bankofengland.co.uk/payment-and-settlement/access-to-uk-payment-systems-for-non-bank-payment-service-providers), Bank of England

The conditions for direct participation help a smaller firm [compare joining in its own right with relying on a bank](../choosing-a-network/can-separate-providers-work-together.md). Permission to join leaves the cost of operating the service and committing funds to be assessed.

<br>

[**Reimbursement for authorised push payment scams**](https://www.psr.org.uk/information-for-consumers/app-scams-reimbursement-dashboard/) **(2026), Payment Systems Regulator**

The dashboard distinguishes closed claims from those covered by the rules. Use the share of covered losses returned to assess [what a remedy pays for](../governance-and-exit/when-a-transfer-goes-wrong.md). It leaves open the losses people never report.

<br>

[**Evaluation of UNHCR's policy on cash-based interventions**](https://www.unhcr.org/sites/default/files/docs/default/2026-11/full-report-cash-evaluation.pdf) **(2026), UNHCR Evaluation Office**

A wider view of cash assistance against which to consider [the Ukraine pilot](https://ukraine.un.org/en/211593-unhcr-launches-pilot-cash-based-intervention-using-blockchain-technology-humanitarian) and [Stellar's report of the first year's disbursements](https://stellar.org/resilientblockchain). The pilot demonstrates delivery through a shared network. The evaluation explains why digital delivery alone cannot be assumed to save money.

<br>

## Participation and payment

<br>

[**Introduction to Hyperledger Fabric**](https://hyperledger-fabric.readthedocs.io/en/latest/whatis.html) by the Hyperledger Fabric contributors

An example of a permissioned ledger able to operate without a native cryptocurrency. It presumes a way to establish membership and responsibilities. It supplies no estimate of the cost of resisting exclusion by all members.

<br>

[**Bitcoin: A Peer-to-Peer Electronic Cash System**](https://bitcoin.org/bitcoin.pdf) **(2008), Satoshi Nakamoto**

A proposal for a common record with proof of work, coin issuance and fees. A design for rewarding operators leaves open how much future users will pay.

<br>

[**Ethereum Whitepaper**](https://ethereum.org/whitepaper/) **(2014), Vitalik Buterin**

Explains programmable applications on a shared network. Read it as a design proposal. Later changes to [how charges are allocated](https://eips.ethereum.org/EIPS/eip-1559) matter when comparing income with spending.

<br>

[**EIP-1559**](https://eips.ethereum.org/EIPS/eip-1559) **(2019), Vitalik Buterin and co-authors**

Specifies a base fee removed from circulation and a separate priority fee. The [worked comparison](../choosing-a-network/who-pays-and-who-gains-control.md) assumes that fees go to the service. Check that assumption before applying it elsewhere.

<br>

[**Ethereum Proof-of-Stake Consensus Layer**](https://arxiv.org/pdf/2306.10777) **(2023), Dominic Grandjean, Lioba Heimbach and Roger Wattenhofer**

Figures 6 and 7 compare the distribution of influence when operators are grouped differently. The [operator comparison](../web3-network-coins/responsibilities-goals-and-constraints.md#how-many-independent-operators-are-there) asks when independent names actually represent independent decisions.

<br>

[**Blockchain Censorship**](https://arxiv.org/pdf/2305.18545) **(2023), Anton Wahrstätter and colleagues**

Compares the time before transactions appeared in Ethereum blocks in 2022. [The inclusion comparison](../evidence-and-adoption/what-working-networks-deliver.md#does-an-open-network-guarantee-prompt-service) explains why an eventual success can conceal a delay and why a refused attempt may be missing altogether.

<br>

## Exposure across systems

<br>

[**In the Shadow of Bank Runs**](https://www.federalreserve.gov/econres/notes/feds-notes/in-the-shadow-of-bank-run-lessons-from-the-silicon-valley-bank-failure-and-its-impact-on-stablecoins-20251217.html) **(2025), Chuan Du, Ria Sonawane and Cy Watsky**

Reconstructs the effect of Silicon Valley Bank's failure on USDC and the connection to Dai. Compare [links between issuers](../web3-networks/division-of-responsibilities.md) with a failure of common infrastructure. The researchers observed the same episode as the issuer and the other studies of March 2023.

<br>

[**Update on RTGS**](https://www.bankofengland.co.uk/news/2014/october/boe-statement-update-on-rtgs) **(2014), Bank of England**

Compare the number of payments completed after the operating day was extended with the delays to house purchases recorded in the [independent review](https://www.bankofengland.co.uk/news/2015/march/boe-publishes-independent-review-of-rtgs-outage). The two measures answer different questions about [whether people could trade in time](../choosing-a-network/can-people-still-trade-when-a-provider-fails.md#what-can-we-learn-from-real-systems).

<br>

[**USDC Terms**](https://www.circle.com/legal/usdc-terms) **(2026), Circle**

The section on blocked addresses describes the issuer's powers for holders outside the European Economic Area. Use it to distinguish control over a token from control over the network carrying it. Terms can change. They do not measure the incidence of mistaken refusals.

<br>

## Joining and leaving a service

<br>

[**Nexus: enabling instant cross-border payments**](https://www.bis.org/publications/nexus-enabling-instant-cross-border-payments) **(2024), BIS Innovation Hub**

A design for connecting existing instant payment systems. Compare its governance, business model and allocation of responsibilities with the [two cooperatives settling a day's business](../choosing-a-network/can-separate-providers-work-together.md). The number of technical connections alone cannot settle that comparison.

<br>

[**ActivityPub**](https://www.w3.org/TR/2018/REC-activitypub-20180123/) **(2018), World Wide Web Consortium**

The server-to-server part of this standard explains how independently run services exchange messages. [Account migration in Mastodon](https://docs.joinmastodon.org/user/moving/) shows what a person must still do to take relationships to another service. The specification and the implementation answer different questions.

<br>

[**Current Account Switch Service dashboard**](https://www.currentaccountswitch.co.uk/media/fnhbmpbl/cass-dashboard-q1-2025.pdf) **(2025), Pay.UK**

Reports completed switches and redirected payments in the UK. Follow [a bakery changing provider](../governance-and-exit/can-users-really-switch-providers.md#can-a-service-move-the-payments-for-bob) to see which obligations a redirection can preserve and which still need an agreement.

<br>

[**Hard Fork Completed**](https://blog.ethereum.org/en/2016/07/20/hard-fork-completed) **(2016), Vitalik Buterin**

An account of the change made to Ethereum's record following the DAO incident. Read it alongside [Ethereum's account of the continuing split](https://ethereum.org/ethereum-forks/) when considering [how far a change of rules can bind dissenters](../governance-and-exit/who-can-change-the-rules.md#what-if-the-rules-themselves-are-disputed).

<br>

## Interruptions and replacement

<br>

[**P vs NP, Clay Mathematics Institute**](https://www.claymath.org/millennium/p-vs-np/)

The mathematical question and [Stephen Cook's account of possible consequences](https://www.claymath.org/wp-content/uploads/2022/02/MPPc.pdf#page=91). [The two successor networks](../governance-and-exit/can-an-open-network-survive-a-loss-of-trust.md) are an illustration of what a prolonged dispute would cost, with cheaper computation considered separately.

<br>

[**RTGS and CHAPS Annual Report 2024/25**](https://www.bankofengland.co.uk/report/2025/rtgs-and-chaps-annual-report-2024-25) **(2025), Bank of England**

The incident record distinguishes extensions to the time available for settlement from the loss of service during the day. [Compare the outcome for the operator and the customer](../evidence-and-adoption/what-real-networks-show.md).

<br>

[**Solana Mainnet Beta Outage Report**](https://solana.com/news/02-06-24-solana-mainnet-beta-outage-report) **(2024), Anza**

Describes how operators restored service after block finalisation stopped. The [March 2024 network performance report](https://solana.com/news/network-performance-report-march-2024) covers the same incident in its annual figure for availability.

<br>

[**Reassessment of the CHESS replacement project**](https://announcements.asx.com.au/asxpdf/20221117/pdf/45hpl05h1dvvjn.pdf) **(2022), Australian Securities Exchange**

ASX's account of the independent assessment and the decision to pause work. Its estimate of the software written off illustrates a cost of changing direction after considerable development.

<br>

## Charges and funding

<br>

[**TARGET services pricing guide**](https://www.ecb.europa.eu/paym/target/coco/shared/docs/ecb.pricingcoco_target_2026_v3.0.en.pdf) **(2026), European Central Bank**

The real-time settlement account options in section 3.2 give [two banks a reason to choose different tariffs](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md#what-if-businesses-subscribe). Compare that choice with the Bank of England's [2023 decision to use earlier payment values to allocate part of the cost of CHAPS](https://www.bankofengland.co.uk/paper/2023/rtgs-chaps-tariff-consultation-response).

<br>

[**DeFi Lending**](https://www.bankofcanada.ca/wp-content/uploads/2026/04/sap2026-13.pdf) **(2026), Jonathan Chiu and Furkan Danisman**

The study of Aave links incentives, borrowing and liquidation. Read section 5.5 alongside [evidence about prices after liquidations](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#borrowing-against-staked-coins) to distinguish losses for individual borrowers from effects across markets.

<br>

[**Uniswap Liquidity Mining Analysis**](https://gov.uniswap.org/t/uniswap-liquidity-mining-analysis/21416) **(2023), Gauntlet**

Compares the performance of five pools receiving rewards with that of other pools. Mixed results help explain why [additional liquidity that survives withdrawal of a subsidy](../web3-network-coins/stable-demand-incentives-and-network-effects/README.md) needs its own test.

<br>

[**Decentralised dealers?**](https://www.bis.org/publications/working-paper-1227-decentralised-dealers-examining-liquidity-provision-decentralised-exchanges.pdf) **(2024), Matteo Aquilina and colleagues**

Research on the distribution of liquidity provision on decentralised exchanges. Figure 7 informs the [comparison of who supplies liquidity and who receives income](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md).

<br>

[**Inflation and demurrage**](https://aboutcircles.github.io/circles-contracts-v2/candidate-stable/advanced-topics/inflation-demurrage/) by Circles

A technical example of [calculating charges over time](../web3-network-coins/demurrage-implementation-approaches.md). The accounting rules alone cannot establish the value of a holding charge to users or whether a service could fund itself this way.

<br>

[**The response of household customers to negative deposit rates**](https://www.nationalbanken.dk/media/lfxfr1sz/analysis-no9-the-response-of-household-customers-to-negative-deposit-rates.pdf) **(2021), Danmarks Nationalbank**

Compare the evidence on household deposits with [the Swiss study of different exemptions for banks](https://www.snb.ch/en/publications/research/working-papers/2021/working_paper_2021_10). The people affected and their alternatives differ. [Neither setting directly estimates what network coin holders would do](../web3-network-coins/risks-and-challenges.md).

<br>

[**Household Behavior Below the Zero Lower Bound**](https://www.econtribute.de/RePEc/ajk/ajkdps/ECONtribute_418_2026.pdf) **(2026), Asger Lau Andersen, Niels Johannesen and Jens Brøndum Petersen**

An analysis of individual responses in Denmark during the same period covered by the central bank. Changes across a person's accounts help distinguish moving to another bank from reducing deposits overall. A [choice of accounts on one network](../web3-network-coins/risks-and-challenges.md#adoption-and-substitution) could produce different responses.

<br>

[**About Freicoin**](https://freico.in/about/) by the Freicoin project

The project describes [replacing coins removed by a charge](../web3-network-coins/demurrage-implementation-approaches.md) with rewards to operators. Compare the timing and recipients of the two flows before assuming a particular effect on supply or control.

<br>

[**The Natural Economic Order, Part IV**](https://www.community-exchange.org/docs/Gesell/en/neo/part4/1.htm) by Silvio Gesell

The proposal to attach a cost to holding money inspired the network question. Financing operators and changing a seller's bargaining position are separate tests. The [two original spreadsheets](../web3-network-coins/who-pays-under-holding-charges-and-transaction-fees.md#explore-other-rates-and-ownership-outcomes) model possible charges and returns. They illustrate assumptions about behaviour. Comparing live networks requires observations of what participants do.

<br>

[**High-level recommendations for global stablecoin arrangements (2023), Financial Stability Board**](https://www.fsb.org/2023/07/high-level-recommendations-for-the-regulation-supervision-and-oversight-of-global-stablecoin-arrangements-final-report/)

Recommendation 9 covers redemption rights. Compare those terms with the [proposed backing for immediately spendable claims](../web3-network-coins/recommended-demurrage-implementation.md#what-backs-a-payment-balance).

<br>

[**Liquid and pooled staking, Ethereum.org**](https://ethereum.org/en/staking/pools/)

Describes a tradable claim on committed stake. Its [use as collateral](../web3-network-coins/stable-demand-incentives-and-network-effects/financial-liquidity-incentive-options.md#can-one-asset-earn-several-rewards) raises a question about who can withdraw during a shortage.
