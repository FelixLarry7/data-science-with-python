# Chapter 25 selected worked check

*Python Data Science for Economic Research and Development Economics* · Felix Larry Essilfie, PhD

## Practice lab · Why a household average differs from a person average

The unchanged practice cell produces the following output.

```text
Households 0.50; people 0.25
```

One of two households is poor. Two of eight people live in that household. If selection probabilities differ, the household design weights also enter both the household totals and the represented person totals.

## Textbook exercise 25.11

Read ch25_ghana_wdi.csv. Assert thirty unique consecutive years from 1995 and confirm its indicator and country against the source note. Construct a four-key teaching welfare master and test a one-to-one join after aggregating a roster with member counts 1, 4, 2 and 3. Deliberately duplicate a household record and report which assertion stops the join.

**Selected solution.** A valid sequence has thirty unique integer years with successive differences of one, and a unique GHA/NY.GDP.MKTP.KD.ZG series in the original indicator table. Aggregate roster rows by the four household identifiers to counts 1, 4, 2 and 3 before the join. An outer key comparison must identify unmatched households on either side. Validate a one-to-one merge at the household level, then generate person mass as the product of weight and member count. A duplicate welfare key fails the cardinality check even if the duplicate's value equals its source.

[Return to the exercise sheet](exercises.md).
