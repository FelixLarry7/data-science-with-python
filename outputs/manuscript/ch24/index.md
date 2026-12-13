# Chapter 24. Explainable AI, Algorithmic Fairness, Model Reliability, and Responsible Machine Learning

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="list-24.1"></a>
## Listing 24.1. Permutation loss and partial dependence with duplicate predictors

Section 24.2 · Executable listing and recorded standard output.

[Expected console output](listing_24_1_output.txt)

[Related code](../../../chapters/24/listings/listing_24_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 24.1 from the release root.

```text
MSE 0.0 0.25 1.0
0 0.25 0.50
1 0.75 0.50
```

<a id="eq-24.1"></a>
## Equation 24.1. Partial dependence

Section 24.2 · Mathematical statement.

$$
\mathrm{PD}_j(t)=\frac{1}{n}\sum_{i=1}^{n}f(t,\mathbf{x}_{i,-j}).
$$

[TeX expression](equation_24_1.tex)

**In words.** Partial dependence sub j at t equals one over n times the sum for i from one to n of f evaluated at t and the components of vector x sub i excluding component j.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-24.1"></a>
## Table 24.1. Outcome-verified registry decisions in two catchment groups

Section 24.3 · Printed quantitative table.

[Table at publication precision](table_24_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Original teaching data. Counts refer to records at one threshold. An independently verified discrepancy is the positive outcome.

**Verification.** Sum four mutually exclusive cells per group.

<a id="eq-24.2"></a>
## Equation 24.2. Standard error of a difference in sensitivities

Section 24.3 · Mathematical statement.

$$
\mathrm{SE}(\hat s_A-\hat s_B)=\sqrt{\frac{0.70(0.30)}{80}+\frac{0.50(0.50)}{40}}.
$$

[TeX expression](equation_24_2.tex)

**In words.** The standard error of the difference between s hat sub A and s hat sub B is the square root of a sum. Add zero point seven zero times zero point three zero over eighty and zero point five zero times zero point five zero over forty.

Mathematical expression as displayed in the numbered chapter section.

<a id="fig-24.1"></a>
## Figure 24.1. Sensitivity under a specified missing-feed fallback

Section 24.4 · Edition SVG and analytical chart data.

![Both true-positive rates fall linearly as the feed fails more often. A falls from 0.70 to 0.63 at a 10% outage rate. B falls from 0.50 to 0.30 at a 40% outage rate.](figure_24_1.svg)

[Vector figure](figure_24_1.svg)

[figure_24_1_outage.csv](figure_24_1_outage.csv) · [Related code](../../../scripts/chart_data.py)

Original analytical calculations from Table 24.1 under the stated outage mechanism.

**Verification.** Recalculate at each retained SVG x-coordinate.

