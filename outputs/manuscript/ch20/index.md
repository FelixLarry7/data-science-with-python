# Chapter 20. Decision Trees, Random Forests, Gradient Boosting, and Ensemble Learning

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-20.1"></a>
## Equation 20.1. Reduction in squared error from a split

Section 20.1 · Mathematical statement.

$$
\Delta=\frac{n_L n_R}{n_L+n_R}(\bar y_L-\bar y_R)^2.
$$

[TeX expression](equation_20_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-20.2"></a>
## Equation 20.2. Variance of an average of correlated trees

Section 20.2 · Mathematical statement.

$$
\operatorname{Var}(\bar T)=\sigma^2\left\{\rho+(1-\rho)/B\right\}.
$$

[TeX expression](equation_20_2.tex)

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

Mathematical expression as displayed in the numbered chapter section.

<a id="fig-20.1"></a>
## Figure 20.1. A shrunken first update to a constant prediction

Section 20.3 · Edition SVG and analytical chart data.

![Six responses lie around an initial level of 5. An updated stump takes values 3.875 and 7.25 on opposite sides of 3.5.](figure_20_1.svg)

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

