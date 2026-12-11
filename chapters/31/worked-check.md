# Chapter 31 selected worked check

*Reproducible Research Architecture and Version-Controlled Python Projects* · Felix Larry Essilfie, PhD

## Practice lab · Order-sensitive and order-insensitive evidence

The unchanged practice cell produces the following output.

```text
False True
```

Byte identity changes after an ordering change. A specified key-sorted representation can preserve semantic identity when order has no substantive meaning. A temporal sequence can make order material.

## Textbook exercise 31.11

Create a separate environment for the two-record calculation. Record the interpreter, implementation, operating system, architecture, locked dependency declarations and exact execution command. Demonstrate which imports the calculation actually needs.

**Selected solution.** Python's standard library is sufficient for the listing. A report can obtain the exact interpreter from sys.version, the implementation and machine from platform, and the installed package list separately. A statement that the script worked on a laptop omits both its starting state and the executable that ran it.

[Return to the exercise sheet](exercises.md).
