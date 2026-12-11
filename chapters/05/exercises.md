# Chapter 5 exercises

*Data Structures, pandas, and Advanced Data Manipulation* · Felix Larry Essilfie, PhD

## Practice lab · Conservation when two tables share nonunique keys

Two transaction rows belong to household A, one to B. The right-hand roster contains two rows for A and three for B. Predict the join size.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Decide whether seven linked rows are appropriate for an estimate of household expenditure. List the key and grain you would need first.

## Textbook exercise 5.11

Convert the two-household panel from Section 5.2 to wide form and back. Preserve A's two observations and B's wave-one missing measurement, while excluding the absent B–2 key.

## Practical assignment

Give the join keys, the intended row grain, and a before-and-after accounting of distinct people and total represented weight. Trace one duplicated record to the group statistic it would distort.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
