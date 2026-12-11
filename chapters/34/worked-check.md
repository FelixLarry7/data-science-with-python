# Chapter 34 selected worked check

*Complete End-to-End Data Science Project and Professional Deployment Framework* · Felix Larry Essilfie, PhD

## Practice lab · Chance of an invitation at a capacity boundary

The unchanged practice cell produces the following output.

```text
Individual 0.40; both of a given pair 0.15
```

Each applicant has chance 10/25. After one specific applicant wins, nine places remain among 24 others. Independent Bernoulli invitations would no longer guarantee exactly ten places.

## Textbook exercise 34.11

Recreate the training sample and held-out predictions with the supplied script and seed 3411. Report the number of areas, households, observed positives and total weight in each partition, the chosen inverse regularisation strength, and the weighted test mean probability and Brier score.

**Selected solution.** The three partitions contain 18, 6 and 6 areas and 360, 120 and 120 households. Their observed positive counts are 121, 46 and 37. Their total weights are 450, 150 and 150. Strength 10 minimises validation logarithmic loss at approximately 0.613976. Comparing the frozen fitted probabilities with test outcomes gives weighted mean score 0.330751 and Brier score 0.217762. The test positive rate is 46.5/150, or 0.310. Fitting a new scaler to test rows would change the experiment.

[Return to the exercise sheet](exercises.md).
