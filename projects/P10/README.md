# P10 · Marketing response and contact costs

Felix Larry Essilfie, PhD · Data Science with Python · First edition

Which prospects are predicted to subscribe before a call, and how does an assumed contact cost change ranking decisions? Use the chronologically ordered UCI Bank Marketing full file.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P10
```

Open build/projects/P10/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Chronological source microdata analysed; offline anonymous aggregates, value scenarios and a prospective pilot design supplied. Historical subscriptions among those called do not identify incremental subscriptions due to a call. A prospective comparison needs a valid no-call control or a justified alternative causal design.

Anonymous chronological counts and rank-band aggregates with tested raw-reader route. UCI Bank Marketing (CC BY 4.0). Source and transformations identified. Reader acquisition for the original full file.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
