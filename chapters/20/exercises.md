# Chapter 20 exercises

*Decision Trees, Random Forests, Gradient Boosting, and Ensemble Learning* · Felix Larry Essilfie, PhD

## Practice lab · Choose a subtree under an explicit cost

Compare a root, a two-leaf tree and a four-leaf tree. Their training sums of squared residuals are 25, 14 and 8. Each leaf carries a cost of four loss units.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Find the smallest positive penalty at which the two-leaf and four-leaf trees tie. Then compare the one-leaf tree at that penalty.

## Textbook exercise 20.11

Run Listing 20.1. Record the split sizes, maximum depths, minimum leaf sizes and number of iterations. Save predictions by original row number and show that the same 111 keys enter every MAE.

## Practical assignment

Change one tree-control parameter at a time on a fixed set of splits. Record how flexible the base learners become and whether their held-out errors move together. Use paired case errors to support any preference between ensembles.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
