# Chapter 23 exercises

*Neural Networks, Deep Learning, and Contemporary Python Frameworks* · Felix Larry Essilfie, PhD

## Practice lab · An accurate test score with finite uncertainty

A prespecified classifier makes zero errors on 30 independent representative test images. Invert the probability of observing zero errors for a one-sided 95% upper bound on the error rate.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Try a test set of 100 images. Identify what goes wrong with this calculation when repeated near-duplicates are treated as independent images.

## Textbook exercise 23.11

Run Listing 23.1. Save row membership, seeds, validation-loss histories, selected epochs and stopping epochs. Demonstrate that checkpoint decisions do not use test outcomes.

## Practical assignment

Perturb a single parameter and a direction through parameter space. Compare the forward loss difference with the derivative supplied by the backward pass. Report the step used, the precision of the check and one source of disagreement unrelated to a coding error.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
