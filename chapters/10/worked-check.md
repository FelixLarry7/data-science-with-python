# Chapter 10 selected worked check

*Sampling Theory, Estimation, and Sampling Distributions* · Felix Larry Essilfie, PhD

## Practice lab · Sampling half of a four-clinic population

The unchanged practice cell produces the following output.

```text
Design mean 3.0; variance 1.667
```

Under the fixed-size design, each clinic has equal inclusion probability. The six equiprobable means are 1, 2, 3, 3, 4 and 5. The design variance averages squared deviations across all six possible samples.

## Textbook exercise 10.11

Enumerate the eight central–outer selections and implement the weighted ratio. Verify the expectation against the population. Change the outer indicators to (0,0,0,1) and repeat for both weighted and unweighted estimators.

**Selected solution.** The weights are 2 and 4, and their sum is six for every selection. Originally the weighted expectation is 4/6 while the raw expectation is 5/8. After changing the outer group the expected estimates are 2/6 and $(0.5+0.25)/2=0.375$, respectively.

[Return to the exercise sheet](exercises.md).
