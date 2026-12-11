# Chapter 32 selected worked check

*Automated Testing, Model Validation, Continuous Integration, and Computational Quality Assurance* · Felix Larry Essilfie, PhD

## Practice lab · An invariant for an aggregated rate

The unchanged practice cell produces the following output.

```text
Pooled 0.333; mean site rate 0.438
```

The pooled rate is 4/12; an unweighted mean targets a site rather than a visit. Equal site sizes make both calculations agree, producing a weak test of the weighting rule.

## Textbook exercise 32.11

Put the duplicate-address assertion in a test file. Run it on the six supplied address links, retain the nonzero result, then run it on a correctly reduced household-level table. Explain both outcomes.

**Selected solution.** The six links have multiplicities 2, 1, 2 and 1. The unguarded assertion must fail. A one-row-per-household reduction passes the multiplicity assertion and gives two reached households among four. Keeping the failed log preserves the evidence that the test is capable of detecting this defect.

[Return to the exercise sheet](exercises.md).
