# Chapter 2 selected worked check

*Python Programming Fundamentals for Scientific Research* · Felix Larry Essilfie, PhD

## Practice lab · Counts in a partially observed household file

The unchanged practice cell produces the following output.

```text
Observed households 2; mean 5.00
```

The observed zero contributes to the denominator. Filtering by truth value retains only 10 and silently redefines the estimate as the mean among households reporting a positive purchase.

## Textbook exercise 2.11

Save the rate function in an importable module. Write a file-based caller for the five rows in the table. Test A, B, C and D separately; compare the reasons returned for C and D.

**Selected solution.** A returns 10000/3 pesewas, B returns exactly zero, C returns None and D raises ValueError. A file reader converts amount blanks to None after validating the header and sends valid integer amounts to the module. Assert the exception type for D and the returned object for C rather than relying on identical-looking printed blanks.

[Return to the exercise sheet](exercises.md).
