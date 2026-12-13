# P04 · Investment risk through time

Felix Larry Essilfie, PhD · Data Science with Python · First edition

How well do rolling historical risk estimates anticipate subsequent portfolio losses? Use dated monthly value-weighted industry portfolio returns from Kenneth French’s Data Library.

**Checking the data vintage.** The edition uses the September 2026 CRSP release (202609). A current download can contain historical revisions. Check the input checksum and the `edition_archive` field in `outputs/audit.json`. If the field is false, report a new-vintage sensitivity analysis separately from the edition result.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P04
```

Open build/projects/P04/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Original empirical backtest of a reader-acquired returns archive. The distributed default reprocesses original diagnostic aggregates. The offline route reconstructs summaries from analysis diagnostics. Re-estimating rolling forecasts from raw returns requires the specified Kenneth French archive. Dated breaches are dependent observations.

Original diagnostic aggregates, block sums and counts for dated returns; raw archive omitted. Primary source is accessible. No raw French industry returns are redistributed. Readers obtain the matching source vintage from the provider to re-estimate from returns.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
