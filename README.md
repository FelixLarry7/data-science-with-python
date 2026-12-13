# Data Science with Python
## Statistical Foundations, Machine Learning, and Real-World Applications

First edition · Felix Larry Essilfie, PhD · MetricScholar Press Ltd. · Companion 1.0.1

Use this companion with the 462-page first-edition print layout. The [chapter locators](reproducibility/print-locators.csv) match printed folios with PDF positions. Each chapter has a Jupyter notebook, numbered Python examples, reader practice and a worked check. Twelve projects pair an analytical question with a report, accessible graphic and machine-readable results. The original companion is free to download and use in the classroom. All other rights are reserved. Third-party terms appear alongside their assets.

### Start with a chapter

1. Extract the entire source ZIP. Open a terminal in the folder containing this README.
2. With CPython 3.12 and uv installed, run **uv sync --frozen**.
3. Run **uv run python scripts/run_chapter.py 10**. The runner checks the listing source and compares the entire output to the edition benchmark.
4. Open **chapters/10/lab.ipynb** with the project's Python environment, complete **exercises.md** and use **worked-check.md** to check your reasoning.

To run only the unequal-probability sampling example, use **uv run python scripts/run_chapter.py --listing 10.2**. It reproduces a design variance of 16. Treating the three selection indicators as independent would give 200.

### Rebuild an applied project

Use **uv run python scripts/rebuild_case.py P01 --output build/ghana-growth**. Open **build/ghana-growth/report/index.html** for the result and inspect the associated files under **outputs/**. Project IDs run from P01 through P12. Each folder documents the analytical population, the data used, the historical cutoffs or constructed inputs, and the limits of interpretation.

### Find an output

- **reproducibility/exhibits.csv** identifies all 183 numbered manuscript exhibits. **outputs/manuscript/** contains chapter-level material.
- **reproducibility/listing-results.json** contains the frozen source hashes and expected output for 49 numbered listings. **reproducibility/project-output-sha256.json** gives independent file-identity targets for the 61 default project outputs.
- **REPRODUCIBILITY.md** gives the environment and complete test commands. **data/metadata/** describes provider access conditions and attribution.
- **CITATION.cff** gives the edition citation. **LICENSE** records the publisher's terms. **archive/** contains the release and permanent-record instructions.

### Build and read the website

A published site should serve the version that corresponds to these files. To build locally from an extracted source ZIP, place the original ZIP outside the extracted directory, then run **uv run python website/build_site.py --out ../reader-site --archive /path/to/data-science-with-python-companion-v1.0.1.zip**. From a separate process, run **python -m http.server 8000 --bind 127.0.0.1 --directory ../reader-site** and open the local address printed by Python. A static-site download needs only the local HTTP server.

For errata, report the edition, resource ID, command and observed result to books@metricscholar.com. Keep private records in the custodian-approved environment.
