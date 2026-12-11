# Chapter 12 selected worked check

*Bayesian Statistical Foundations and Computational Simulation* · Felix Larry Essilfie, PhD

## Practice lab · Separate a posterior mean from a batch decision

The unchanged practice cell produces the following output.

```text
Beta(5,8); next-ten expectation 3.846
```

The posterior mean rate is 5/13; multiplying it by ten gives the predictive mean count. Evaluating capacity requires the full predictive count distribution and a loss for shortages and unused capacity.

## Textbook exercise 12.11

Implement the beta–binomial update with support checks. Generate 100,000 independent posterior draws for the baseline prior, report numerical standard errors and compare the simulated mean and tail probability with analytical values.

**Selected solution.** Posterior shapes are 8 and 22. The exact mean is 0.266667 and the probability of exceeding 0.30 is approximately 0.321414. For 100,000 independent draws the mean's error is approximately 0.000251 and the tail probability's error is about 0.00148. A seeded estimate need not equal the analytic value exactly.

[Return to the exercise sheet](exercises.md).
