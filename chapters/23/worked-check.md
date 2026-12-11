# Chapter 23 selected worked check

*Neural Networks, Deep Learning, and Contemporary Python Frameworks* · Felix Larry Essilfie, PhD

## Practice lab · An accurate test score with finite uncertainty

The unchanged practice cell produces the following output.

```text
Observed errors 0/30; upper error proportion 0.095
```

The probability of zero errors is (1−p) raised to the test size. Solving for that probability equal to 0.05 gives about 0.095 at n=30. Repeated images invalidate the independent-trial calculation.

## Textbook exercise 23.11

Run Listing 23.1. Save row membership, seeds, validation-loss histories, selected epochs and stopping epochs. Demonstrate that checkpoint decisions do not use test outcomes.

**Selected solution.** Seeds 7, 17 and 27 select epochs 53, 66 and 61 and stop at 61, 74 and 69. The split sizes are 213, 72 and 72. Replaying the saved validation losses should reproduce the choices without using test labels.

[Return to the exercise sheet](exercises.md).
