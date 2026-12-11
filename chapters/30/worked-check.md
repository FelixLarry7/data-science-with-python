# Chapter 30 selected worked check

*Public Policy, Social Protection, and Programme Evaluation* · Felix Larry Essilfie, PhD

## Practice lab · Separate selection count from delivery cost

The unchanged practice cell produces the following output.

```text
BC 10
```

A has the best individual ratio, yet choosing it leaves only two unusable units. Jointly choosing B and C supplies a total benefit of ten. These stipulated benefits demonstrate allocation logic, not real programme effects.

## Textbook exercise 30.11

Program weighted coverage, inclusion and exclusion for both six-place rules in the constructed eight-profile register. Return numerator, denominator and rate for each statistic. Verify the equal budget and report poor-household coverage in R and U.

**Selected solution.** Both rules fund six of sixteen represented households. The incumbent has TP=5, FP=1, FN=5 and TN=5. Poor coverage is 5/10, inclusion error is 1/6 and exclusion error is 5/10. The fitted rule has TP=6, FP=0, FN=4 and TN=6. Corresponding rates are 6/10, 0/6 and 4/10. In R the coverage changes from 5/5 to 3/5; in U it changes from 0/5 to 3/5. Summing numerators and denominators reproduces the overall estimates.

[Return to the exercise sheet](exercises.md).
