# Chapter 3 selected worked check

*Advanced Python Programming and Research Software Engineering* · Felix Larry Essilfie, PhD

## Practice lab · A linkage error that survives a count check

The unchanged practice cell produces the following output.

```text
True True ['a', 'b']
```

Both row counts and sums pass even though both assignments are wrong. Comparing the key sets and then comparing values by key exposes the loss of identity.

## Textbook exercise 3.11

Write a function that derives weekly household rates from rows A and B without modifying them. Add a test that compares nested input values with a snapshot taken before the call.

**Selected solution.** Construct an immutable tuple of Interview records, snapshot their field values, and map the pure rate function over them. A and B return 20 and 10. If the input instead contains nested dictionaries, retain a deep value snapshot or compare a canonical serialisation before and after; a shallow copy can share the altered nested object.

[Return to the exercise sheet](exercises.md).
