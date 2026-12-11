# Chapter 33 selected worked check

*Quarto, Jupyter, Scientific Reporting, and Research Publication* · Felix Larry Essilfie, PhD

## Practice lab · Rounding a displayed decomposition

The unchanged practice cell produces the following output.

```text
['33.4', '33.3', '33.3'] 100.0
```

The three exact shares are equal. One category receives the remaining tenth by the predeclared rule, yielding a consistent displayed total. The visible difference reflects display allocation alone.

## Textbook exercise 33.11

Run Listing 33.1 in a clean environment. Submit the command, extracted headline and a modified copy that retains the temporary HTML for inspection. Introduce an input-byte change and identify the first check that fails.

**Selected solution.** Run the extracted listing with the locked project's Python interpreter. The clean report reads “Channel A accounted for 3 of 5 distinct cases.” For a persistent copy, copy report.html to a named output directory inside the temporary-directory context after execution and before exit. Change r06 to r07 in the input literal and retain the declared digest. The SHA-256 check fails before a kernel is started even though that edit would leave every channel count unchanged.

[Return to the exercise sheet](exercises.md).
