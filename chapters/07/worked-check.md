# Chapter 7 selected worked check

*Data Cleaning, Missingness, Measurement Error, and Quality Assurance* · Felix Larry Essilfie, PhD

## Practice lab · An identified interval with missing outcomes

The unchanged practice cell produces the following output.

```text
All-eligible proportion: 0.3 to 0.5
```

Assigning both missing outcomes to zero gives the lower bound; assigning both to one gives the upper bound. The interval follows from admissible values. It does not describe repeated-sampling uncertainty.

## Textbook exercise 7.11

Implement the twelve-household roster with unique IDs. Append an identical transmission for U2, a conflicting amount for R3 under its original key and a new row outside the roster. Produce a reason-coded audit, retain the original zero, and explain which incoming rows require source adjudication.

**Selected solution.** Define the key as household and reference week. Compare incoming records with the existing roster before merging. U2’s second identical transmission can be marked replay and excluded from the analytical view. R3’s two disagreeing records require a source-revision check, and the out-of-roster case requires an eligibility decision. Record one incoming row for each of those three statuses. Preserve U1’s observed zero. The original analysis remains reproducible while conflicting submissions are investigated.

[Return to the exercise sheet](exercises.md).
