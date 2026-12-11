# Chapter 9 selected worked check

*Probability Theory, Random Variables, and Statistical Distributions* · Felix Larry Essilfie, PhD

## Practice lab · Update an alarm after a prevalence shift

The unchanged practice cell produces the following output.

```text
0.05: 0.296
0.20: 0.667
```

The denominator includes true and false alarms. At 5% prevalence there are 40 expected true alarms and 95 false alarms; at 20% there are 160 and 80. The calculation holds both conditional alarm rates fixed.

## Textbook exercise 9.11

Simulate 100,000 binomial counts with ten trials and alarm probability 0.0572, and 100,000 exponential waits with mean 0.5 hours. Test support and compare simulated first and second moments with theoretical benchmarks, recording the seed and a justified numerical tolerance.

**Selected solution.** The binomial benchmark has mean 0.572 and variance $10(0.0572)(0.9428)=0.5392816$. The exponential mean is 0.5 hours and its variance is 0.25 squared hours. The Monte Carlo standard errors for the two sample means are their respective standard deviations divided by the square root of 100,000. Check binomial integrality and bounds and nonnegative waiting times as separate assertions. A tolerance of five prespecified standard errors for either mean is a reproducibility diagnostic, not a new scientific acceptance criterion.

[Return to the exercise sheet](exercises.md).
