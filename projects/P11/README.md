# P11 · Beneficiary targeting under a budget

Felix Larry Essilfie, PhD · Data Science with Python · First edition

At a fixed coverage budget, how do transparent asset rules compare with a trained poverty proxy in a simulated cohort? What would validation against GLSS7 require? Define welfare separately and use only pre-application features.

## Run the project

From the repository root in the locked environment, run:

```sh
python scripts/rebuild_case.py P11
```

Open build/projects/P11/report/index.html. Its figure and accessible data table are generated from the newly computed output. The report links every analytical output. The default runner compares their digests with the edition and stages outputs in a fresh directory before making them available. Use --output DIRECTORY for an alternative destination.

## Evidence and access

Executed, geographically blocked synthetic targeting comparison and appeals-capacity simulation. Ghana applicant and GLSS7 performance are unmeasured. The population, welfare labels, geography and operating costs are simulated. No Ghana household targeting accuracy or realised programme cost is estimated. An empirical validation requires independently observed authorised records.

Edition-created synthetic cohorts and an optional private-file adapter. Only aggregate scores and decisions shipped. Original code and simulation. GSS material is cited as context. Protected GLSS7 households and real applicants are excluded.

[Project sources and permissions](sources-and-permissions.csv) · [Variable dictionary](variables.csv) · [Decision brief (PDF)](decision-brief.pdf) · [Decision brief (HTML)](decision-brief.html) · [Run the original analysis](run.py)

The original analysis provides additional options where supported. See its --help output and the project-specific acquisition or methods notes. Keep any separately obtained record-level data in the environment permitted by its custodian.
