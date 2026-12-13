# Chapter 26. Data Science Applications in Finance, Banking, and Investment Analysis

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-26.1"></a>
## Table 26.1. Reliability of the recalibrated borrower score

Section 26.2 · Printed quantitative table.

[Table at publication precision](table_26_1.csv)

[scenario_calibration.csv](../../../projects/P03/outputs/scenario_calibration.csv) · [Related code](../../../projects/P03/run.py)

Author's held-out calculations from the corrected South German Credit data. Each group contains 40 historical credits (South German Credit, 2019). Select target_prior = 0.30. Use rank_fifth, raw_n, mean_prediction and weighted_event_rate.

**Verification.** Generate test logits, then stable-sort and count held-out outcomes.

<a id="eq-26.1"></a>
## Equation 26.1. Prior transport and minimum-loss threshold

Section 26.2 · Mathematical statement.

$$
\frac{p_{t}}{1-p_{t}}=\frac{q}{1-q}\frac{\pi/(1-\pi)}{0.30/0.70}.
$$

[TeX expression](equation_26_1.tex)

**In words.** The odds p sub t over the quantity one minus p sub t equal the product of two ratios. The first is q over the quantity one minus q. For the second, divide pi over the quantity one minus pi by the ratio of zero point three zero to zero point seven zero.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-26.1"></a>
## Listing 26.1. Transport a probability and calculate an illustrative flag threshold

Section 26.2 · Executable listing and recorded standard output.

[Expected console output](listing_26_1_output.txt)

[Related code](../../../chapters/26/listings/listing_26_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 26.1 from the release root.

```text
0.05 0.109 False
0.10 0.206 True
0.30 0.500 True
```

<a id="table-26.2"></a>
## Table 26.2. Historical test decisions under three hypothetical bad-credit prevalences

Section 26.4 · Printed quantitative table.

[Table at publication precision](table_26_2.csv)

[cost_grid.csv](../../../projects/P03/outputs/cost_grid.csv) · [Related code](../../../projects/P03/run.py)

Author's calculations from the historical test set under prior shift and the specified error costs. Costs are arbitrary units per target credit (South German Credit, 2019). Select missed_event_cost = 4 and false_alert_cost = 1 at the three printed target priors. The count is historical and the cost is target-population weighted.

**Verification.** Use class-conditional error rates to form target expected loss and count flags only on historical test file.

