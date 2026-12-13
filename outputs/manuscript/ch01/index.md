# Chapter 1. Introduction to Data Science, Statistical Reasoning, and the Python Research Ecosystem

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-1.1"></a>
## Equation 1.1. Underlying year-on-year rates

Section 1.2 · Mathematical statement.

$$
g_t=100\left(\frac{Y_t}{Y_{t-1}}-1\right).
$$

[TeX expression](equation_1_1.tex)

**In words.** g sub t equals 100 times the difference between a ratio and one. The ratio is capital Y at time t divided by capital Y at time t minus one.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-1.2"></a>
## Equation 1.2. Four-year constant equivalent and final index

Section 1.2 · Mathematical statement.

$$
g_* = 100\left[\left\{\prod_{t=1}^{T}(1+g_t/100)\right\}^{1/T}-1\right].
$$

[TeX expression](equation_1_2.tex)

**In words.** g sub star equals 100 times the following difference. Form the product, for t from one to capital T, of one plus g sub t divided by 100. Raise the product to the power one over capital T, then subtract one.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-1.1"></a>
## Table 1.1. Sensitivity of the four-year description

Section 1.3 · Printed quantitative table.

[Table at publication precision](table_1_1.csv)

[Related code](../../../chapters/01/listings/listing_1_1.py)

Author's arithmetic on rounded historical rates. Second and third rows are teaching sensitivities (World Bank, 2024).

**Verification.** Exact decimal inputs and independently change or omit one rate.

<a id="list-1.1"></a>
## Listing 1.1. Rebuild and challenge the Ghana growth summary

Section 1.4 · Executable listing and recorded standard output.

[Expected console output](listing_1_1_output.txt)

[Related code](../../../chapters/01/listings/listing_1_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 1.1 from the release root.

```text
Mean: 3.975 percent
Equivalent: 3.951 percent
Shift: 1.125 points
```

