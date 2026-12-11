# P12 · Ghana LEAP 1000 policy evaluation

Felix Larry Essilfie, PhD · Data Science with Python · First edition

What is the local effect of crossing the documented eligibility-score threshold on a prespecified household outcome? Start from the 2015 and 2017 LEAP 1000 guides and authorized files.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P12
```

Open build/projects/P12/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Ghana published panel-DID evidence and sensitivity; separate Mexican PROGRESA child-file reanalysis; private Ghana threshold computation demonstrated only on a synthetic test. Ghanaian results reconstruct published panel comparisons and assumptions. No Ghanaian household threshold effect was estimated. The plotted Mexican results use group moments in a distinct experiment and cannot identify a LEAP effect.

Cited Ghana tables, original summaries of the five waves of the Mexican replication data as specified in the project, and a private-input Ghana RD program. No restricted Ghana data, Mexican child identifiers or village-level records are distributed. The Mexican replication deposit specifies CC BY 4.0 with credit to Lee and Shaikh.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
