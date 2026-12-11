# Chapter 4. NumPy, SciPy, Linear Algebra, and Numerical Computation

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-4.1"></a>
## Equation 4.1. Reduced QR fit agrees with centered scalar slope

Section 4.2 · Mathematical statement.

$$
R\widehat b=Q^{\mathsf T}y.
$$

[TeX expression](equation_4_1.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-4.1"></a>
## Listing 4.1. Fit the designed line by QR and compare its residuals

Section 4.2 · Executable listing and recorded standard output.

[Expected console output](listing_4_1_output.txt)

[Related code](../../../chapters/04/listings/listing_4_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 4.1 from the release root.

```text
[3.0, 2.5] 2 1.5
```

<a id="eq-4.2"></a>
## Equation 4.2. Relative perturbation bounded at all three separations

Section 4.3 · Mathematical statement.

$$
\frac{\|\Delta x\|_2}{\|x\|_2}\leq\kappa_2(A)\frac{\|\Delta b\|_2}{\|b\|_2}.
$$

[TeX expression](equation_4_2.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="table-4.1"></a>
## Table 4.1. Sensitivity to the same measurement perturbation

Section 4.3 · Printed quantitative table.

[Table at publication precision](table_4_1.csv)

[Related code](../../../scripts/check_teaching_tables.py)

Original two-equation calibration. Two-norm condition numbers are rounded. The second input response increases by 0.000001.

**Verification.** Eigenvalue identities for trace/determinant and exact 2×2 linear solve.

<a id="eq-4.3"></a>
## Equation 4.3. Uniform square variance and MC standard error

Section 4.5 · Mathematical statement.

$$
\operatorname{MCSE}(\overline{U^2})=\sqrt{\frac{4}{45m}}.
$$

[TeX expression](equation_4_3.tex)

Mathematical expression as displayed in the numbered chapter section.

<a id="list-4.2"></a>
## Listing 4.2. Estimate the integral with a seeded random generator

Section 4.5 · Executable listing and recorded standard output.

[Expected console output](listing_4_2_output.txt)

[Related code](../../../chapters/04/listings/listing_4_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 4.2 from the release root.

```text
Mean=0.33400; estimated SE=0.00474
Theoretical SE=0.00471
```

