# Chapter 27 selected worked check

*Public Health, Epidemiology, and Health Economics Applications* · Felix Larry Essilfie, PhD

## Practice lab · Direct standardisation on one common age mix

The unchanged practice cell produces the following output.

```text
0.18
0.28
```

Both margins use a common synthetic age distribution. Their difference compares age-specific outcome profiles without the groups' different age compositions. Other factors, eligibility and measurement can still differ.

## Textbook exercise 27.11

Rebuild the person-level NHANES join and verify the successive total, examined, adult-examined and paired-reading counts. For MEPS verify unique annual identifiers, the positive-weight count and the working-age group totals. Submit the audit and identify one error each count could detect.

**Selected solution.** The NHANES sequence is 9,254 demographics, 8,704 examinations, 5,533 examined adults and 4,863 with paired readings. The exam weight and status must both match the intended component. An inner join at the outset loses the full demographics count; treating component records as valid readings inflates the paired count. MEPS gives 22,431 unique records, 21,747 positive annual weights and 12,201 eligible working-age adults. Coverage group counts are 8,242, 2,638 and 1,321. An age restriction based on the wrong year can fail the last checks while leaving the unique count intact.

[Return to the exercise sheet](exercises.md).
