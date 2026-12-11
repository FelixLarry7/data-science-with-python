# Chapter 18. Feature Engineering, Preprocessing Pipelines, and Data Leakage Prevention

[All chapter exhibits](../README.md) · [Source references](../sources.csv)

<a id="table-18.1"></a>
## Table 18.1. An availability audit for decisions made before contact

Section 18.1 · Qualitative decision matrix.

[Table at publication precision](table_18_1.csv)

Original audit of a constructed allocation clock. The Portuguese campaign dictionary motivates the distinction between current-call duration and historical contact information (Moro et al., 2014).

**Verification.** Event-time counterexample: outcome and completion follow assignment.

<a id="list-18.1"></a>
## Listing 18.1. Inspect two transformations of a newly arrived application

Section 18.2 · Executable listing and recorded standard output.

[Expected console output](listing_18_1_output.txt)

[Related code](../../../chapters/18/listings/listing_18_1.py)

Edition listing. Run python scripts/run_chapter.py --listing 18.1 from the release root.

```text
['b__balance', 'c__channel_app', 'c__channel_branch']
[[0.    0.    0.   ]
 [4.243 0.    1.   ]]
```

<a id="list-18.2"></a>
## Listing 18.2. Compare the same communities with and without a future fee

Section 18.3 · Executable listing and recorded standard output.

[Expected console output](listing_18_2_output.txt)

[Related code](../../../chapters/18/listings/listing_18_2.py)

Edition listing. Run python scripts/run_chapter.py --listing 18.2 from the release root.

```text
0.25 0.1875
0.0 0.0
```

