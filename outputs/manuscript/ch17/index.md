# Chapter 17. Statistical Learning Theory and the Machine-Learning Workflow

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-17.1"></a>
## Equation 17.1. Conditional risk of a fitted predictor

Section 17.1 · Mathematical statement.

$$
R(\hat f_D)=E_{X,Y}\{L[Y,\hat f_D(X)]\mid D\}.
$$

[TeX expression](equation_17_1.tex)

**In words.** Capital R of f hat sub D is the conditional expectation over X and Y given D of the loss L with arguments Y and f hat sub D evaluated at X.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-17.1"></a>
## Listing 17.1. Compare the baseline and fitted predictions on identical records

Section 17.2 · Executable listing and recorded standard output.

[Expected console output](listing_17_1_output.txt)

[Related code](../../../chapters/17/listings/listing_17_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 17.1 from the release root.

```text
1 89 21.91
2 89 21.95
3 88 20.9
4 88 14.55
5 88 22.33
Pooled MAE [65.07 44.73]
```

<a id="table-17.1"></a>
## Table 17.1. Mean absolute error on held-out diabetes research records

Section 17.2 · Printed quantitative table.

[Table at publication precision](table_17_1.csv)

[Related code](../../../chapters/17/listings/listing_17_1.py)

Original calculation for the published one-year quantitative outcome, in source measurement units. Each pooled result counts every research record once.

**Verification.** Direct original-unit least squares.

<a id="eq-17.2"></a>
## Equation 17.2. Bias–variance decomposition of squared loss

Section 17.3 · Mathematical statement.

$$
E[(Y-\hat f_D(x))^2\mid x]=\sigma^2(x)+\{E_D[\hat f_D(x)]-f(x)\}^2+\operatorname{Var}_D[\hat f_D(x)].
$$

[TeX expression](equation_17_2.tex)

**In words.** Given x, the expected squared difference between Y and f hat sub D of x equals the sum of three terms. The first is sigma squared of x. The second is the square of the difference between the expectation over D of f hat sub D of x and f of x. The third is the variance over D of f hat sub D of x.

Mathematical expression as displayed in the numbered chapter section.

