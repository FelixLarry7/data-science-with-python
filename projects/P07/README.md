# P07 · Crop productivity and adoption

Felix Larry Essilfie, PhD · Data Science with Python · First edition

How does reported yield differ by a documented input-adoption measure in Nigeria’s GHS Panel Wave 4? Match planting and harvest modules at the plot–crop level.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P07
```

Open build/projects/P07/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Published GHS statistics, dictionary counts and an area sensitivity exercise. A plot-level rerun requires authorised linked microdata. Published planting and harvest margins do not determine the matched plot sample. The two area measurements in this comparison come from four constructed communities. Estimating the Nigerian seed-adoption contrast requires authorised linked plot records.

Public Nigerian report figures, dictionary counts and eight constructed maize plots. Official sources are cited. No protected GHS plot or household records are distributed. Conditional raw mode requires a lawfully obtained extract.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
