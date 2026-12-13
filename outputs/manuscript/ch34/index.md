# Chapter 34. Complete End-to-End Data Science Project and Professional Deployment Framework

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="eq-34.1"></a>
## Equation 34.1. Synthetic household poverty probability

Section 34.2 · Mathematical statement.

$$
p=\frac{1}{1+\exp[-(-2.45+0.32c+r+0.016t+u)]}.
$$

[TeX expression](equation_34_1.tex)

**In words.** p equals one divided by a denominator formed as follows. Add one to the exponential of the negative of the quantity minus two point four five plus zero point three two times c plus r plus zero point zero one six times t plus u.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-34.1"></a>
## Table 34.1. Household and outcome reconciliation before fitting

Section 34.2 · Printed quantitative table.

[Table at publication precision](table_34_1.csv)

[capstone_results.json](../../../projects/P11/outputs/capstone_results.json) · [Related code](../../../projects/P11/run.py)

Original synthetic draws from fixture 3411. Counts are households. Weights are artificial household units.

**Verification.** Independent PCG64 draws, weighted Newton–Raphson logistic fit, counter-based tabulation, full/influence calculations.

<a id="list-34.1"></a>
## Listing 34.1. Resolve a capacity boundary and reconcile weighted errors

Section 34.2 · Executable listing and recorded standard output.

[Expected console output](listing_34_1_output.txt)

[Related code](../../../chapters/34/listings/listing_34_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 34.1 from the release root.

```text
Weighted exclusion 0.455
Weighted inclusion 0.250
```

<a id="eq-34.2"></a>
## Equation 34.2. Weighted decision loss

Section 34.3 · Mathematical statement.

$$
L=\frac{3FN_w+FP_w}{\sum_i w_i}.
$$

[TeX expression](equation_34_2.tex)

**In words.** Capital L equals three times the weighted false negative count plus the weighted false positive count, all divided by the sum over i of w sub i.

Mathematical expression as displayed in the numbered chapter section.

<a id="table-34.2"></a>
## Table 34.2. Performance at equal numbers of invitations

Section 34.3 · Printed quantitative table.

[Table at publication precision](table_34_2.csv)

[budget_comparison.csv](../../../projects/P11/outputs/budget_comparison.csv) · [Related code](../../../projects/P11/run.py)

Original held-out calculation on six synthetic areas. Rates use weighted poor and invited denominators, respectively. Loss is measured in illustrative error-cost units per household-weight unit.

**Verification.** Independent PCG64 draws, weighted Newton–Raphson logistic fit, counter-based tabulation, full/influence calculations.

<a id="table-34.3"></a>
## Table 34.3. Settlement group audit at thirty invitations

Section 34.4 · Printed quantitative table.

[Table at publication precision](table_34_3.csv)

[settlement_at_30.csv](../../../projects/P11/outputs/settlement_at_30.csv) · [Related code](../../../projects/P11/run.py)

Original held-out simulation. Exclusion denominators are 14.5 urban and 32.0 rural positive-weight units. Inclusion denominators are the invited weight in each group and rule.

**Verification.** Independent PCG64 draws, weighted Newton–Raphson logistic fit, counter-based tabulation, full/influence calculations.

