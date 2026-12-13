# Chapter 11. Hypothesis Testing, Effect Sizes, Statistical Power, and Multiple Comparisons

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-11.1"></a>
## Equation 11.1. Finite-population average causal effect

Section 11.1 · Mathematical statement.

$$
\tau=\frac{1}{6}\sum_{i=1}^{6}\{Y_i(1)-Y_i(0)\}.
$$

[TeX expression](equation_11_1.tex)

**In words.** Tau equals one sixth of the sum over i from one to six of capital Y sub i at one minus capital Y sub i at zero.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-11.1"></a>
## Listing 11.1. Enumerate a randomisation distribution without rounding ties

Section 11.2 · Executable listing and recorded standard output.

[Expected console output](listing_11_1_output.txt)

[Related code](../../../chapters/11/listings/listing_11_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 11.1 from the release root.

```text
Difference 8.667, p 0.100, upper 0.050
```

<a id="fig-11.1"></a>
## Figure 11.1. Exact reference distribution for assigning three of six offices

Section 11.2 · Edition SVG and analytical chart data.

![The distribution of mean differences for 20 assignments is symmetric about zero. Diamonds mark one allocation at minus 8.67 points and one at plus 8.67. Together they have probability 0.10.](figure_11_1.svg)

[Vector figure](figure_11_1.svg)

[figure_11_1_randomisation.csv](figure_11_1_randomisation.csv) · [Related code](../../../scripts/chart_data.py)

Author’s enumeration under the sharp null. Diamonds mark the extreme assignments.

**Verification.** Decode point coordinates from SVG geometry and calibrate from printed tick labels.

<a id="eq-11.2"></a>
## Equation 11.2. Two-sided power and threshold n

Section 11.3 · Mathematical statement.

$$
\operatorname{Power}(\Delta)=\Phi(-z-\lambda)+1-\Phi(z-\lambda).
$$

[TeX expression](equation_11_2.tex)

**In words.** Power at capital delta equals capital phi evaluated at minus z minus lambda, plus one, minus capital phi evaluated at z minus lambda.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-11.1"></a>
## Table 11.1. Two-sided known-variance power for a five-point benefit

Section 11.3 · Printed quantitative table.

[Table at publication precision](table_11_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Author’s normal-model calculations with common standard deviation ten points and two-sided significance level 0.05.

**Verification.** Numerical normal integration across both rejection regions.

