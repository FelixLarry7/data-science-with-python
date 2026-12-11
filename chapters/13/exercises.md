# Chapter 13 exercises

*Linear Regression, Matrix Estimation, and Statistical Diagnostics* · Felix Larry Essilfie, PhD

## Practice lab · A point prediction and two sources of variance

In a constructed linear model a fitted mean has estimated variance 4 at one supported predictor value. A future household has independent outcome noise of variance 9 on the same scale.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Suppose a new household has a different residual variance. Identify which uncertainty statement requires updating.

## Textbook exercise 13.11

Rebuild the four-row fixture and the field design from the supplied CSVs. (a) Fit each by QR and statsmodels. (b) Match ordered keys, coefficients and every residual to the tolerances in the practical panel. Submit a comparison table.

## Practical assignment

Remove the most influential household and refit the model. Compare a fitted contrast and its uncertainty at two supported incomes. State which target changes if the revised line is interpreted as a population spending relationship.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
