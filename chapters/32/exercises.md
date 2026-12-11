# Chapter 32 exercises

*Automated Testing, Model Validation, Continuous Integration, and Computational Quality Assurance* · Felix Larry Essilfie, PhD

## Practice lab · An invariant for an aggregated rate

The first site records 1 event among 8 visits and the second 3 among 4. Build an assertion that tests whether an aggregated rate weights site rates by visits.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Construct a fixture where the two calculations agree and explain why that fixture would miss an erroneous denominator.

## Textbook exercise 32.11

Put the duplicate-address assertion in a test file. Run it on the six supplied address links, retain the nonzero result, then run it on a correctly reduced household-level table. Explain both outcomes.

## Practical assignment

Plant one wrong denominator that leaves the row count unchanged. Show which existing test still passes and add an invariant that detects the defect. Explain whether a failure justifies blocking release or investigating a legitimate data change.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
