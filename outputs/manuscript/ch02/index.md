# Chapter 2. Python Programming Fundamentals for Scientific Research

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-2.1"></a>
## Table 2.1. Five teaching households at the parsing boundary

Section 2.1 · Mixed fixture and interpretation.

[Table at publication precision](table_2_1.csv)

[Related code](../../../chapters/02/listings/listing_2_2.py)

Original household fixture. One hundred pesewas equal one Ghana cedi. Identifiers A–E are teaching labels.

**Verification.** Independent range and missingness filter.

<a id="list-2.1"></a>
## Listing 2.1. Calculate an exact household rate and preserve zero

Section 2.2 · Executable listing and recorded standard output.

[Expected console output](listing_2_1_output.txt)

[Related code](../../../chapters/02/listings/listing_2_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 2.1 from the release root.

```text
10000/3 pesewas per resident-week
```

<a id="eq-2.1"></a>
## Equation 2.1. Pooled rate and resident-weighted rate agree

Section 2.3 · Mathematical statement.

$$
r_{\mathrm{res}}=\frac{\sum_h n_h r_h}{\sum_h n_h}=\frac{\sum_h e_h}{\sum_h n_h}.
$$

[TeX expression](equation_2_1.tex)

**In words.** r sub res equals the sum over h of n sub h times r sub h, divided by the sum of n sub h. Equivalently, divide the sum of e sub h by the sum of n sub h.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-2.2"></a>
## Listing 2.2. Audit the five rows from an in-memory CSV

Section 2.4 · Executable listing and recorded standard output.

[Expected console output](listing_2_2_output.txt)

[Related code](../../../chapters/02/listings/listing_2_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 2.2 from the release root.

```text
['A', 'B', 'E'] [('C', 'missing amount'), ('D', 'invalid size')]
20001 7
```

