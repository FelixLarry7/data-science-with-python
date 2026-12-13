# Chapter 8. Exploratory Data Analysis and Publication-Quality Statistical Visualization

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-8.1"></a>
## Table 8.1. Weekly purchase distribution by cohort and location

Section 8.1 · Printed quantitative table.

[Table at publication precision](table_8_1.csv)

[Related code](../../../chapters/08/listings/listing_8_1.py)

Author’s constructed weekly purchases. Each response cell gives a count of households and their common spending amount in currency units.

**Verification.** Enumerate the individual purchases derived from stated counts.

<a id="eq-8.1"></a>
## Equation 8.1. Distribution functions and mid-sample median

Section 8.1 · Mathematical statement.

$$
\widehat F_g(t)=n_g^{-1}\sum_{i:G_i=g}\mathbf{1}(Y_i\leq t).
$$

[TeX expression](equation_8_1.tex)

**In words.** Capital F hat sub g of t equals one over n sub g times the sum, for i such that capital G sub i equals g, of the indicator that capital Y sub i is less than or equal to t.

Mathematical expression as displayed in the numbered chapter section.

<a id="fig-8.1"></a>
## Figure 8.1. Spending distributions and location-specific threshold shares

Section 8.2 · Edition SVG and analytical chart data.

![At 45 units the cumulative shares are 50% for A and 30% for B. Yet the share spending at least 60 is higher in A within each location, 90% versus 80% in Central and 40% versus 30% in Outer. The smaller samples have wider intervals.](figure_8_1.svg)

[Vector figure](figure_8_1.svg)

[figure_8_1_distributions.csv](figure_8_1_distributions.csv) · [figure_8_1_intervals.csv](figure_8_1_intervals.csv) · [Related code](../../../scripts/chart_data.py)

Author’s designed household counts. Horizontal intervals in panel B are approximate 95% Wilson intervals under independent Bernoulli sampling.

**Verification.** Decode point coordinates from SVG geometry and calibrate from printed tick labels.

<a id="list-8.1"></a>
## Listing 8.1. Reconstruct threshold shares from expenditure frequencies

Section 8.2 · Executable listing and recorded standard output.

[Expected console output](listing_8_1_output.txt)

[Related code](../../../chapters/08/listings/listing_8_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 8.1 from the release root.

```text
A 100 50 32 18 0.5
B 100 30 6 64 0.7
```

<a id="eq-8.2"></a>
## Equation 8.2. Within-location standardisation

Section 8.3 · Mathematical statement.

$$
D(w)=\sum_s w_s(\widehat p_{A,s}-\widehat p_{B,s}).
$$

[TeX expression](equation_8_2.tex)

**In words.** Capital D of w equals the sum over s of w sub s times the difference between p hat sub A comma s and p hat sub B comma s.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-8.3"></a>
## Equation 8.3. Wilson formula at all four reported strata

Section 8.4 · Mathematical statement.

$$
c=\frac{\widehat p+z^2/(2n)}{1+z^2/n},\qquad h=\frac{z}{1+z^2/n}\sqrt{\frac{\widehat p(1-\widehat p)}{n}+\frac{z^2}{4n^2}}.
$$

[TeX expression](equation_8_3.tex)

**In words.** Both expressions use denominator one plus z squared over n. For c, divide the sum of p hat and z squared over two n by that denominator. For h, divide z by that denominator and multiply by the square root of the following sum. Add p hat times the quantity one minus p hat divided by n, and z squared divided by four times n squared.

Mathematical expression as displayed in the numbered chapter section.

