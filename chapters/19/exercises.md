# Chapter 19 exercises

*Regularized Regression, Model Selection, and Hyperparameter Optimization* · Felix Larry Essilfie, PhD

## Practice lab · An explicit soft-thresholding step

For one standardised coordinate, let its partial-residual correlation be 1.5 and the positive penalty be 0.4. Under unit curvature and the stated loss scaling, soft-thresholding gives the lasso update.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Increase the penalty until the second coordinate is zero. Explain which inputs would be different after updating correlated coordinates.

## Textbook exercise 19.11

Rebuild the nested search with retained indices and per-family inner and outer losses. Save the internally selected family per fold, preserve every outer prediction and recover the pooled MAE without selecting on outer loss.

## Practical assignment

Select regularisation inside the training folds. Record the winning hyperparameter for each outer fold and its paired held-out loss against a declared baseline. State what a single best full-data penalty cannot say about instability.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
