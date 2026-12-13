# Data Science with Python · Companion 1.0.1

Felix Larry Essilfie, PhD · MetricScholar Press Ltd. · First edition · 13 December 2026

## What changed

The 34 chapter pages list current printed and PDF page ranges. The exhibit directory contains revised figures, dated data citations, vector and matrix notation in TeX and plain-language readings of all 76 numbered equations.

Chapter 13 now distinguishes a genuinely exact fit from a change in the response unit when evaluating influence statistics. Project P08 handles all-yes and all-no sector margins with missing responses. Project P10 verifies its input archive before calculation. The Ghana and Mexico records identify the relevant source and reuse conditions. The Nigeria and Ghana project summaries distinguish results from public or constructed material and analyses requiring authorised source data.

The 49 numbered Python listings, the 34 laboratory notebooks and the expected numerical project outputs remain unchanged. Read the [version history](../CHANGELOG.md), [licence](../LICENSE) and [source terms](../data/metadata/source-rights.csv) alongside the material you use.

## Archiving and verification

The [companion website](https://felixlarry7.github.io/data-science-with-python/) provides the complete archive and SHA-256 digest. The source distribution can be reconstructed with `python scripts/package_release.py` in a fresh extraction. The manifest includes only the documented release files. A local change to any of them stops packaging.

The [earlier release, 1.0.0](https://doi.org/10.5281/zenodo.25098467) remains a separate record. The DOI of an earlier version does not identify 1.0.1. Cite the version you used and the original data providers. To compare a published Zenodo version DOI with the complete download, use the verifier with the actual DOI of that version.

```sh
python scripts/verify_publication.py --site https://felixlarry7.github.io/data-science-with-python/ --doi VERSION_DOI --source-zip dist/data-science-with-python-companion-v1.0.1.zip --out verification.json
```

The release metadata and licence accompany the source. The publisher's original companion code, notebooks and teaching materials are free to download and use in classrooms. All other rights are reserved. The individual terms and attribution notices for third-party datasets, software and fonts continue to apply.
