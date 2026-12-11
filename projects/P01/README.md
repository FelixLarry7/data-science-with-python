# P01 · Ghana macroeconomic forecast

Felix Larry Essilfie, PhD · Data Science with Python · First edition

Can an autoregression improve one-year-ahead GDP-growth forecasts over a last-value or historical-mean baseline? Use Ghana’s annual WDI growth series, indicator NY.GDP.MKTP.KD.ZG.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P01
```

Open build/projects/P01/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Empirical analysis of a licensed frozen series. The annual series uses the retained revised vintage. The ten retrospective forecast targets do not reveal performance from the data releases available to a forecaster at the time.

World Bank’s 30 Ghana annual growth observations (1995–2024) in a reshaped CSV. CC BY 4.0 with World Bank attribution, series identifier and a statement of the transformations.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
