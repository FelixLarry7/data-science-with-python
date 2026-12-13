# Chapter 32. Automated Testing, Model Validation, Continuous Integration, and Computational Quality Assurance

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-32.1"></a>
## Table 32.1. Which fault would this test detect?

Section 32.1 · Qualitative decision matrix.

[Table at publication precision](table_32_1.csv)

[Related code](../../../chapters/32/listings/listing_32_1.py)

Original engineering examples. The indicators and assignments are constructed for teaching.

**Verification.** Injected duplicate, percent scale, split village, and premature rounding.

<a id="list-32.1"></a>
## Listing 32.1. Detect the first stage at which the household grain changes

Section 32.2 · Executable listing and recorded standard output.

[Expected console output](listing_32_1_output.txt)

[Related code](../../../chapters/32/listings/listing_32_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 32.1 from the release root.

```text
row and household rates: 2/3 1/2
deliberate negative test: grain changed
```

<a id="eq-32.1"></a>
## Equation 32.1. Directed tolerance across three scales

Section 32.3 · Mathematical statement.

$$
|a-b|\leq a_0+r_0|b|.
$$

[TeX expression](equation_32_1.tex)

**In words.** The absolute difference between a and b is at most a sub zero plus r sub zero times the absolute value of b.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-32.2"></a>
## Equation 32.2. Joined-rate distortion equals population covariance / mean multiplicity

Section 32.4 · Mathematical statement.

$$
\frac{\sum_i m_i y_i}{\sum_i m_i}-\bar y=\frac{\operatorname{Cov}_n(m,y)}{\bar m}.
$$

[TeX expression](equation_32_2.tex)

**In words.** The sum over i of m sub i times y sub i divided by the sum of m sub i, minus y bar, equals the covariance with denominator n of m and y divided by m bar.

Mathematical expression as displayed in the numbered chapter section.

