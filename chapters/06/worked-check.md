# Chapter 6 selected worked check

*Data Acquisition, Databases, SQL, and Reproducible Data Pipelines* · Felix Larry Essilfie, PhD

## Practice lab · An as-of revision

The unchanged practice cell produces the following output.

```text
(5, 4.0)
```

The first publication is selected at day 12. At a later cutoff, the revised value can replace it although the reference year remains unchanged. A historical reconstruction must retain both release dates.

## Textbook exercise 6.11

Build a country-year series table and unit dimension with a constrained join in Python and SQLite. Record row and distinct-key counts before and after extraction.

**Selected solution.** Under a single country, series and vintage the four years suffice as a local primary key. A production table across releases should include country, series, year and vintage. Four valid inputs and one matching unit row per input yield four output rows and four distinct legal keys.

[Return to the exercise sheet](exercises.md).
