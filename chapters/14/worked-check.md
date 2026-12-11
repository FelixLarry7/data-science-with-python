# Chapter 14 selected worked check

*Generalized Linear Models, Classification Inference, and Count Data* · Felix Larry Essilfie, PhD

## Practice lab · Change exposure while holding the rate fixed

The unchanged practice cell produces the following output.

```text
[0.96, 1.92]
```

With the offset coefficient fixed at one, doubling exposure doubles the expected count. A free coefficient imposes no such proportionality, changing the model and the meaning of comparisons across exposure times.

## Textbook exercise 14.11

Reproduce the four fits in Listing 14.1. Record sample size, link, coefficients, convergence and observation-time convention. Introduce a constant twelve-month exposure in the count models and reconcile the change in intercept and fitted count.

**Selected solution.** The shared sample has 20,190 records. The link-scale plan coefficients are approximately −0.3671, −0.2241, −0.1919 and −0.1919. All four fits converge. Unit exposure gives a count per record. Adding a constant log-offset of log(12) subtracts log(12) from the intercept and leaves the plan slope and fitted counts unchanged.

[Return to the exercise sheet](exercises.md).
