# Chapter 10. Sampling Theory, Estimation, and Sampling Distributions

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-10.1"></a>
## Equation 10.1. Horvitz–Thompson expectation

Section 10.2 · Mathematical statement.

$$
E_d\left[\sum_{i=1}^{N}\frac{I_i y_i}{\pi_i}\right]=\sum_{i=1}^{N}y_i.
$$

[TeX expression](equation_10_1.tex)

**In words.** The design expectation of the sum, for i from one through capital N, of capital I sub i times y sub i divided by pi sub i equals the sum of y sub i over the same range.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-10.1"></a>
## Listing 10.1. Enumerate eight unequal-probability samples

Section 10.2 · Executable listing and recorded standard output.

[Expected console output](listing_10_1_output.txt)

[Related code](../../../chapters/10/listings/listing_10_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 10.1 from the release root.

```text
Target 0.6667, expected raw mean 0.6250
```

<a id="eq-10.2"></a>
## Equation 10.2. Variance of average from dependent finite draws

Section 10.3 · Mathematical statement.

$$
\operatorname{Var}(\bar Y)=n^{-2}\left[\sum_i\operatorname{Var}(Y_i)+2\sum_{i<j}\operatorname{Cov}(Y_i,Y_j)\right].
$$

[TeX expression](equation_10_2.tex)

**In words.** The variance of capital Y bar is one over n squared times the sum of two terms. The first is the sum of the variances of capital Y sub i. The second is twice the sum, over i less than j, of the covariance of capital Y sub i and capital Y sub j.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-10.1"></a>
## Table 10.1. Exact sampling distribution under stratified village selection

Section 10.4 · Printed quantitative table.

[Table at publication precision](table_10_1.csv)

[figure_10_1_sampling.csv](figure_10_1_sampling.csv) · [Related code](../../../scripts/chart_data.py)

Author’s enumerated 32-household population. Two villages are drawn in each stratum, and all their households are measured.

**Verification.** Convolution of all pairs of villages.

<a id="fig-10.1"></a>
## Figure 10.1. Sampling distribution from 36 village selections

Section 10.4 · Edition SVG and analytical chart data.

![Of 36 equally likely samples, 1 gives a poverty share of zero, 8 give one quarter, 18 give one half, 8 give three quarters and 1 gives a share of one. The distribution is symmetric.](figure_10_1.svg)

[Vector figure](figure_10_1.svg)

[figure_10_1_sampling.csv](figure_10_1_sampling.csv) · [Related code](../../../scripts/chart_data.py)

Author’s finite-population calculation of stratified two-of-four village selections.

**Verification.** Decode point coordinates from SVG geometry and calibrate from printed tick labels.

<a id="eq-10.3"></a>
## Equation 10.3. Design variance and its expectation

Section 10.4 · Mathematical statement.

$$
\widehat V_d=\sum_h W_h^2\left(1-\frac{m_h}{M_h}\right)\frac{s_h^2}{m_h}.
$$

[TeX expression](equation_10_3.tex)

**In words.** Capital V hat sub d is the sum over h of capital W sub h squared, times the quantity one minus m sub h over capital M sub h, times s sub h squared over m sub h.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-10.4"></a>
## Equation 10.4. Variance of a Horvitz–Thompson total over the design

Section 10.5 · Mathematical statement.

$$
\operatorname{Var}_d(\widehat T)=\sum_i\sum_j(\pi_{ij}-\pi_i\pi_j)\frac{y_i}{\pi_i}\frac{y_j}{\pi_j}.
$$

[TeX expression](equation_10_4.tex)

**In words.** The design variance of capital T hat is the double sum over i and j of three factors. The first is pi sub i j minus the product of pi sub i and pi sub j. The second is y sub i divided by pi sub i. The third is y sub j divided by pi sub j.

[Related code](../../../chapters/10/listings/listing_10_2.py)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-10.2"></a>
## Listing 10.2. Enumerate possible samples before estimating design uncertainty

Section 10.5 · Executable listing and recorded standard output.

[Expected console output](listing_10_2_output.txt)

[Related code](../../../chapters/10/listings/listing_10_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 10.2 from the release root.

```text
Pair estimates: [30, 30, 40]
Design mean, variance, diagonal: 32 16 200
```

