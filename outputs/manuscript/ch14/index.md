# Chapter 14. Generalized Linear Models, Classification Inference, and Count Data

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-14.1"></a>
## Equation 14.1. Generalised linear model with an offset

Section 14.1 · Mathematical statement.

$$
g(\mu_i)=x_i^\top\beta+o_i.
$$

[TeX expression](equation_14_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-14.2"></a>
## Equation 14.2. Logistic score and information matrix

Section 14.2 · Mathematical statement.

$$
U(\beta)=X^\top(B-p),\qquad I(\beta)=X^\top W X,\quad W_{ii}=p_i(1-p_i).
$$

[TeX expression](equation_14_2.tex)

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

Mathematical expression as displayed in the numbered chapter section.

