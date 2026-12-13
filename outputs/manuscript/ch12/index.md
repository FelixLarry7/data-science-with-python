# Chapter 12. Bayesian Statistical Foundations and Computational Simulation

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-12.1"></a>
## Equation 12.1. Posterior conjugacy parameters and mean

Section 12.2 · Mathematical statement.

$$
\theta\mid y,n\sim\operatorname{Beta}(a+y,\ b+n-y).
$$

[TeX expression](equation_12_1.tex)

**In words.** Theta given y and n follows a beta distribution with parameters a plus y, and b plus n minus y.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-12.1"></a>
## Listing 12.1. Check posterior simulation against the conjugate mean

Section 12.2 · Executable listing and recorded standard output.

[Expected console output](listing_12_1_output.txt)

[Related code](../../../chapters/12/listings/listing_12_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 12.1 from the release root.

```text
Mean 0.2667, simulated 0.2669
MCSE 0.00025, interval 0.1273 0.4354
```

<a id="eq-12.2"></a>
## Equation 12.2. Posterior variance

Section 12.3 · Mathematical statement.

$$
\operatorname{Var}(\theta\mid y)=\frac{uv}{(u+v)^2(u+v+1)}.
$$

[TeX expression](equation_12_2.tex)

**In words.** The variance of theta given y has numerator u times v. The denominator is the product of two factors. Square the sum of u and v for the first factor. Add one to that same sum for the second factor.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-12.3"></a>
## Equation 12.3. Posterior-predictive distribution

Section 12.3 · Mathematical statement.

$$
P(K=k\mid y)=\binom{m}{k}\frac{B(u+k,v+m-k)}{B(u,v)}.
$$

[TeX expression](equation_12_3.tex)

**In words.** The probability that capital K equals k given y equals m choose k times a ratio of beta functions. The numerator has arguments u plus k and v plus m minus k. The denominator has arguments u and v.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-12.1"></a>
## Table 12.1. Different questions about the same uptake data

Section 12.3 · Printed quantitative table.

[Table at publication precision](table_12_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Author’s Beta(2,8) prior with six registrations in twenty invitations. Future invitations are conditionally independent at the common uptake rate.

**Verification.** Posterior density and predictive mixture by quadrature.

<a id="fig-12.1"></a>
## Figure 12.1. Predictive distribution of the between-day uptake gap

Section 12.4 · Edition SVG and analytical chart data.

![All three predictive curves peak at an absolute difference of one registration between days. The observed difference of six lies in the right tail. Differences of nine or ten are possible beyond the plotted range.](figure_12_1.svg)

[Vector figure](figure_12_1.svg)

[figure_12_1_predictive.csv](figure_12_1_predictive.csv) · [Related code](../../../scripts/chart_data.py)

Author’s exact joint beta-binomial prediction for two days of ten invitations, based on counts 6 and 0. The displayed scale ends at gap eight; gaps nine and ten carry very small positive mass. The two extra gap values (9–10) complete the probability distribution beyond its plotted range.

**Verification.** Decode point coordinates from SVG geometry and calibrate from printed tick labels.

