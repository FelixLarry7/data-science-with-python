# P03 · Borrower risk and calibration

Felix Larry Essilfie, PhD · Data Science with Python · First edition

Can pre-decision borrower variables rank credit risk, and how sensitive is calibration to the target base rate? Use the corrected historical South German Credit sample.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P03
```

Open build/projects/P03/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Corrected, licensed historical loan microdata analysed end to end. Historical German contracts support the stated held-out evaluation. Present applicants may have different risks, costs and data collection. Reweighted prevalence scenarios require the assumed transport conditions.

Unmodified corrected UCI loan archive; attribution and transformation notes. UCI archive under CC BY 4.0. The teaching package records the source and derived analytical changes.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
