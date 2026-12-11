# Chapter 7. Data Cleaning, Missingness, Measurement Error, and Quality Assurance

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-7.1"></a>
## Equation 7.1. Conditional independence defining MAR

Section 7.1 · Mathematical statement.

$$
P(R_i=1\mid Y_i,X_i)=P(R_i=1\mid X_i).
$$

[TeX expression](equation_7_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-7.2"></a>
## Equation 7.2. Within-residence completion sensitivity

Section 7.3 · Mathematical statement.

$$
\widehat\mu(\delta)=\frac{1}{N}\sum_g \left(n_g\bar y_{g,\mathrm{obs}}+m_g\delta_g\right).
$$

[TeX expression](equation_7_2.tex)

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

![A rising line crosses a weekly mean of 60 when missing rural households spend 30 units less than responding rural households.](figure_7_1.svg)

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

Mathematical expression as displayed in the numbered chapter section.

