# Chapter 15. Causal Inference, Experimental Design, and Policy Impact Evaluation

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-15.1"></a>
## Equation 15.1. Observed contrast, treatment effect and selection

Section 15.1 · Mathematical statement.

$$
E[Y\mid D=1]-E[Y\mid D=0]=\mathrm{ATT}+\{E[Y(0)\mid D=1]-E[Y(0)\mid D=0]\}.
$$

[TeX expression](equation_15_1.tex)

**In words.** Subtract the conditional mean of Y when D is zero from that when D is one. This difference equals A T T plus a second difference. The second difference is the conditional mean of Y of zero when D is one, minus its conditional mean when D is zero.

Mathematical expression as displayed in the numbered chapter section.

<a id="eq-15.2"></a>
## Equation 15.2. Identification by standardisation

Section 15.2 · Mathematical statement.

$$
E[Y(d)]=\int E[Y\mid D=d,X=x]\,dF_X(x).
$$

[TeX expression](equation_15_2.tex)

**In words.** The expectation of capital Y of d equals the integral of the expectation of Y given D equals d and X equals x, with respect to the distribution function F sub X of x.

Mathematical expression as displayed in the numbered chapter section.

<a id="list-15.1"></a>
## Listing 15.1. Recover a known effect under unequal enrolment

Section 15.2 · Executable listing and recorded standard output.

[Expected console output](listing_15_1_output.txt)

[Related code](../../../chapters/15/listings/listing_15_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 15.1 from the release root.

```text
0 14.0 30.0
1 17.0 30.0
Raw difference 7.0
```

<a id="eq-15.3"></a>
## Equation 15.3. Difference in differences

Section 15.3 · Mathematical statement.

$$
\widehat\tau_{\mathrm{DiD}}=(\bar Y_{11}-\bar Y_{10})-(\bar Y_{01}-\bar Y_{00}).
$$

[TeX expression](equation_15_3.tex)

**In words.** The difference in differences estimate tau hat equals Y bar sub one one minus Y bar sub one zero, less the difference between Y bar sub zero one and Y bar sub zero zero.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-15.1"></a>
## Table 15.1. Outcome score before and after a constructed district rollout

Section 15.3 · Printed quantitative table.

[Table at publication precision](table_15_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Original teaching means in score units. Columns refer to stable groups with a common measurement instrument.

**Verification.** Difference of consecutive treatment-control gaps.

<a id="eq-15.4"></a>
## Equation 15.4. Uptake and outcome contrasts under two-way switching

Section 15.5 · Mathematical statement.

$$
\Delta_D=p_c-p_d,\qquad \Delta_Y=p_c\tau_c-p_d\tau_d.
$$

[TeX expression](equation_15_4.tex)

**In words.** Capital delta sub D equals p sub c minus p sub d. Capital delta sub Y equals p sub c times tau sub c minus p sub d times tau sub d.

[Related code](../../../chapters/15/listings/listing_15_2.py)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-15.2"></a>
## Listing 15.2. Stress-test the local effect against two-way switching

Section 15.5 · Executable listing and recorded standard output.

[Expected console output](listing_15_2_output.txt)

[Related code](../../../chapters/15/listings/listing_15_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 15.2 from the release root.

```text
Defier share 0.00: complier effect [0.200, 0.200]
Defier share 0.05: complier effect [0.029, 0.314]
Defier share 0.10: complier effect [-0.100, 0.400]
```

