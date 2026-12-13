# Chapter 6. Data Acquisition, Databases, SQL, and Reproducible Data Pipelines

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="list-6.1"></a>
## Listing 6.1. Join observed growth to its series unit under a key constraint

Section 6.2 · Executable listing and recorded standard output.

[Expected console output](listing_6_1_output.txt)

[Related code](../../../chapters/06/listings/listing_6_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 6.1 from the release root.

```text
[(2019, 6.5, '%'), (2020, 0.5, '%'), (2021, 5.1, '%'), (2022, 3.8, '%')]
```

<a id="eq-6.1"></a>
## Equation 6.1. Multiplicity-weighted joined mean

Section 6.3 · Mathematical statement.

$$
\overline x_{\mathrm{join}}=\frac{\sum_k m_kx_k}{\sum_k m_k}.
$$

[TeX expression](equation_6_1.tex)

**In words.** x bar sub join equals the sum over k of m sub k times x sub k divided by the sum over k of m sub k.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-6.1"></a>
## Table 6.1. Checks under two deliberate join failures

Section 6.3 · Printed quantitative table.

[Table at publication precision](table_6_1.csv)

[Related code](../../../chapters/06/listings/listing_6_1.py)

Original linkage experiments on four rounded Ghana growth values from the fixed historical table (World Bank, 2024).

**Verification.** Enumerate three joined relations.

<a id="list-6.2"></a>
## Listing 6.2. Force an import failure and inspect the committed state

Section 6.4 · Executable listing and recorded standard output.

[Expected console output](listing_6_2_output.txt)

[Related code](../../../chapters/06/listings/listing_6_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 6.2 from the release root.

```text
rows after failure: 0
[(2019, 65), (2020, 5)]
```

