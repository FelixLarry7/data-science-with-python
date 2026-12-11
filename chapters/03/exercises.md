# Chapter 3 exercises

*Advanced Python Programming and Research Software Engineering* · Felix Larry Essilfie, PhD

## Practice lab · A linkage error that survives a count check

Two files give different values to the same people, yet their row counts, value sums and unordered sets of values agree.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Add a third unchanged key. Design an assertion that separately identifies invalid keys and changed values.

## Textbook exercise 3.11

Write a function that derives weekly household rates from rows A and B without modifying them. Add a test that compares nested input values with a snapshot taken before the call.

## Practical assignment

Use two small files with one repeated identifier in each. Predict the number of linked rows on paper before running a join. Include one test that would catch a wrong match even if the output row count stayed the same.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
