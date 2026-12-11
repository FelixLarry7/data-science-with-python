# P11. Source and permissible use

## Authored inputs

The six-hundred-household experiment uses the manuscript’s original `data/ch34_capstone.py`. Its SHA-256 digest is `a94ad40c7913f15b908e8738b3d23e4b1a9940baa3eaa49ad0418c457b656527`. It deterministically creates three features, an unseen area disturbance, a binary reference outcome and hypothetical household weights. Its synthetic design uses 30 areas of 20 households. There is no source survey row, applicant register, beneficiary record, geographic crosswalk, cost schedule or grievance case behind any generated unit.

The supplementary appeals drill in `run.py` uses independent pseudorandom draws from seed 3412. Each household without a first-round direct appointment is assigned a 20% scenario propensity to request reconsideration, independent of label and area. Fixed uniform lottery numbers allocate available appeal appointments. The request and appointment calculations use unweighted household counts. The coverage and error calculations evaluate simulated outcomes using hypothetical weights. Raw synthetic IDs remain in program memory for tie-breaking only. Both public CSV and JSON releases contain aggregate measurements.

A direct invitation or an appeal appointment is an opportunity for assessment. It is not a benefit award, an adjudicated successful appeal or evidence of legal entitlement. The lottery only models congestion to test an appointment reserve. An actual appeals process must offer a review on the merits, an accessible route to request correction and a means to resolve outstanding cases. When reserve is zero, simulated filings still occur and all await later appointments in that round.

## External context and access

Ghana Statistical Service describes GLSS7 as a 2016/17 household living-standards survey. Its data catalogue requires sign-in to obtain the data, and its confidentiality guidance describes controlled microdata access. No GLSS7 file was downloaded or used in the generator. An authorised replication would require the welfare aggregate and its exact line, household weights and identifiers, sampled strata and PSUs, and genuinely pre-decision features. It would also require a local linkage and release protocol before any comparison with a beneficiary register. Historical survey representativeness does not establish the composition of present applicants. [GSS GLSS7](https://microdata.statsghana.gov.gh/index.php/catalog/97) · [GSS access](https://microdata.statsghana.gov.gh/index.php/catalog/97/get-microdata) · [GSS confidentiality](https://www.statsghana.gov.gh/about/privacy-confidentiality)

The World Bank discusses targeting objectives, inclusion and exclusion costs, and programme-delivery conditions in its 2022 overview. It is cited for conceptual context. No third-party figure, publication page or administrative data are reproduced. The learned model, point schedule, threshold, cost ratio, capacity, simulated appeal propensity and scenario results should not be attributed to the World Bank or GSS. [World Bank publication](https://www.worldbank.org/en/topic/socialprotection/publication/a-new-look-at-old-dilemmas-revisiting-targeting-in-social-assistance)

The optional private evaluation is documented in [PRIVATE_INPUTS.md](PRIVATE_INPUTS.md). It uses independently supplied real annual consumption and a fixed geographic split. Exercising the software on a fabricated cohort does not establish an observed Ghana result.

The access descriptions above were checked on 11 December 2026.
