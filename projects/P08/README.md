# P08 · Food hardship and vulnerability

Felix Larry Essilfie, PhD · Data Science with Python · First edition

Which households report a specified food hardship in Nigeria’s longitudinal phone survey? Use a documented food-security round and a comparable round only if wording and denominators match.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P08
```

Open build/projects/P08/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Published phone-file aggregates, official independent subgroup benchmarks and constructed nonresponse sensitivity; controlled-input pathway supplied. The two phone-file denominators cover determinate responses under different module and selection rules. National prevalence, within-household change and weighted subgroup risk require the eligible microdata and design variables.

Public item and sector counts, independent face-to-face comparators and a constructed missing-outcome example. Official records supply aggregate facts only. No individual phone survey rows are distributed.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
