# Chapter 29. Business Analytics, Customer Intelligence, and Commercial Decision-Making

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-29.1"></a>
## Equation 29.1. All 52 two-segment origin forecasts

Section 29.2 · Mathematical statement.

$$
\widehat{Y}_{t}=\sum_g N_{g,t}\frac{\sum_{j=1}^{4}Y_{g,t-j}}{\sum_{j=1}^{4}N_{g,t-j}}+\frac{1}{4}\sum_{j=1}^{4}R_{t-j}.
$$

[TeX expression](equation_29_1.tex)

**In words.** Capital Y hat sub t is the sum over groups g of N for group g at time t multiplied by a ratio. For this group, sum Y over times t minus one to t minus four and divide by the sum of N over those times. Then add one quarter of the sum of R over the same four previous times.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-29.1"></a>
## Listing 29.1. Reconcile an actual frozen customer snapshot

Section 29.2 · Executable listing and recorded standard output.

[Expected console output](listing_29_1_output.txt)

[Related code](../../../chapters/29/listings/listing_29_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 29.1 from the release root.

```text
Gross units 108703
Credit units 1865
Known-ID units outside lookback 10615
Missing-ID share 18.7%
```

<a id="table-29.1"></a>
## Table 29.1. Historical holdout accounting under an illustrative contact price

Section 29.3 · Printed quantitative table.

[Table at publication precision](table_29_1.csv)

[ch29_bank_groups.csv](../../../data/processed/manuscript/ch29_bank_groups.csv) · [Related code](../../../scripts/rebuild_ch29_sources.py)

Author's calculations on the published Portuguese campaign file (Moro et al., 2014). Contribution fixed at £20 per recorded subscription. Balances are scenarios. Use the chronological holdout of 8,238 records and contact 823. The two printed policies use the observed subscriptions among the ranked contacts and among all eligible contacts.

**Verification.** Stable SHA-256 ties on source row and chronological 80/20 split.

<a id="table-29.2"></a>
## Table 29.2. Weekly UK merchandise forecast errors by origin and method

Section 29.4 · Printed quantitative table.

[Table at publication precision](table_29_2.csv)

[ch29_forecast_scores.csv](../../../data/processed/manuscript/ch29_forecast_scores.csv) · [Related code](../../../scripts/rebuild_ch29_sources.py)

Author's time-ordered calculations for complete UK merchandise weeks, using both sheets (Chen, 2012). Fourth-week entries refer to a single target week. Chen, D., UCI Online Retail II (CC BY 4.0). Original selection, weekly aggregation and forecast scoring by Felix Larry Essilfie.

**Verification.** Recompute weekly totals and frozen RFM rates from transaction nodes.

<a id="fig-29.1"></a>
## Figure 29.1. Demand forecast error by target week

Section 29.4 · Edition SVG and analytical chart data.

![For the first week, mean absolute errors in units are 16,966 using last year, 20,468 using last week and 20,927 using frozen segments. For the fourth week, last year again gives the smaller error, 17,272 versus 24,687.](figure_29_1.svg)

[Vector figure](figure_29_1.svg)

[figure_29_1_forecast.csv](figure_29_1_forecast.csv) · [Related code](../../../scripts/chart_data.py)

Author's calculations from UCI Online Retail II (Chen, 2012). Data by D. Chen via UCI, CC BY 4.0. The author selected UK transactions and calculated weekly forecast errors.

**Verification.** Map each stored score to its plotted value using horizontal tick calibration.

<a id="list-29.2"></a>
## Listing 29.2. Bootstrap retention conditional on two retail snapshots

Section 29.4 · Executable listing and recorded standard output.

[Expected console output](listing_29_2_output.txt)

[Related code](../../../chapters/29/listings/listing_29_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 29.2 from the release root.

```text
Jaccard 0.342
Percentile interval 0.315 0.368
```

