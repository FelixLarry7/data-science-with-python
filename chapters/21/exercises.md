# Chapter 21 exercises

*Classification, Imbalanced Data, Probability Calibration, and Decision Thresholds* · Felix Larry Essilfie, PhD

## Practice lab · A threshold is a cost statement

Assume a calibrated event probability. Acting unnecessarily costs 2 units, missing an event costs 8 and correct decisions have zero cost. Compare losses at two probabilities.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Solve for the probability where the two actions tie. Explain how a hard capacity limit changes implementation even when these losses stay fixed.

## Textbook exercise 21.11

Reproduce Listing 21.1. Save held-out keys, outcomes, probabilities and fold assignments. Plot reliability for both forecasts with counts under each bin and compute Brier score and log loss with natural logarithms.

## Practical assignment

Start from a capacity or loss assumption and write down a threshold before evaluating the test records. Show the policy's confusion counts and expected cost under two plausible deployment prevalences.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
