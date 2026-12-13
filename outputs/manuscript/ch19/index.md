# Chapter 19. Regularized Regression, Model Selection, and Hyperparameter Optimization

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-19.1"></a>
## Equation 19.1. Elastic net objective

Section 19.1 · Mathematical statement.

$$
\frac{1}{2n}\sum_{i=1}^n(y_i-b_0-\mathbf{x}_i^\top \mathbf{b})^2+\lambda\left\{\rho\sum_j|b_j|+\frac{1-\rho}{2}\sum_j b_j^2\right\}.
$$

[TeX expression](equation_19_1.tex)

**In words.** One over two n times the sum from i equals one to n of a squared residual. The residual is y sub i minus b sub zero minus the inner product of vectors x sub i and b. Add lambda times the following penalty. Take rho times the sum over j of the absolute values of b sub j, plus half the quantity one minus rho times the sum over j of b sub j squared.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-19.1"></a>
## Listing 19.1. Tune both penalty families inside common outer folds

Section 19.2 · Executable listing and recorded standard output.

[Expected console output](listing_19_1_output.txt)

[Related code](../../../chapters/19/listings/listing_19_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 19.1 from the release root.

```text
1 ridge 30 45.78 43.27
1 lasso 0.5 45.84 43.07
2 ridge 1 43.57 48.22
2 lasso 0.5 43.59 48.53
3 ridge 1 45.83 43.3
3 lasso 2 45.87 43.13
4 ridge 1 44.96 41.84
4 lasso 0.5 44.72 41.98
```

<a id="table-19.1"></a>
## Table 19.1. Individually tuned learners on the same assessment records

Section 19.2 · Printed quantitative table.

[Table at publication precision](table_19_1.csv)

[Related code](../../../chapters/19/listings/listing_19_1.py)

Original calculation on held-out diabetes research records. Mean absolute errors refer to the source outcome scale. The last column uses inner losses only.

**Verification.** Independent coordinate descent for lasso and linear system for ridge.

<a id="eq-19.2"></a>
## Equation 19.2. Ridge normal equations

Section 19.3 · Mathematical statement.

$$
(\mathbf{X}^\top \mathbf{X}+\alpha \mathbf{I})\widehat{\mathbf{b}}=\mathbf{X}^\top \mathbf{y}.
$$

[TeX expression](equation_19_2.tex)

**In words.** The matrix formed by adding alpha times the identity to X transposed times X, multiplied by vector b hat, equals X transposed times vector y.

Mathematical expression as displayed in the numbered chapter section.

