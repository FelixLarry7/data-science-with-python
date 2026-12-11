# Chapter 24 exercises

*Explainable AI, Algorithmic Fairness, Model Reliability, and Responsible Machine Learning* · Felix Larry Essilfie, PhD

## Practice lab · Verification changes the denominator

All 20 flagged records are verified and 12 are positive. Five of 20 unflagged records are randomly checked, with one positive. Compute the estimated positive total under this two-phase design.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Compare with sensitivity computed only among verified records. Specify the selection assumption and an uncertainty component missing from this point calculation.

## Textbook exercise 24.11

Run Listing 24.1, reproduce the two-point partial dependence plot and annotate each point with its unsupported fraction. Enumerate all 24 row permutations and compare the mean individual and paired perturbation losses with the fixed-permutation results.

## Practical assignment

Create a subgroup scorecard giving the event, unit, group counts and the cost of each error. State what would count as a breach under the proposed use, and identify a person who can act when an input feed is unavailable.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
