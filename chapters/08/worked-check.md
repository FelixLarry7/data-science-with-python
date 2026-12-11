# Chapter 8 selected worked check

*Exploratory Data Analysis and Publication-Quality Statistical Visualization* · Felix Larry Essilfie, PhD

## Practice lab · Read an area rather than the height of a bin

The unchanged practice cell produces the following output.

```text
[0.4, 0.2] 1.0
```

The second bin contains 60% of the observations over three measurement units. Its density of 0.2 per unit produces the required area; comparing heights alone gives a misleading ordering of bin shares.

## Textbook exercise 8.11

Rebuild the two-panel figure from the four input cells. Use independent shape or line-pattern encodings, export a vector graphic and draft a two-sentence accessible description stating the directions of the pooled and within-location contrasts.

**Selected solution.** The cumulative shares at 30, 45, 60 and 90 are 0.48, 0.50, 0.82 and 1.00 for A, and 0.14, 0.30, 0.36 and 1.00 for B. The right panel plots 0.90 and 0.40 for A and 0.80 and 0.30 for B, respectively central and outer. Differently shaped marks carry the same group identities in grayscale.

[Return to the exercise sheet](exercises.md).
