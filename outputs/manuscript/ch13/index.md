# Chapter 13. Linear Regression, Matrix Estimation, and Statistical Diagnostics

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-13.1"></a>
## Equation 13.1. Population linear projection

Section 13.1 · Mathematical statement.

$$
\beta^\star=\operatorname*{arg\,min}_{b}\; \mathrm{E}\!\left[(Y-Z^\top b)^2\right]
$$

[TeX expression](equation_13_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-13.2"></a>
## Equation 13.2. Residual sum of squares

Section 13.2 · Mathematical statement.

$$
S(b)=(\mathbf y-\mathbf X b)^\top(\mathbf y-\mathbf X b)
$$

[TeX expression](equation_13_2.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-13.3"></a>
## Equation 13.3. Normal equations for least squares

Section 13.2 · Mathematical statement.

$$
\nabla_b S(b)=-2\mathbf X^\top(\mathbf y-\mathbf X b)=0
$$

[TeX expression](equation_13_3.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="table-13.1"></a>
## Table 13.1. Hand calculation for the designed fixture

Section 13.2 · Printed quantitative table.

[Table at publication precision](table_13_1.csv)

[Related code](../../../chapters/13/listings/listing_13_1.py)

Stage 1 designed fixture. Fitted values and residuals use teaching units. Leverage is dimensionless. Column totals of the residuals and leverages are 0 and 2, respectively.

**Verification.** OLS cross-products and direct hat diagonal.

<a id="eq-13.4"></a>
## Equation 13.4. Least squares by QR factorisation

Section 13.2 · Mathematical statement.

$$
\mathbf X=\mathbf Q\mathbf R,\qquad \mathbf R\hat\beta=\mathbf Q^\top\mathbf y
$$

[TeX expression](equation_13_4.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-13.1"></a>
## Listing 13.1. Solve the fixture by QR

Section 13.2 · Executable listing and recorded standard output.

[Expected console output](listing_13_1_output.txt)

[Related code](../../../chapters/13/listings/listing_13_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 13.1 from the release root.

```text
[0.4 2.4] 1.2 2
```

<a id="eq-13.5"></a>
## Equation 13.5. Classical covariance matrix

Section 13.3 · Mathematical statement.

$$
s^2=\frac{\hat e^\top\hat e}{n-p},\qquad \widehat V_{\mathrm{classical}}=s^2(\mathbf X^\top\mathbf X)^{-1}
$$

[TeX expression](equation_13_5.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-13.6"></a>
## Equation 13.6. HC3 heteroskedasticity-consistent covariance matrix

Section 13.3 · Mathematical statement.

$$
\widehat V_{\mathrm{HC3}}=A\,\operatorname{diag}\!\left[\frac{\hat e_i^2}{(1-h_i)^2}\right]A^\top
$$

[TeX expression](equation_13_6.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="table-13.2"></a>
## Table 13.2. Ordinary least squares for annual food expenditure

Section 13.3 · Printed quantitative table.

[Table at publication precision](table_13_2.csv)

[regression.csv](../../../data/processed/manuscript/regression.csv) · [Related code](../../../chapters/13/listings/listing_13_2.py)

Engel data supplied with statsmodels 0.14.6. Unweighted, n = 235, residual df = 233, R² = 0.830, residual standard error = 114.11 francs. SE denotes standard error. HC3 intervals use a two-sided t critical value of 1.970.

**Verification.** Closed-form full-sample cross-products and HC3 jackknife-residual sandwich.

<a id="list-13.2"></a>
## Listing 13.2. Reconcile the coefficient and its uncertainty

Section 13.3 · Executable listing and recorded standard output.

[Expected console output](listing_13_2_output.txt)

[Related code](../../../chapters/13/listings/listing_13_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 13.2 from the release root.

```text
[147.48  48.52] [59.96  6.64]
```

<a id="fig-13.1"></a>
## Figure 13.1. Where the spending line misses and which record can move it

Section 13.4 · Edition SVG and analytical chart data.

![Residuals are more dispersed at larger fitted values. The same high-income household sits far to the right in leverage and below the fitted line in both panels.](figure_13_1.svg)

[Vector figure](figure_13_1.svg)

[figure_13_1_diagnostics.csv](figure_13_1_diagnostics.csv) · [Related code](../../../scripts/chart_data.py)

Calculations from 235 Engel records. Each circle is one source row. A diamond identifies the largest Cook distance. Both panels use observed minus fitted expenditure in annual Belgian francs. The dashed line marks zero residual.

**Verification.** Centred bivariate covariance slope and analytical hat diagonal.

<a id="table-13.3"></a>
## Table 13.3. Residuals across the observed income distribution

Section 13.4 · Printed quantitative table.

[Table at publication precision](table_13_3.csv)

[residual_groups.csv](../../../data/processed/manuscript/residual_groups.csv) · [figure_13_1_diagnostics.csv](figure_13_1_diagnostics.csv) · [Related code](../../../scripts/chart_data.py)

Unweighted Engel records in the main model. Residuals are in annual francs. Within-group means and root mean squares divide by the number of records in that quartile.

**Verification.** Sorted-quantile membership and residual moments.

<a id="eq-13.7"></a>
## Equation 13.7. Cook’s distance

Section 13.4 · Mathematical statement.

$$
D_i=\frac{\hat e_i^2}{p\,s^2}\frac{h_i}{(1-h_i)^2}
$$

[TeX expression](equation_13_7.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-13.3"></a>
## Listing 13.3. Measure the single-record sensitivity

Section 13.4 · Executable listing and recorded standard output.

[Expected console output](listing_13_3_output.txt)

[Related code](../../../chapters/13/listings/listing_13_3.py)

Edition listing. Run python scripts/run_chapter.py --listing 13.3 from the release root.

```text
138 48.52 54.65
```

