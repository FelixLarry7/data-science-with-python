# Chapter 21 selected worked check

*Classification, Imbalanced Data, Probability Calibration, and Decision Thresholds* · Felix Larry Essilfie, PhD

## Practice lab · A threshold is a cost statement

The unchanged practice cell produces the following output.

```text
p=0.1: act 1.8, wait 0.8
p=0.3: act 1.4, wait 2.4
```

Equating 2(1−p) and 8p gives p=0.2. Choose the lower-loss action at each score when actions can be assigned independently. A capacity constraint also requires ranking eligible actions by their gain.

## Textbook exercise 21.11

Reproduce Listing 21.1. Save held-out keys, outcomes, probabilities and fold assignments. Plot reliability for both forecasts with counts under each bin and compute Brier score and log loss with natural logarithms.

**Selected solution.** The held-out labels include 27 events among 210 records. Raw Brier score and log loss are 0.0503 and 0.2092, with 0.0505 and 0.2226 after sigmoid calibration. Each reliability point should display its own denominator. Natural-log calculations use the probability assigned to the realised class.

[Return to the exercise sheet](exercises.md).
