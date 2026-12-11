# P05 · Population blood pressure

Felix Larry Essilfie, PhD · Data Science with Python · First edition

How does measured elevated blood pressure vary by age group among US adults in the 2017–2018 examination sample? Link NHANES BPX_J with its matching demographics by participant ID.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P05
```

Open build/projects/P05/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Public-use survey microdata analysed; original aggregate evidence and analysis code supplied. The paired NHANES comparison describes measured systolic thresholds at the examination. Missing examinations and the measurement rule affect interpretation. Diagnosis of hypertension requires other clinical evidence.

Original aggregate estimates and design covariances, codebook and official file links. NCHS public-use terms apply; the package ships original summaries and code. Readers obtain public-use XPT components separately.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
