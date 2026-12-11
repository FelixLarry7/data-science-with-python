# Chapter 20 selected worked check

*Decision Trees, Random Forests, Gradient Boosting, and Ensemble Learning* · Felix Larry Essilfie, PhD

## Practice lab · Choose a subtree under an explicit cost

The unchanged practice cell produces the following output.

```text
1 29
2 22
4 24
```

The penalised criterion selects two leaves at a cost of four per leaf. The four-leaf tree saves six training loss units by adding two leaves; a cost of three per leaf makes those two candidates tie.

## Textbook exercise 20.11

Run Listing 20.1. Record the split sizes, maximum depths, minimum leaf sizes and number of iterations. Save predictions by original row number and show that the same 111 keys enter every MAE.

**Selected solution.** The common training and evaluation row counts are 331 and 111. Rounding the MAEs gives 45.36, 49.75, 45.80, 45.62 and 46.82. Retain the integer keys from te beside every predicted vector and compare key order before taking differences. The bagged and forest fits each average 50 trees and the boosted fit adds 50 depth-two learners. The stand-alone tree has depth at most three.

[Return to the exercise sheet](exercises.md).
