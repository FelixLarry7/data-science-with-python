# Chapter 14. Generalized Linear Models, Classification Inference, and Count Data

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-14.1"></a>
## Equation 14.1. Generalised linear model with an offset

Section 14.1 · Mathematical statement.

$$
g(\mu_i)=\mathbf{x}_i^\top\boldsymbol{\beta}+o_i.
$$

[TeX expression](equation_14_1.tex)

**In words.** g of mu sub i equals vector x sub i transposed times vector beta, plus o sub i.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-14.2"></a>
## Equation 14.2. Logistic score and information matrix

Section 14.2 · Mathematical statement.

$$
\mathbf{U}(\boldsymbol{\beta})=\mathbf{X}^\top(\mathbf{B}-\mathbf{p}),\qquad \mathbf{I}(\boldsymbol{\beta})=\mathbf{X}^\top\mathbf{W}\mathbf{X},\quad W_{ii}=p_i(1-p_i).
$$

[TeX expression](equation_14_2.tex)

**In words.** Vector U of beta equals X transposed times the difference between vectors B and p. Matrix I of beta equals X transposed times W times X. Entry i comma i of W equals p sub i times the quantity one minus p sub i.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-14.1"></a>
## Listing 14.1. Fit four response specifications to identical historical records

Section 14.2 · Executable listing and recorded standard output.

[Expected console output](listing_14_1_output.txt)

[Related code](../../../chapters/14/listings/listing_14_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 14.1 from the release root.

```text
Logit True -0.3671
Probit True -0.2241
Log True -0.1919
Log True -0.1919
```

<a id="table-14.1"></a>
## Table 14.1. Any use and visit frequency by plan indicator

Section 14.2 · Printed quantitative table.

[Table at publication precision](table_14_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Original calculations from the statsmodels RAND extract. Any visit is a record proportion. Mean visits is a count per included record.

**Verification.** Independent grouped sufficient statistics.

<a id="eq-14.3"></a>
## Equation 14.3. Marginal effect of a continuous logistic covariate

Section 14.3 · Mathematical statement.

$$
\frac{\partial p_i}{\partial x_{ij}}=\beta_j p_i(1-p_i).
$$

[TeX expression](equation_14_3.tex)

**In words.** The partial derivative of p sub i with respect to x sub i j equals beta sub j times p sub i times the quantity one minus p sub i.

Mathematical expression as displayed in the numbered chapter section.

