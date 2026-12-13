# Chapter 21. Classification, Imbalanced Data, Probability Calibration, and Decision Thresholds

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-21.1"></a>
## Table 21.1. A portfolio with three declared score bands

Section 21.1 · Printed quantitative table.

[Table at publication precision](table_21_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Original teaching counts over a common outcome window. The proportions agree with reported risks by construction.

**Verification.** Divide event counts by band denominators.

<a id="eq-21.1"></a>
## Equation 21.1. Binary logarithmic loss

Section 21.2 · Mathematical statement.

$$
L=-\frac1n\sum_{i=1}^{n}\{y_i\log p_i+(1-y_i)\log(1-p_i)\}.
$$

[TeX expression](equation_21_1.tex)

**In words.** Capital L equals minus one over n times a sum over i from one to n. Each summand is y sub i times the log of p sub i, plus the quantity one minus y sub i times the log of the quantity one minus p sub i.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-21.1"></a>
## Listing 21.1. Fit a sigmoid using out-of-fold development scores

Section 21.2 · Executable listing and recorded standard output.

[Expected console output](listing_21_1_output.txt)

[Related code](../../../chapters/21/listings/listing_21_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 21.1 from the release root.

```text
0.0503 0.2092
0.0505 0.2226
```

<a id="eq-21.2"></a>
## Equation 21.2. Cost-sensitive probability threshold

Section 21.3 · Mathematical statement.

$$
p\geq t^\star=\frac{C_{\mathrm{FP}}}{C_{\mathrm{FP}}+C_{\mathrm{FN}}}.
$$

[TeX expression](equation_21_2.tex)

**In words.** p is greater than or equal to t star. The threshold t star is the false positive cost divided by the sum of the false positive and false negative costs.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-21.3"></a>
## Equation 21.3. Positive predictive value at a target prevalence

Section 21.4 · Mathematical statement.

$$
\mathrm{PPV}=\frac{\pi\,\mathrm{TPR}}{\pi\,\mathrm{TPR}+(1-\pi)\,\mathrm{FPR}}.
$$

[TeX expression](equation_21_3.tex)

**In words.** Positive predictive value equals pi times the true positive rate divided by the sum of two terms. These terms are pi times the true positive rate and the quantity one minus pi times the false positive rate.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-21.4"></a>
## Equation 21.4. Prior-odds adjustment across populations

Section 21.5 · Mathematical statement.

$$
\frac{p_t}{1-p_t}=\frac{p_s}{1-p_s}\frac{\pi_t/(1-\pi_t)}{\pi_s/(1-\pi_s)}.
$$

[TeX expression](equation_21_4.tex)

**In words.** p sub t divided by one minus p sub t equals p sub s divided by one minus p sub s, multiplied by a ratio of odds. Divide the odds based on pi sub t by the odds based on pi sub s.

Mathematical expression as displayed in the numbered chapter section.

<a id="fig-21.1"></a>
## Figure 21.1. Decision curves for the three-band portfolio

Section 21.5 · Edition SVG and analytical chart data.

![Net benefit for the score policy matches review of all records up to a 2% threshold. It stays positive until the threshold reaches 25%, then matches the zero benefit of reviewing none.](figure_21_1.svg)

[Vector figure](figure_21_1.svg)

[figure_21_1_benefit.csv](figure_21_1_benefit.csv) · [Related code](../../../scripts/chart_data.py)

Original calculation from Table 21.1, net benefit in true-positive equivalents per evaluated record. The CSV samples the analytical curves on a regularly spaced grid. Decisions at a boundary use score ≥ threshold.

**Verification.** Per-threshold event/non-event counts and decision odds.

