# Chapter 23. Neural Networks, Deep Learning, and Contemporary Python Frameworks

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-23.1"></a>
## Equation 23.1. A one-hidden-layer binary network

Section 23.1 · Mathematical statement.

$$
\mathbf{H}=\phi(\mathbf{X}\mathbf{W}+\mathbf{1}\mathbf{b}^\top),\qquad \mathbf{s}=\mathbf{H}\mathbf{v}+c\mathbf{1},\qquad \mathbf{p}=\sigma(\mathbf{s}).
$$

[TeX expression](equation_23_1.tex)

**In words.** Matrix H is phi applied to the sum of matrix X times W and the vector of ones times vector b transposed. Vector s equals H times vector v plus c times the vector of ones. Vector p equals sigma applied to vector s.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-23.2"></a>
## Equation 23.2. Stable binary log loss

Section 23.2 · Mathematical statement.

$$
\ell(s,y)=\max(s,0)-sy+\log(1+\exp(-|s|)).
$$

[TeX expression](equation_23_2.tex)

**In words.** The loss ell of s and y equals the maximum of s and zero, minus s times y, plus the log of the sum of one and the exponential of minus the absolute value of s.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-23.1"></a>
## Listing 23.1. Train a small network and restore its selected checkpoint

Section 23.2 · Executable listing and recorded standard output.

[Expected console output](listing_23_1_output.txt)

[Related code](../../../chapters/23/listings/listing_23_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 23.1 from the release root.

```text
7 53 61 0.0180
17 66 74 0.0158
27 61 69 0.0197
```

<a id="eq-23.3"></a>
## Equation 23.3. Gradient of loss with respect to a hidden weight

Section 23.3 · Mathematical statement.

$$
\frac{\partial\ell}{\partial w}=(p-y)v(1-h^2)x.
$$

[TeX expression](equation_23_3.tex)

**In words.** The partial derivative of ell with respect to w equals the quantity p minus y, times v, times the quantity one minus h squared, times x.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-23.2"></a>
## Listing 23.2. Check reverse-mode differentiation by central differences

Section 23.3 · Executable listing and recorded standard output.

[Expected console output](listing_23_2_output.txt)

[Related code](../../../chapters/23/listings/listing_23_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 23.2 from the release root.

```text
0.781589 0.682413 0.682413
```

<a id="fig-23.1"></a>
## Figure 23.1. Validation loss across digit-network training epochs

Section 23.4 · Edition SVG and analytical chart data.

![On a logarithmic loss scale, all three networks improve on the logistic baseline of 0.05191 within the first ten epochs. The curves for seeds 7, 17 and 27 decline at different rates and stop at different epochs.](figure_23_1.svg)

[Vector figure](figure_23_1.svg)

[figure_23_1_epochs.csv](figure_23_1_epochs.csv) · [Related code](../../../scripts/chart_data.py)

Original calculations from the optical digits experiment in Listing 23.1. The vertical scale is logarithmic; logistic reference log loss is 0.05191. The panel shows the validation series through the patience stopping point for each seed. The comparator is the validation log loss of the logistic fit.

**Verification.** Refit with frozen split and sum observed-class negative log probabilities.

<a id="table-23.1"></a>
## Table 23.1. Regularised logistic comparator and three neural checkpoints

Section 23.5 · Printed quantitative table.

[Table at publication precision](table_23_1.csv)

[Related code](../../../chapters/23/listings/listing_23_1.py)

Same evaluation images in the two-class optical digits subset (Alpaydin & Kaynak, 1998). All neural runs share split and stopping rules.

**Verification.** Manual forward probability from saved weights and independent penalized-logit baseline.

<a id="list-23.3"></a>
## Listing 23.3. Check a directional derivative using only forward losses

Section 23.5 · Executable listing and recorded standard output.

[Expected console output](listing_23_3_output.txt)

[Related code](../../../chapters/23/listings/listing_23_3.py)

Edition listing. Run python scripts/run_chapter.py --listing 23.3 from the release root.

```text
step 0.0100: forward 0.14555420, backward 0.14555334
step 0.0010: forward 0.14555335, backward 0.14555334
step 0.0001: forward 0.14555334, backward 0.14555334
```

