# Chapter 16 selected worked check

*Time-Series Analysis, Forecasting, and Model Evaluation* · Felix Larry Essilfie, PhD

## Practice lab · Compare forecasts at the same horizon

The unchanged practice cell produces the following output.

```text
[[1, 1, 4], [1, 1, 1]] [2, 1]
```

The entire difference in mean absolute error is driven by the last target. The result depends on which common forecast origins are included and cannot by itself establish a durable ranking.

## Textbook exercise 16.11

Implement naïve and seasonal-naïve forecasts from the macrodata growth series at the 28 origins in Section 16.4. Save origin quarter, target quarter, horizon and the latest allowed predictor date. Check the seasonal index by hand at the first origin.

**Selected solution.** For a training vector ending at t, the seasonal forecast uses the element in position minus four plus the remainder of h minus one divided by four, in zero-based Python negative indexing. In chronological order the quarterly fixture gives 40 at h=1 and 66 at h=4. The fixed macrodata sample has 28 origins beginning 2001 Q4 and ending 2008 Q3.

[Return to the exercise sheet](exercises.md).
