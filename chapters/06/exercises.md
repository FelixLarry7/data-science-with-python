# Chapter 6 exercises

*Data Acquisition, Databases, SQL, and Reproducible Data Pipelines* · Felix Larry Essilfie, PhD

## Practice lab · An as-of revision

The same reference year has two releases. A forecast issued on day 12 can use only values whose publication day is at most 12.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Move the cutoff forward by four days. Distinguish changes caused by an additional observation from changes caused by a revision.

## Textbook exercise 6.11

Build a country-year series table and unit dimension with a constrained join in Python and SQLite. Record row and distinct-key counts before and after extraction.

## Practical assignment

Interrupt the load after staging one batch and repeat it from the same input. Compare the key set, value total and audit record with a single successful load. Explain how you would detect a changed source under an old filename.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
