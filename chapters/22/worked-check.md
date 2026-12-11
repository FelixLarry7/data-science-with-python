# Chapter 22 selected worked check

*Unsupervised Learning, Clustering, and Dimensionality Reduction* · Felix Larry Essilfie, PhD

## Practice lab · Calculate the price of a Ward merge

The unchanged practice cell produces the following output.

```text
Distance 3; extra within-cluster sum of squares 10.8
```

The additional sum of squares weights squared separation by the product of the cluster sizes divided by the combined size. It measures the cost of forcing both groups to use a common centroid.

## Textbook exercise 22.11

Run Listing 22.1 and return a table keyed by original row number with all three label vectors. Preserve the feature names, fitted means and scales, and state how noise labels are treated.

**Selected solution.** Sorted non-noise sizes are 46, 59, 73 under k-means and 43, 45, 90 under Ward. DBSCAN has 164 in one group and 14 noise points. Preserve the order returned by load_wine and append the labels by this row key. Relabelled groups retain the same partition if every pair keeps its co-membership.

[Return to the exercise sheet](exercises.md).
