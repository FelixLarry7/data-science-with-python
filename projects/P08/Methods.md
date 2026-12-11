# Monitoring the 30-day household food-runout item in Nigeria

The decision product is `outputs/monitoring_brief.md`. The NLPS results describe actual telephone-file margins. The urban/rural and headship comparison comes from the separate NBS face-to-face General Household Survey, Wave 5. The constructed eligible-missing scenarios are teaching calculations.

## Measurement and observed sample

In each published questionnaire the household is asked whether it ran out of food during the preceding 30 days because money or other resources were insufficient. Round 6 uses a common 30-day introduction. Round 13 repeats the reference period and asks about frequency after an affirmative response. Coding Q6a as the event would condition on having already said yes. The household wording of Q6 in the two instruments is comparable. Who supplied a response is a separate question.

The telephone rounds used different field windows in 2022 and 2024. Round 6 has 2,799 attempted, 2,495 contacted and 2,461 complete. Yet 2,466 item answers are determinate. Round 13 has 2,714 attempted, 2,491 contacted and 2,475 complete, with 1,285 determinate item answers. The selection flag's 1,196 affirmative, 1,286 negative and 232 missing records reconcile to the same 2,714. The flag and item margins cannot identify a common eligible denominator. The apparent proximity between 1,285 answers and 1,286 negative flags cannot establish reverse coding. The targeted audit below is designed to check that possible explanation against actual records and field instructions.

The companion `unweighted_file_diagnostics.csv` asks what the share across *all attempt records* could be if each missing answer took either binary value. Structural skips and noncontact make those extreme envelopes unsuitable for estimating eligible-household prevalence. Eligible-weight bounds require W_yes, W_no and W_missing for the same verified household population. The two-domain demonstration shows that computation on invented weights. Sampling uncertainty is additional.

The public sector dictionaries yield a direct, partially identified subgroup result in `nlps_sector_identification_ranges.csv`. For a sector of size S and other-sector size B, the smallest feasible yes count is max(0, Y−B), and the largest accompanying no count is min(N, S−y). The largest feasible yes count is min(Y,S) and the smallest accompanying no count is max(0,N−B). Each extreme allocates the remaining rows to system-missing and preserves both margins. The two resulting ratios bound the file's share of yes among determinate sector records without estimating telephone coverage. Round 6 rural has a 10.84–92.70% range. `data/nlps_sector_totals.csv` records the two official sector margins used for each round.

## Reproduction and authorised-input mode

Run `python projects/P08/run.py` from the casebook root, or use this script's absolute path from another directory. The default standard-library run produces the brief, unweighted diagnostics, constructed sensitivity and summary. `data/round_margins.csv` contains selected counts and interview dates from the official Phase 2 v10 catalogue and item dictionaries. `data/published_subgroups.csv` contains five cells from the NBS Wave 5 face-to-face report, Appendix Table 4.12. No uncertainty interval accompanies those published cells. `data/teaching_bounds.csv` is entirely constructed.

For provider-authorised records:

```sh
python projects/P08/run.py --raw-dir /private/nlps --out-dir /private/P08_results
```

Use exactly one copy each of the original `p2r6_sect_a_2_5_6_8_11b_12.dta` and `p2r13_sect_a_2_5g_8_11c_12.dta`. The code validates unique household keys and tabulates selection × interview outcome × item × sector. In the audit CSV, −998 means that no Round 6 flag is defined for this task and −999 means source missing. Coverage of positive cross-section and panel weights is reported separately. The script counts distinct keys present in both rounds and common determinate records. It does not apply the Round 13 continuously interviewed panel weight to an arbitrary pair. The audit numbers may contain small cells and must remain in the private output directory until disclosure review.

After reconciling eligibility, assignment probability, design frame and item weight:

```sh
python projects/P08/run.py --raw-dir /private/nlps --domain-dir /private/verified_scope --out-dir /private/P08_weighted
```

The verified directory contains `eligibility_weights.csv` with exactly one row per official round and household key. Fields are `round` (6 or 13), `hhid`, `eligible` (0 or 1), `analysis_weight` (positive finite base/analysis weight for *every* eligible unit, including item nonrespondents), and `frame_psu` (1 for a record representing the survey-design frame used to retain all relevant PSUs, otherwise 0). Input is checked against all original records. The fieldwork documentation or custodian must support the flag/weight interpretation: setting eligibility equal to “item answered” suppresses all eligible missingness by construction. Verify whether the round weights already include module selection; double-adjusting would change the estimand.

Also supply `domain_notes.json`, a JSON object with six nonempty descriptions named `eligibility_rule`, `r13_flag_resolution`, `item_selection_probability`, `analysis_weight_construction`, `design_frame_definition`, and `data_release`. These record the assumptions for a local authorized run rather than creating authority to use or distribute the files. There is deliberately no empirical eligibility overlay in the public case package.

The resulting private table gives round-specific and sector-specific proportions among determinate respondents, eligible worst-case bounds, standard errors and degrees of freedom. The conditional respondent-ratio interval uses strata and PSU totals under a with-replacement linearisation, retains design PSUs with zero domain contribution, and uses a t interval clipped to the probability scale. Singleton design strata are flagged. With few clusters or extreme ratios the normal approximation may be inadequate. The output is a set of cross-sectional estimates; evaluating covariance between rounds requires a common design and a paired or overlapping-sample estimator. An internationally comparable food-insecurity prevalence requires its own validated item system.

## Sources

- NBS and World Bank. National Longitudinal Phone Survey 2021–2024, Phase 2, reference NGA_2021-2024_NLPS_v10_M. Survey dates, response and weighting. https://microdata.worldbank.org/catalog/4444
- Official household file access, with login. https://microdata.worldbank.org/catalog/4444/get-microdata
- Round 6 questionnaire. https://microdata.worldbank.org/catalog/4444/download/62493
- Round 13 questionnaire. https://microdata.worldbank.org/catalog/4444/download/213891
- Round 6, Q6. https://microdata.worldbank.org/catalog/4444/variable/F28/V1268?name=s8q6
- Round 13, Q6. https://microdata.worldbank.org/catalog/4444/variable/F71/V3234?name=s8q6
- Round 13, food-module selection. https://microdata.worldbank.org/catalog/4444/variable/F71/V3228?name=select_s8
- Independent subgroup benchmark, GHS–Panel Wave 5, Appendix Table 4.12, 2023/24. https://www.nigerianstat.gov.ng/pdfuploads/GHS-Panel%20Wave%205%20-%20Survey%20Report.pdf
- World Bank's harmonised COVID-era Nigeria household dataset is an earlier instrument. Its accessible description does not provide the joint Phase 2 Round 6 and 13 cohort or its module weights. https://datacatalog.worldbank.org/search/dataset/0049303/nigeria-covid-19-national-longitudinal-phone-survey-2020-world-bank-lsms-harmonized-dataset

The release contains original calculations and selected, attributed aggregate facts. The questionnaires, underlying household records and licensed data extracts are excluded.
