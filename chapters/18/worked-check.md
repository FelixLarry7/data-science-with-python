# Chapter 18 selected worked check

*Feature Engineering, Preprocessing Pipelines, and Data Leakage Prevention* · Felix Larry Essilfie, PhD

## Practice lab · Filter on the time a value became visible

The unchanged practice cell produces the following output.

```text
(6, 6, 91)
```

Both effective and publication dates must be no later than the decision. Selecting the latest effective date before applying the availability filter could admit a retrospectively posted record.

## Textbook exercise 18.11

Fit a prediction pipeline incorporating Listing 18.1's imputer, scaler and encoder using four supplied rows with outcomes 0,1,1,0. Score both unfamiliar applications and record the feature names, vectors and unknown-level behaviour.

**Selected solution.** The categories are app and branch. The new applications transform to (0,0,0) and approximately (4.243,0,1). A chosen learner's prediction for the first vector should be logged alongside the unknown-channel event.

[Return to the exercise sheet](exercises.md).
