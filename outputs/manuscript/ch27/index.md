# Chapter 27. Public Health, Epidemiology, and Health Economics Applications

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-27.1"></a>
## Equation 27.1. Eight weighted threshold shares, standard errors and logit limits

Section 27.3 · Mathematical statement.

$$
\hat p_D=\frac{\sum_i w_iD_iY_i}{\sum_iw_iD_i}.
$$

[TeX expression](equation_27_1.tex)

**In words.** p hat sub D equals the sum over i of w sub i times capital D sub i times capital Y sub i, divided by the sum over i of w sub i times capital D sub i.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-27.1"></a>
## Listing 27.1. Check the stratified cluster variance for a survey ratio

Section 27.3 · Executable listing and recorded standard output.

[Expected console output](listing_27_1_output.txt)

[Related code](../../../chapters/27/listings/listing_27_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 27.1 from the release root.

```text
Proportion 0.500
Design standard error 0.177
```

<a id="table-27.1"></a>
## Table 27.1. Systolic threshold at examination among adults with paired readings

Section 27.3 · Printed quantitative table.

[Table at publication precision](table_27_1.csv)

[prevalence.csv](../../../projects/P05/outputs/prevalence.csv) · [Related code](../../../projects/P05/run.py)

Author's weighted estimates from NHANES 2017–2018. Both rules use the same participants. Intervals use a logit transformation, Taylor standard errors and 15 design degrees of freedom (National Center for Health Statistics, 2020, Heeringa et al., 2017). The workbook replays releasable design-based aggregates. Record-level refits require the specified NHANES source inputs.

**Verification.** Cluster-differentiated weighted ratios of original exam records and stratum sample covariance times PSU count.

<a id="table-27.2"></a>
## Table 27.2. Office-based visits per eligible adult under common age and sex shares

Section 27.4 · Printed quantitative table.

[Table at publication precision](table_27_2.csv)

[coverage_descriptives.csv](../../../projects/P06/outputs/coverage_descriptives.csv) · [standardized_margins.csv](../../../projects/P06/outputs/standardized_margins.csv) · [Related code](../../../projects/P06/run.py)

Author's weighted calculations from MEPS HC-243, 2022. Direct standard errors account for the survey design and the estimated standard population. The three model columns are predictive margins (Agency for Healthcare Research and Quality, 2024). The workbook replays releasable survey-design results. Record-level refits require the MEPS HC-243 inputs.

**Verification.** Alternate model coding and independent GLM implementation and g-computation under pooled case mix.

