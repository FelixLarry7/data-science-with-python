# Chapter 26 selected worked check

*Data Science Applications in Finance, Banking, and Investment Analysis* · Felix Larry Essilfie, PhD

## Practice lab · Tail averages at a probability atom

The unchanged practice cell produces the following output.

```text
Tail mean 11.0
```

The full boundary mass would make the event probability 8%. The worst 5% mean requires only three percentage points of the six at the boundary and does not weight every observation at loss 5 as a tail observation.

## Textbook exercise 26.11

Reproduce the seeded 600/200/200 credit split and the three-variable fit using the companion script. Submit the five calibration rows, the test Brier scores before and after recalibration, and an interpretation of the largest absolute bin discrepancy.

**Selected solution.** The fitting, calibration and evaluation samples have 180, 60 and 60 bad credits. Their corresponding total sample sizes are 600, 200 and 200. Reading from the lowest score group, the pairs of mean score and observed frequency are (0.067, 0.050), (0.137, 0.125), (0.276, 0.300), (0.459, 0.375) and (0.683, 0.650). The largest absolute discrepancy is about 0.084 in the fourth fifth. On the full test set Brier scores are 0.1695 before and 0.1709 after recalibration. In a group of 40, a few outcomes can materially change its frequency.

[Return to the exercise sheet](exercises.md).
