# Chapter 22. Unsupervised Learning, Clustering, and Dimensionality Reduction

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-22.1"></a>
## Equation 22.1. Weighted squared distance

Section 22.1 · Mathematical statement.

$$
d(i,j)^2=\sum_{k=1}^p w_k(x_{ik}-x_{jk})^2.
$$

[TeX expression](equation_22_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-22.2"></a>
## Equation 22.2. Within-cluster sum of squares

Section 22.2 · Mathematical statement.

$$
J=\sum_{i=1}^n\|x_i-\mu_{c_i}\|_2^2.
$$

[TeX expression](equation_22_2.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-22.1"></a>
## Listing 22.1. Compare three partitions on the same chemical measurements

Section 22.2 · Executable listing and recorded standard output.

[Expected console output](listing_22_1_output.txt)

[Related code](../../../chapters/22/listings/listing_22_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 22.1 from the release root.

```text
[46, 59, 73] 0
[43, 45, 90] 0
[164] 14
0.718
```

<a id="table-22.1"></a>
## Table 22.1. Partitions of 178 wines in the alcohol–proline plane

Section 22.2 · Printed quantitative table.

[Table at publication precision](table_22_1.csv)

[Related code](../../../chapters/22/listings/listing_22_1.py)

Listing 22.1 on standardised chemical measurements (Aeberhard & Forina, 1992). Group sizes are sorted for comparison; labels have no intrinsic ordering.

**Verification.** Nearest centroid, SciPy Ward linkage and explicit epsilon graph.

<a id="fig-22.1"></a>
## Figure 22.1. Rank-one reconstruction in a two-feature space

Section 22.3 · Edition SVG and analytical chart data.

![Four solid observations project onto a diagonal first direction. Dashed perpendicular segments terminate in open circles at the reconstructions.](figure_22_1.svg)

[Vector figure](figure_22_1.svg)

[figure_22_1_projection.csv](figure_22_1_projection.csv) · [Related code](../../../scripts/chart_data.py)

Original four-observation PCA fixture in centred coordinate units.

**Verification.** Spectral decomposition and orthogonal projection.

