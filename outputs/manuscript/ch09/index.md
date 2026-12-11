# Chapter 9. Probability Theory, Random Variables, and Statistical Distributions

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-9.1"></a>
## Table 9.1. Expected composition of a hypothetical stream of 10,000 deliveries

Section 9.1 · Printed quantitative table.

[Table at publication precision](table_9_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Author’s probability model, scaled to 10,000 deliveries for ease of interpretation. The entries are expected counts.

**Verification.** Branch-count probability tree for 10,000 deliveries.

<a id="eq-9.1"></a>
## Equation 9.1. Binomial mass, expectation, variance

Section 9.2 · Mathematical statement.

$$
P(K=k)=\binom{n}{k}q^k(1-q)^{n-k},\quad k=0,\ldots,n.
$$

[TeX expression](equation_9_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-9.1"></a>
## Listing 9.1. Simulate the status and alarm together

Section 9.2 · Executable listing and recorded standard output.

[Expected console output](listing_9_1_output.txt)

[Related code](../../../chapters/09/listings/listing_9_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 9.1 from the release root.

```text
Alarms 5759, predictive value 0.3126
Analytical predictive value 0.3147
```

<a id="eq-9.2"></a>
## Equation 9.2. Positive predictive value

Section 9.3 · Mathematical statement.

$$
P(D\mid A)=\frac{\pi s}{\pi s+(1-\pi)f}.
$$

[TeX expression](equation_9_2.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="fig-9.1"></a>
## Figure 9.1. The base rate changes the meaning of a positive flag

Section 9.3 · Edition SVG and analytical chart data.

![Under fixed sensitivity 0.90 and false-alarm rate 0.04, the probability of a defect among alarms rises steeply with prevalence, reaching about 0.315 at prevalence 0.02.](figure_9_1.svg)

[Vector figure](figure_9_1.svg)

[figure_9_1_base-rate.csv](figure_9_1_base-rate.csv) · [Related code](../../../scripts/chart_data.py)

Author’s Bayes-rule computation for the designed seal reader; axes show proportions of deliveries. CSV probability fields use percent units.

**Verification.** Decode point coordinates from SVG geometry and calibrate from printed tick labels.

<a id="eq-9.3"></a>
## Equation 9.3. Covariance for two flags with common status

Section 9.4 · Mathematical statement.

$$
\operatorname{Cov}(A_1,A_2)=\pi(1-\pi)(s-f)^2.
$$

[TeX expression](equation_9_3.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-9.4"></a>
## Equation 9.4. Required trials at 0.1% event probability

Section 9.5 · Mathematical statement.

$$
N\geq\frac{1-p}{p r^2}.
$$

[TeX expression](equation_9_4.tex)

Mathematical expression as displayed in the numbered chapter section.

