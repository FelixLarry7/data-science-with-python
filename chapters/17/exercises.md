# Chapter 17 exercises

*Statistical Learning Theory and the Machine-Learning Workflow* · Felix Larry Essilfie, PhD

## Practice lab · What is averaged across folds?

Two disjoint evaluation folds have 2 and 8 observations. Their mean absolute errors are 6 and 1. Compare an equal-fold summary with a pooled individual-level mean.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Name a setting where each fold represents a clinic and where each individual should have equal influence. Which summary answers each operational question?

## Textbook exercise 17.11

Execute Listing 17.1. Save row IDs, fold membership, seed, both predictions and training median. Verify that every record is assessed exactly once and reproduce both pooled scores.

## Practical assignment

Score a mean or median baseline and the learned model on the same held-out rows. Document the training information available to both. Show how allowing the validation sample to select a candidate alters the interpretation of its score.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
