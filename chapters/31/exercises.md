# Chapter 31 exercises

*Reproducible Research Architecture and Version-Controlled Python Projects* · Felix Larry Essilfie, PhD

## Practice lab · Order-sensitive and order-insensitive evidence

Two files contain the same keyed values in different orders. Construct a digest of a canonical serialisation with UTF-8 and newline separators.

1. Work out the expected result by hand and give its units or interpretation.
2. Run the practice cell in [lab.ipynb](lab.ipynb). Compare its output with your prediction.
3. Change the value attached to a key and rerun. When would preserving row order itself be part of the analytical contract?

## Textbook exercise 31.11

Create a separate environment for the two-record calculation. Record the interpreter, implementation, operating system, architecture, locked dependency declarations and exact execution command. Demonstrate which imports the calculation actually needs.

## Practical assignment

Give a collaborator a clean checkout and a command that recreates one figure. Have the collaborator alter one versioned input, identify the first changed intermediate product, and recover the previous result from its recorded release.

Submit the stated result, the exact comparison or calculation supporting it, and a condition that would limit its use.
