# P06 · Healthcare utilization and coverage

Felix Larry Essilfie, PhD · Data Science with Python · First edition

How does annual office-based use differ by insurance group in MEPS HC-243, after standardization for prespecified case-mix variables?

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P06
```

Open build/projects/P06/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Public-use survey microdata analysed. The companion contains original aggregate cell statistics, four estimators and design-based uncertainty. The age–sex-adjusted visit contrast is descriptive. Unmeasured differences among insurance groups prevent a causal interpretation. Source-mode uncertainty calculations require the matching MEPS public-use file.

Original aggregate sufficient statistics and survey uncertainty results; provider file omitted. MEPS public-use conditions apply, including confidentiality protections. The companion distributes original summaries and code.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
