# Chapter 33. Quarto, Jupyter, Scientific Reporting, and Research Publication

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="list-33.1"></a>
## Listing 33.1. Execute a new notebook and inspect its rendered report

Section 33.2 · Executable listing and recorded standard output.

[Expected console output](listing_33_1_output.txt)

[Related code](../../../chapters/33/listings/listing_33_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 33.1 from the release root.

```text
Channel A accounted for 3 of 5 distinct cases.
```

<a id="table-33.1"></a>
## Table 33.1. Channel shares under two analytical populations

Section 33.3 · Printed quantitative table.

[Table at publication precision](table_33_1.csv)

[Related code](../../../chapters/33/listings/listing_33_1.py)

Original six-record fixture. Each percentage and each exact population difference is independently rounded to the nearest tenth. The total row is computed from counts.

**Verification.** Independent SQL aggregation on original released data.

<a id="eq-33.1"></a>
## Equation 33.1. Absolute rounding discrepancy and additive maximum

Section 33.3 · Mathematical statement.

$$
\left|\sum_{i=1}^{k}r_i-100\right|\leq\sum_{i=1}^{k}|r_i-p_i|\leq kh/2.
$$

[TeX expression](equation_33_1.tex)

**In words.** The absolute value of the sum of r sub i from one to k minus 100 is at most the sum over the same indices of the absolute differences between r sub i and p sub i. This sum is at most k times h divided by two.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-33.2"></a>
## Listing 33.2. Compare nearest and fixed-total reporting rules

Section 33.3 · Executable listing and recorded standard output.

[Expected console output](listing_33_2_output.txt)

[Related code](../../../chapters/33/listings/listing_33_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 33.2 from the release root.

```text
A 66.7 66.7
B 16.7 16.7
C 16.7 16.6
```

