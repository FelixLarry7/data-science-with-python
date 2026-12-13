# Chapter 7. Data Cleaning, Missingness, Measurement Error, and Quality Assurance

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-7.1"></a>
## Equation 7.1. Conditional independence defining MAR

Section 7.1 · Mathematical statement.

$$
P(R_i=1\mid Y_i,X_i)=P(R_i=1\mid X_i).
$$

[TeX expression](equation_7_1.tex)

**In words.** The probability that capital R sub i equals one given capital Y sub i and capital X sub i equals the probability that capital R sub i equals one given only capital X sub i.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-7.2"></a>
## Equation 7.2. Within-residence completion sensitivity

Section 7.3 · Mathematical statement.

$$
\widehat\mu(\delta)=\frac{1}{N}\sum_g \left(n_g\bar y_{g,\mathrm{obs}}+m_g\delta_g\right).
$$

[TeX expression](equation_7_2.tex)

**In words.** Mu hat of delta equals one over capital N times the sum over g of two terms. The first is n sub g times the observed y bar for group g. The second is m sub g times delta sub g.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-7.1"></a>
## Table 7.1. Consequences of explicit completion assumptions

Section 7.3 · Printed quantitative table.

[Table at publication precision](table_7_1.csv)

[Related code](../../../chapters/07/listings/listing_7_1.py)

Author’s twelve-household teaching roster. Amounts are currency units per household per week. The first row averages eight respondents.

**Verification.** Fill every missing row in the finite roster.

<a id="fig-7.1"></a>
## Figure 7.1. How a rural nonresponse departure moves the roster mean

Section 7.3 · Edition SVG and analytical chart data.

![With urban spending held fixed, the weekly household mean rises from 60 to 67.5 to 75 currency units as the rural departure rises from minus 30 to zero to plus 30. The line crosses the decision boundary at minus 30.](figure_7_1.svg)

[Vector figure](figure_7_1.svg)

[figure_7_1_sensitivity.csv](figure_7_1_sensitivity.csv) · [Related code](../../../scripts/chart_data.py)

Author’s sensitivity analysis using twelve designed household records; the urban departure is fixed at zero.

**Verification.** Decode point coordinates from SVG geometry and calibrate from printed tick labels.

<a id="list-7.1"></a>
## Listing 7.1. Recover the target mean under an explicit departure

Section 7.4 · Executable listing and recorded standard output.

[Expected console output](listing_7_1_output.txt)

[Related code](../../../chapters/07/listings/listing_7_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 7.1 from the release root.

```text
67.5 60.0
```

<a id="eq-7.3"></a>
## Equation 7.3. Pooled multiple-imputation variance

Section 7.4 · Mathematical statement.

$$
T=\bar U+(1+1/M)B.
$$

[TeX expression](equation_7_3.tex)

**In words.** Capital T equals capital U bar plus the product of capital B and the quantity one plus one over capital M.

Mathematical expression as displayed in the numbered chapter section.

