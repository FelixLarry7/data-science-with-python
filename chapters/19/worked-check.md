# Chapter 19 selected worked check

*Regularized Regression, Model Selection, and Hyperparameter Optimization* · Felix Larry Essilfie, PhD

## Practice lab · An explicit soft-thresholding step

The unchanged practice cell produces the following output.

```text
[1.1, -0.5, 0.0]
```

Correlations above the threshold are pulled toward zero by the penalty. A coordinate inside the threshold is set to zero. With correlated predictors the partial residual must reflect current values of the other coefficients.

## Textbook exercise 19.11

Rebuild the nested search with retained indices and per-family inner and outer losses. Save the internally selected family per fold, preserve every outer prediction and recover the pooled MAE without selecting on outer loss.

**Selected solution.** The inner choices are ridge, ridge, ridge and lasso. Their pooled MAE across the 353 assessed cases is 44.1913. The winning settings must be chosen before inspecting the outer scores.

[Return to the exercise sheet](exercises.md).
