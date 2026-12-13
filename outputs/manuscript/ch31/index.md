# Chapter 31. Reproducible Research Architecture and Version-Controlled Python Projects

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-31.1"></a>
## Table 31.1. What a collaborator can reconstruct from a two-record study

Section 31.1 · Mixed fixture and interpretation.

[Table at publication precision](table_31_1.csv)

[Related code](../../../chapters/31/listings/listing_31_1.py)

Original two-record example; values are constructed and have no survey units.

**Verification.** SQLite aggregate on literal rows and SHA-256 independent of state.

<a id="eq-31.1"></a>
## Equation 31.1. Mean derivative and weighted fixed-weight coefficient

Section 31.3 · Mathematical statement.

$$
T(x_1,\ldots,x_j+\delta,\ldots,x_n)-T(x)=\frac{\delta}{n}.
$$

[TeX expression](equation_31_1.tex)

**In words.** Evaluate capital T at x sub one through x sub n with delta added to x sub j, then subtract capital T of x. This difference equals delta divided by n.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-31.1"></a>
## Listing 31.1. A byte check and a semantic check

Section 31.3 · Executable listing and recorded standard output.

[Expected console output](listing_31_1_output.txt)

[Related code](../../../chapters/31/listings/listing_31_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 31.1 from the release root.

```text
f639ff87911c 2 5.0
0b1df1926448 2 6.0
b525311ac3d8 2 5.0
```

