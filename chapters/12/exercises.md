# Chapter 12 exercises

*Bayesian Statistical Foundations and Computational Simulation* · Felix Larry Essilfie, PhD

## Practice lab · Separate a posterior mean from a batch decision

A Bayesian rate model has a Beta(2,3) prior and eight new binary observations, three of them events. Use the posterior to predict the expected number of events in the next ten observations.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Change the prior to Beta(1,1). Explain why neither expected count alone selects a staffing level under asymmetric shortage costs.

## Textbook exercise 12.11

Implement the beta–binomial update with support checks. Generate 100,000 independent posterior draws for the baseline prior, report numerical standard errors and compare the simulated mean and tail probability with analytical values.

## Practical assignment

Draw observations from the fitted predictive distribution and compare one feature with its empirical counterpart. Change a prior that represents a substantive belief and report whether the downstream decision changes.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
