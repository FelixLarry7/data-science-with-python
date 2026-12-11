# P09 · Customer segmentation and demand

Felix Larry Essilfie, PhD · Data Science with Python · First edition

Can stable customer segments inform aggregate weekly demand forecasts? Use UCI Online Retail II transaction dates, product, customer, quantities, returns and values.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P09
```

Open build/projects/P09/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Original transaction workbook analysed; anonymous fixed-roster aggregates and offline reproduction supplied. The online-retail comparison uses a specific retailer and fixed time windows. The paired bootstrap intervals include zero. Stock shortages and returns can change the relevant target in another operation.

Anonymous customer-group aggregates, pre-cutoff profiles, denominators and week-level totals. UCI Online Retail II (CC BY 4.0). Source and transformations identified. Readers can obtain the original workbook from UCI.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
