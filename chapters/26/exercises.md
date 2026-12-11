# Chapter 26 exercises

*Data Science Applications in Finance, Banking, and Investment Analysis* · Felix Larry Essilfie, PhD

## Practice lab · Tail averages at a probability atom

A constructed loss distribution assigns probabilities 0.92, 0.06 and 0.02 to losses of 0, 5 and 20. For the worst 5% of probability mass include the whole mass at loss 20 and just enough mass at loss 5 to fill the tail.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Compare this estimate with conditioning on all losses at least 5. Why do the two tail averages differ?

## Textbook exercise 26.11

Reproduce the seeded 600/200/200 credit split and the three-variable fit using the companion script. Submit the five calibration rows, the test Brier scores before and after recalibration, and an interpretation of the largest absolute bin discrepancy.

## Practical assignment

Retain a chronology of each forecast threshold and realised loss. Report the number of violations and the distribution of their timing. Distinguish a low average loss from evidence that losses are limited in the tail.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
