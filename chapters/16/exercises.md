# Chapter 16 exercises

*Time-Series Analysis, Forecasting, and Model Evaluation* · Felix Larry Essilfie, PhD

## Practice lab · Compare forecasts at the same horizon

Two rules predict the same three targets at horizon two. Evaluate their absolute errors before comparing averages.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Remove the third origin from both methods. Explain why dropping an origin from just one would confound the comparison.

## Textbook exercise 16.11

Implement naïve and seasonal-naïve forecasts from the macrodata growth series at the 28 origins in Section 16.4. Save origin quarter, target quarter, horizon and the latest allowed predictor date. Check the seasonal index by hand at the first origin.

## Practical assignment

Keep a ledger with forecast origin, horizon, information cutoff, prediction and realised outcome. Align the two models on identical origin–horizon pairs and explain how adjacent errors might share observations.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
