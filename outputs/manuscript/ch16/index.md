# Chapter 16. Time-Series Analysis, Forecasting, and Model Evaluation

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-16.1"></a>
## Equation 16.1. Multi-step AR(1) forecast

Section 16.3 · Mathematical statement.

$$
\hat y_{t+h|t}=m+\phi^h(y_t-m).
$$

[TeX expression](equation_16_1.tex)

**In words.** The forecast y hat for t plus h given t equals m plus phi to the power h times the quantity y sub t minus m.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-16.2"></a>
## Equation 16.2. AR(1) forecast-error variance

Section 16.3 · Mathematical statement.

$$
\operatorname{Var}(e_{t+h}\mid\mathcal F_t)=\sigma^2\sum_{j=0}^{h-1}\phi^{2j}.
$$

[TeX expression](equation_16_2.tex)

**In words.** The variance of the error e at time t plus h given script F at time t equals sigma squared times the sum, for j from zero through h minus one, of phi to the power two j.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-16.1"></a>
## Listing 16.1. Compare forecasts at identical expanding origins

Section 16.4 · Executable listing and recorded standard output.

[Expected console output](listing_16_1_output.txt)

[Related code](../../../chapters/16/listings/listing_16_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 16.1 from the release root.

```text
1 28 [0.4464 0.4309 0.399  0.9643]
4 28 [0.6058 0.5373 0.5298 0.9286]
```

<a id="table-16.1"></a>
## Table 16.1. Historical forecast errors on 28 common quarterly origins

Section 16.4 · Printed quantitative table.

[Table at publication precision](table_16_1.csv)

[Related code](../../../chapters/16/listings/listing_16_1.py)

Original calculations from statsmodels macrodata. MAE is mean absolute error in quarter-on-quarter log-growth percentage points of US real GDP.

**Verification.** Closed-form AR recursion and covariance-ratio slope.

