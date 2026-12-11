# Chapter 1 selected worked check

*Introduction to Data Science, Statistical Reasoning, and the Python Research Ecosystem* · Felix Larry Essilfie, PhD

## Practice lab · Averaging growth through a contraction

The unchanged practice cell produces the following output.

```text
Arithmetic mean 2.5%; total change 0.0%
```

Starting from 100, output rises to 125 and returns to 100. The arithmetic mean characterises the two annual rates; the product of growth factors determines cumulative growth.

## Textbook exercise 1.11

Encode the Ghana question as a Python record with keys for country, indicator, unit, years, aggregation, release, and decision use. Write an assertion rejecting a record without an observation unit.

**Selected solution.** A suitable record uses country GHA, indicator real GDP growth, unit percentage change for one country-year, period 2019–2022, and aggregation equal-weight arithmetic mean. Record the fixed Ghana table and its display precision. An assertion can require that unit is a non-empty string and that the supplied year keys are exactly the four expected years.

[Return to the exercise sheet](exercises.md).
