# Chapter 4 selected worked check

*NumPy, SciPy, Linear Algebra, and Numerical Computation* · Felix Larry Essilfie, PhD

## Practice lab · Sensitivity along a weak measurement direction

The unchanged practice cell produces the following output.

```text
[0.001, 0.1]
```

Inverting the strong direction multiplies errors by one. Inverting the weak direction multiplies them by 100, so an equally small reading error changes the second recovered coordinate by 0.1.

## Textbook exercise 4.11

Fit the three observations by reduced QR and SVD. Compare the coefficient vectors, keyed residuals and residual sum of squares at an explicit tolerance.

**Selected solution.** Both fits return intercept 3, slope 2.5, residuals (0.5, −1, 0.5), and squared residual sum 1.5. The residuals sum to zero and their predictor-weighted sum is zero.

[Return to the exercise sheet](exercises.md).
