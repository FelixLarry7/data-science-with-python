# Chapter 28. Agricultural Economics, Food Security, and Rural Development Applications

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-28.1"></a>
## Equation 28.1. Weighted mean individual yield by group versus pooled per hectare

Section 28.3 · Mathematical statement.

$$
\hat\mu_g=\frac{\sum_{i:G_i=g}w_i Q_i/A_i}{\sum_{i:G_i=g}w_i}.
$$

[TeX expression](equation_28_1.tex)

**In words.** Mu hat sub g equals the weighted mean of capital Q sub i divided by capital A sub i. Sum w sub i times this ratio and divide by the sum of w sub i. Both sums include only i with capital G sub i equal to g.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-28.1"></a>
## Table 28.1. Paired maize plots with two area conventions

Section 28.3 · Printed quantitative table.

[Table at publication precision](table_28_1.csv)

[Related code](../../../chapters/28/listings/listing_28_1.py)

Original paired teaching records. All measured areas and all comparator reported areas equal one hectare.

**Verification.** Direct comparison to matched-field teaching fixture.

<a id="list-28.1"></a>
## Listing 28.1. Paired yield differences by area measurement

Section 28.3 · Executable listing and recorded standard output.

[Expected console output](listing_28_1_output.txt)

[Related code](../../../chapters/28/listings/listing_28_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 28.1 from the release root.

```text
Difference 225.00; SE 175.00
Difference 66.67; SE 57.74
```

<a id="table-28.2"></a>
## Table 28.2. Food-runout item counts in two Nigerian phone-survey files

Section 28.4 · Printed quantitative table.

[Table at publication precision](table_28_2.csv)

[unweighted_file_diagnostics.csv](../../../projects/P08/outputs/unweighted_file_diagnostics.csv) · [Related code](../../../projects/P08/run.py)

Published unweighted file frequencies for item s8q6. The two margins do not identify matched transitions (National Bureau of Statistics, 2024a, 2024b). Published item counts in two survey files. Each count refers to its own round without weighting or panel linkage.

**Verification.** Match item s8q6 official dictionaries and reproduced data rows.

<a id="eq-28.2"></a>
## Equation 28.2. Sharp eligible weighted missing-outcome envelope by subclass

Section 28.4 · Mathematical statement.

$$
\frac{W_Y}{W_Y+W_N+W_M}\ \leq\ p\ \leq\ \frac{W_Y+W_M}{W_Y+W_N+W_M}.
$$

[TeX expression](equation_28_2.tex)

**In words.** p is bounded below by W sub Y over a common denominator and above by the sum of W sub Y and W sub M over that denominator. Both bounds are inclusive. The denominator is the sum of W sub Y, W sub N and W sub M.

Mathematical expression as displayed in the numbered chapter section.

