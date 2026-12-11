# Chapter 18 exercises

*Feature Engineering, Preprocessing Pipelines, and Data Leakage Prevention* · Felix Larry Essilfie, PhD

## Practice lab · Filter on the time a value became visible

A value describes conditions on day 3 but is posted on day 8. A second record describes day 6 and is posted on day 6. A decision on day 7 can only use records already visible.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Repeat for day 9 and identify the winning record by effective date. Explain which check blocks future postings.

## Textbook exercise 18.11

Fit a prediction pipeline incorporating Listing 18.1's imputer, scaler and encoder using four supplied rows with outcomes 0,1,1,0. Score both unfamiliar applications and record the feature names, vectors and unknown-level behaviour.

## Practical assignment

Build three records that differ only in the date on which a feature became available. Write the value that production could see at the prediction instant for each record, then compare it with the retrospective join.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
