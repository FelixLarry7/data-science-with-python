# Chapter 5 selected worked check

*Data Structures, pandas, and Advanced Data Manipulation* · Felix Larry Essilfie, PhD

## Practice lab · Conservation when two tables share nonunique keys

The unchanged practice cell produces the following output.

```text
7
```

Each of A's two transactions matches two roster records; B's single transaction has three matches. Household-level sums would replicate expenditure unless the two sides are reconciled to the intended analytical grain.

## Textbook exercise 5.11

Convert the two-household panel from Section 5.2 to wide form and back. Preserve A's two observations and B's wave-one missing measurement, while excluding the absent B–2 key.

**Selected solution.** Retain presence for A–1, A–2 and B–1 before pivoting. Restore only present rows after melting. B–1 remains with an unanswered amount, while B–2 is absent.

[Return to the exercise sheet](exercises.md).
