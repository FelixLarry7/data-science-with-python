# Chapter 17 selected worked check

*Statistical Learning Theory and the Machine-Learning Workflow* · Felix Larry Essilfie, PhD

## Practice lab · What is averaged across folds?

The unchanged practice cell produces the following output.

```text
Equal-fold 3.5; pooled 2.0
```

Equal-fold weighting assigns half the total weight to each fold, while pooling weights the eight-observation fold four times as heavily. The target population determines which loss is appropriate.

## Textbook exercise 17.11

Execute Listing 17.1. Save row IDs, fold membership, seed, both predictions and training median. Verify that every record is assessed exactly once and reproduce both pooled scores.

**Selected solution.** The assessment sizes are 89, 89, 88, 88 and 88. The pooled baseline and fitted MAEs are 65.0679 and 44.7322 in outcome units. Their difference is 20.3357. Sorted assessment indices must contain each integer from zero to 441 once.

[Return to the exercise sheet](exercises.md).
