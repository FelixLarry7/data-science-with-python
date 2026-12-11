# Private household-level cutoff analysis

Project 12’s published Ghana results come from the evaluation report. This optional program estimates a separate discontinuity using a household extract supplied by an authorised analyst. The publisher supplies the code and a deterministic synthetic test. The Ghana household-level threshold effect remains unestimated in the reader package.

## Define the comparison

Document the score in the release actually supplied, its pre-programme reference population, standardisation or centring, the cutoff on that scale, eligibility direction and assignment of exact ties. The evaluation report describes eligibility on the lower-score side. Its centred figures and a separately published standardised cutoff use different coordinates. Reconcile them with the custodian’s documentation before selecting a value. Re-standardising the analytic sample changes the cutoff unless its transformation is carried through. Reconstruct the categorically eligible applicant cohort in the sampled communities, and choose a common household outcome, price basis, primary bandwidth and sensitivity widths before looking at results. [UNICEF Ghana evaluation reports](https://www.unicef.org/innocenti/reports/ghana-leap-1000-programme) · [Transfer Project access and conditions](https://data.cpc.unc.edu/projects/13/view)

Prepare one CSV row per baseline household, including households lost to follow-up. Use a private working directory under the applicable agreement. Source-specific missing codes need conversion to empty fields. The program reads local files and writes aggregate diagnostics. A small-domain table may still require disclosure review before release.

| Field | Definition |
|---|---|
| unit_id, cluster | Unique household key and the community or other documented independent sampling/assignment cluster. Both are private. |
| score | Pre-assignment running score on the exact scale corresponding to the supplied cutoff. |
| outcome_2015, outcome_2017 | Harmonised baseline and follow-up outcome, in the same units. Leave unavailable observations empty. |
| offered, received | Recorded programme offer and actual receipt over the specified follow-up period. Use 1, 0 or empty for unknown. Document each exposure period. |
| Additional columns | Predetermined numeric covariates for balance. A categorical population column can select a prespecified subpopulation. |

## Execute locally

The test needs only Python, NumPy, pandas and SciPy. It generates its own artificial records and prints the verification result.

```bash
python ghana_authorised_rd.py --self-test
```

For an authorised extract, set the shell variables in this example to the documented values and existing private paths. The first bandwidth is primary. Supply a specific source and page, cohort definition, outcome units and price basis.

```bash
python ghana_authorised_rd.py --input "$HOUSEHOLD_CSV" --output "$PRIVATE_RESULT" \
  --cutoff "$FILE_CUTOFF" --direction "$ELIGIBLE_DIRECTION" --ties "$TIE_RULE" \
  --bandwidths "$PRIMARY_H" "$NARROW_H" "$WIDE_H" \
  --assignment-source "$DOCUMENT_AND_SCORE_CROSSWALK" \
  --population "$COHORT_DEFINITION" --outcome-unit "$HARMONISED_OUTCOME_UNIT" \
  --covariates household_size_2015
```

Allowed eligibility directions are `below` and `above`. Tie rules are `eligible`, `comparison` and `exclude`. Document exclusion as a sensitivity if assignment at an exact tie is unresolved. Use `--population-column FIELD --population-value VALUE` only when the source contains multiple candidate groups. Remove the example covariate if unavailable. The baseline outcome is always examined for balance.

## Read the diagnostics

Each bandwidth fits two local lines using triangular weights, excluding observations at the zero-weight outer boundaries. Every jump is the eligible-side limit minus the comparison-side limit. The primary change is 2017 minus 2015 on complete pairs. On identical pairs, subtracting the estimated baseline jump from the follow-up jump reproduces it. The separately reported follow-up level uses all observed 2017 outcomes. Equating the change and follow-up estimands requires a continuous baseline conditional mean.

Read the strict left/right support, nearest gaps, score concentration, tie counts and available clusters before comparing point estimates. Compare missingness by eligibility side, the retention-indicator discontinuities, baseline balance, the observed offer jump and both receipt jumps. The receipt first stage uses known receipt and is also fitted among complete outcome pairs. Each endpoint reports its own sample and any rejection. A missing cluster, fewer than two distinct non-tied scores or two clusters on a strict side, or an unstable local fit blocks inference for that endpoint. An unsupported primary change, offer or receipt jump gives process status 2 and retains the private diagnostic report.

Intervals use a conventional finite-sample cluster sandwich (CR1) and a t critical value with clusters minus one degrees of freedom. With substantial curvature they can under-cover from smoothing bias. Sparse scores, few independent clusters, selective retention, spillovers or other assignments at the threshold can also defeat causal interpretation. Report bandwidth sensitivity and seek suitable bias-corrected or discrete-score inference when appropriate. An outcome jump alone does not establish the effect of actual receipt. A fuzzy-RD interpretation requires a credible uptake jump, exclusion, monotonicity and inference appropriate to the strength of the first stage. [RD methods review](https://rdpackages.github.io/references/Cattaneo-Titiunik_2022_ARE.pdf)

The synthetic verification uses 1,024 observations in 16 clusters on a symmetric score grid. Its constructed change, offer and receipt jumps are 3, 1 and 0.5 respectively at all three prespecified widths. At width 0.50, 480 observations give a cluster standard error of 0.1193983 for the change, matching the independently derived fixture variance. The test also exercises reversed direction, exact ties, missing follow-up, sparse scores and insufficient clusters. All numbers in this paragraph are synthetic.
