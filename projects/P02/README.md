# P02 · Household poverty and welfare

Felix Larry Essilfie, PhD · Data Science with Python · First edition

What are the headcount, depth and severity of poverty in Ghanaian households and persons? Use GLSS7 welfare aggregates, household weights, size, poverty lines and geographic price conventions.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P02
```

Open build/projects/P02/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Published Ghana survey aggregates and direct headcount interval; constructed threshold experiment and optional household-file estimator. The Ghana result uses published person-weighted statistics. The threshold experiment uses a constructed fixture. Replicating household-level Ghana estimates or Nigerian welfare measures requires authorised microdata and compatible welfare definitions.

Cited public Ghana survey estimates, confidence limits and four constructed households. Published factual aggregates and original teaching data/code. GLSS7 household files require the provider’s authorised route.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
