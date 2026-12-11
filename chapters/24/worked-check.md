# Chapter 24 selected worked check

*Explainable AI, Algorithmic Fairness, Model Reliability, and Responsible Machine Learning* · Felix Larry Essilfie, PhD

## Practice lab · Verification changes the denominator

The unchanged practice cell produces the following output.

```text
Estimated positive count 16; sensitivity 0.75
```

One observed unflagged positive represents four under equal-probability selection of one quarter of that group. The denominator includes those estimated missed positives; a realised verification sample carries sampling variability.

## Textbook exercise 24.11

Run Listing 24.1, reproduce the two-point partial dependence plot and annotate each point with its unsupported fraction. Enumerate all 24 row permutations and compare the mean individual and paired perturbation losses with the fixed-permutation results.

**Selected solution.** The fixed swap yields losses 0.25 for the first field and 1 for the pair, relative to zero originally. Across all 24 permutations a particular binary value is reversed half the time. The mean losses are therefore 0.125 and 0.5. The plotted ordinates are 0.25 and 0.75, each with unsupported fraction 0.50.

[Return to the exercise sheet](exercises.md).
