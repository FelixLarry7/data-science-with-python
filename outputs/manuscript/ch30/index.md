# Chapter 30. Public Policy, Social Protection, and Programme Evaluation

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="list-30.1"></a>
## Listing 30.1. Audit two allocation rules at six represented places

Section 30.2 · Executable listing and recorded standard output.

[Expected console output](listing_30_1_output.txt)

[Related code](../../../chapters/30/listings/listing_30_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 30.1 from the release root.

```text
Incumbent coverage 50% inclusion 16.7%, exclusion 50%
Fitted coverage 60% inclusion 0.0%, exclusion 40%
```

<a id="table-30.1"></a>
## Table 30.1. Illustrative household allocation at identical weighted coverage

Section 30.2 · Printed quantitative table.

[Table at publication precision](table_30_1.csv)

[Related code](../../../chapters/30/listings/listing_30_1.py)

Original eight-profile teaching register representing 16 households. Each rule uses six places. No GLSS7 household records enter these calculations.

**Verification.** Expand profiles to 16 distinct, unit-cost synthetic places and allocate exactly six.

<a id="table-30.2"></a>
## Table 30.2. Published consumption evidence and aggregate reconstruction

Section 30.4 · Printed quantitative table.

[Table at publication precision](table_30_2.csv)

[Related code](../../../chapters/30/listings/listing_30_2.py)

Group means from the endline report, Table 4.4.1 (p. 57), in constant Greater Accra August 2017 prices (Ghana LEAP 1000 Impact Evaluation Team, 2018). Differences are the author's arithmetic on reported means. The four published group means permit an unadjusted difference-in-differences. The report supplies a separate adjusted estimate and uncertainty from its study design.

**Verification.** Compare reported values to the source edition.

<a id="fig-30.1"></a>
## Figure 30.1. Real monthly consumption in the Ghana LEAP 1000 study

Section 30.4 · Edition SVG and analytical chart data.

![Monthly consumption per adult equivalent fell from 113.160 to 82.295 constant Ghana cedis in the treatment group and from 120.581 to 81.194 in the comparison group. The unadjusted difference in changes is 8.522 cedis.](figure_30_1.svg)

[Vector figure](figure_30_1.svg)

[figure_30_1_consumption.csv](figure_30_1_consumption.csv) · [Related code](../../../scripts/chart_data.py)

Group means reported in the Ghana LEAP 1000 endline evaluation (Ghana LEAP 1000 Impact Evaluation Team, 2018). Nominal group labels follow the evaluation. Values are real monthly GH¢ per adult equivalent in Greater Accra August 2017 prices.

**Verification.** Interpolate y coordinates using labelled 120 and 80 cedi gridlines.

<a id="list-30.2"></a>
## Listing 30.2. Reconstruct Ghana's published two-wave consumption comparison

Section 30.4 · Executable listing and recorded standard output.

[Expected console output](listing_30_2_output.txt)

[Related code](../../../chapters/30/listings/listing_30_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 30.2 from the release root.

```text
Difference of changes 8.522
Published adjusted value 8.466
Normal limits 2.78 14.15
T retained 93.9%
C retained 92.8%
```

