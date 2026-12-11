# Chapter 13 selected worked check

*Linear Regression, Matrix Estimation, and Statistical Diagnostics* · Felix Larry Essilfie, PhD

## Practice lab · A point prediction and two sources of variance

The unchanged practice cell produces the following output.

```text
Mean SE 2.00; prediction SD 3.61
```

The mean uncertainty describes estimating the expected response. A prediction of an individual household adds the variance of its new disturbance under the stipulated independence assumption.

## Textbook exercise 13.11

Rebuild the four-row fixture and the field design from the supplied CSVs. (a) Fit each by QR and statsmodels. (b) Match ordered keys, coefficients and every residual to the tolerances in the practical panel. Submit a comparison table.

**Selected solution.** The four fitted values are 0.4, 2.8, 5.2 and 7.6. Their residuals are 0.6, −0.8, −0.2 and 0.4. Match positions and keys as well as these four values before testing the larger field model.

[Return to the exercise sheet](exercises.md).
