# Chapter 29 selected worked check

*Business Analytics, Customer Intelligence, and Commercial Decision-Making* · Felix Larry Essilfie, PhD

## Practice lab · Inventory when underage and overage costs differ

The unchanged practice cell produces the following output.

```text
Order 0: expected cost 4.4
Order 1: expected cost 1.4
Order 2: expected cost 0.9
```

At the given costs, ordering two minimizes expected loss despite a mean demand of only 1.1. The quantile rule targets the relative cost of shortages and surplus, with whole-unit decisions evaluated on their feasible grid.

## Textbook exercise 29.11

Program an origin snapshot from these identified sales, expressed as (week, customer, invoice, units, gross pounds): (9,A,1,2,12), (10,A,2,3,18), (10,B,3,1,25), (11,A,4,5,30), (11,C,5,2,16). At the start of week 11 construct RFM and both segments, reconcile realised week-11 demand and make a seasonal forecast if week −41 demand was six.

**Selected solution.** Restrict input rows to weeks below 11 for feature construction. A's latest eligible week is 10, so R=1, F=2 distinct invoices and M=£30. B has R=1, F=1 and M=£25. A is regular and B occasional. The week-11 target attributes five units to A, zero to B and two to the remainder through C. Gross is seven. The seasonal forecast is six because the target and seasonal reference are 52 weeks apart. Including A's week-11 invoice in the grouping would change a feature using target information even though the final class happens to stay regular.

[Return to the exercise sheet](exercises.md).
