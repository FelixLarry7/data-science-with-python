# Chapter 22 exercises

*Unsupervised Learning, Clustering, and Dimensionality Reduction* · Felix Larry Essilfie, PhD

## Practice lab · Calculate the price of a Ward merge

Two one-dimensional clusters have sizes two and three, with means 1 and 4. Compare the increase in within-cluster sum of squares to the raw distance between means.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Double both cluster sizes while preserving the means. Explain why identical centroid distances can lead to different Ward merge costs.

## Textbook exercise 22.11

Run Listing 22.1 and return a table keyed by original row number with all three label vectors. Preserve the feature names, fitted means and scales, and state how noise labels are treated.

## Practical assignment

Trace one observation through scaling and projection, then compare two partitions using a criterion invariant to relabelling. Identify a substantive feature of the original measurement scale that either representation conceals.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
