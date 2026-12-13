# Chapter 25. Python Data Science for Economic Research and Development Economics

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-25.1"></a>
## Equation 25.1. Growth calculation and per-person illustration

Section 25.1 · Mathematical statement.

$$
g_t=100(Y_t/Y_{t-1}-1).
$$

[TeX expression](equation_25_1.tex)

**In words.** g sub t equals 100 times the difference between a ratio and one. The ratio is capital Y at time t divided by capital Y at time t minus one.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-25.2"></a>
## Equation 25.2. Strict poverty line; exact numerator and mass

Section 25.3 · Mathematical statement.

$$
P_\alpha=\frac{\sum_i a_i\,\mathbf{1}(c_i<z)\,d_i^\alpha}{\sum_i a_i},\qquad \alpha\in\{0,1,2\}.
$$

[TeX expression](equation_25_2.tex)

**In words.** P sub alpha is a weighted ratio. Sum over i the product of a sub i, the indicator that c sub i is below z, and d sub i raised to alpha. Divide by the sum of a sub i. Alpha takes the values zero, one and two.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-25.1"></a>
## Listing 25.1. Household and person poverty measures

Section 25.3 · Executable listing and recorded standard output.

[Expected console output](listing_25_1_output.txt)

[Related code](../../../chapters/25/listings/listing_25_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 25.1 from the release root.

```text
[0.375   0.14375 0.06531]
[0.33333 0.08889 0.03278]
```

<a id="table-25.1"></a>
## Table 25.1. Poverty measures under two units of account

Section 25.3 · Printed quantitative table.

[Table at publication precision](table_25_1.csv)

[Related code](../../../chapters/25/listings/listing_25_1.py)

First two rows are original four-household calculations. The Ghana row is the published GSS national result, Appendix Table A1.1a, upper poverty line (Ghana Statistical Service, 2018). The national line is a published GSS aggregate. The first two lines derive from the constructed four-household example.

**Verification.** Fraction arithmetic on four households.

<a id="table-25.2"></a>
## Table 25.2. Revised-data one-year forecasts for Ghana, 2015–2024

Section 25.4 · Printed quantitative table.

[Table at publication precision](table_25_2.csv)

[scores.csv](../../../projects/P01/outputs/scores.csv) · [Related code](../../../projects/P01/run.py)

Original expanding-origin calculations on 1995–2024 WDI data in the 11 November 2026 update. Bands target 80% and use past one-step errors (World Bank, 2026). Read the 2015–2024 rows for the 10 common origins.

**Verification.** Rounded paired-origin comparisons.

<a id="eq-25.3"></a>
## Equation 25.3. Direct and chained Fisher volume indices

Section 25.5 · Mathematical statement.

$$
Q_{t,t+1}=\sqrt{\frac{\mathbf{p}_t\cdot \mathbf{q}_{t+1}}{\mathbf{p}_t\cdot \mathbf{q}_t}\frac{\mathbf{p}_{t+1}\cdot \mathbf{q}_{t+1}}{\mathbf{p}_{t+1}\cdot \mathbf{q}_t}}.
$$

[TeX expression](equation_25_3.tex)

**In words.** Capital Q from t to t plus one is the square root of the product of two ratios. Each ratio has quantity vector at t plus one in its numerator and quantity vector at t in its denominator. In the first ratio, take the dot product of each quantity vector with prices at t. In the second, use prices at t plus one.

[Related code](../../../chapters/25/listings/listing_25_2.py)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-25.2"></a>
## Listing 25.2. Rebuild direct and chained Fisher volume measures

Section 25.5 · Executable listing and recorded standard output.

[Expected console output](listing_25_2_output.txt)

[Related code](../../../chapters/25/listings/listing_25_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 25.2 from the release root.

```text
Current values: [40, 43, 42]
First and second growth: 15.92%, -1.17%
Last-year index, start 100: chained 114.56, direct 114.31
```

