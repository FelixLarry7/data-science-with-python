# Chapter 20. Decision Trees, Random Forests, Gradient Boosting, and Ensemble Learning

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-20.1"></a>
## Equation 20.1. Reduction in squared error from a split

Section 20.1 · Mathematical statement.

$$
\Delta=\frac{n_L n_R}{n_L+n_R}(\bar y_L-\bar y_R)^2.
$$

[TeX expression](equation_20_1.tex)

**In words.** Capital delta equals the product of n sub L and n sub R divided by their sum, multiplied by the square of the difference between y bar sub L and y bar sub R.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-20.2"></a>
## Equation 20.2. Variance of an average of correlated trees

Section 20.2 · Mathematical statement.

$$
\operatorname{Var}(\bar T)=\sigma^2\left\{\rho+(1-\rho)/B\right\}.
$$

[TeX expression](equation_20_2.tex)

**In words.** The variance of capital T bar equals sigma squared times the sum of rho and the quantity one minus rho divided by capital B.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-20.1"></a>
## Listing 20.1. Compare five predictors on identical held-out rows

Section 20.2 · Executable listing and recorded standard output.

[Expected console output](listing_20_1_output.txt)

[Related code](../../../chapters/20/listings/listing_20_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 20.1 from the release root.

```text
45.36
49.75
45.80
45.62
46.82
```

<a id="eq-20.3"></a>
## Equation 20.3. Additive boosting update

Section 20.3 · Mathematical statement.

$$
F_m(x)=F_{m-1}(x)+\nu h_m(x).
$$

[TeX expression](equation_20_3.tex)

**In words.** Evaluate capital F at stage m and input x by adding nu times h sub m of x to capital F at stage m minus one and the same input x.

Mathematical expression as displayed in the numbered chapter section.

<a id="fig-20.1"></a>
## Figure 20.1. A shrunken first update to a constant prediction

Section 20.3 · Edition SVG and analytical chart data.

![For predictor values zero through five the observed responses are 1, 1, 4, 5, 9 and 10. The first half-step replaces the initial prediction of 5 with 3.875 below the split at 3.5 and 7.25 above it.](figure_20_1.svg)

[Vector figure](figure_20_1.svg)

[figure_20_1_boosting.csv](figure_20_1_boosting.csv) · [Related code](../../../scripts/chart_data.py)

Original six-observation regression example, response units.

**Verification.** Six fixture outcomes.

<a id="table-20.1"></a>
## Table 20.1. Held-out error on the diabetes research benchmark

Section 20.4 · Printed quantitative table.

[Table at publication precision](table_20_1.csv)

[Related code](../../../chapters/20/listings/listing_20_1.py)

Computed from 111 common holdout observations in Listing 20.1. Errors are progression-score units. Standard errors condition on the fitted models and split.

**Verification.** Paired record-level losses versus independent ridge.

