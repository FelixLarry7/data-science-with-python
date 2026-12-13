# Reproduce the first-edition companion

Use the root of the extracted companion as your working directory. Source and output paths below are relative to that directory. Initial package installation requires an internet connection or a complete uv package cache. The edition was tested with CPython 3.12.16, Linux x86-64 and Quarto 1.8.27. Python dependencies, including Quarto, nbclient and the Jupyter kernel, are resolved by the supplied lock. The project metadata version is 1.0.1; the third-party package resolution is inherited from the verified textbook edition.

| Task | Command |
|---|---|
| Install | uv sync --frozen |
| Verify distributed files | uv run python scripts/validate_release.py |
| Check numerical and integrity cases | uv run pytest -q |
| Rebuild one chapter | uv run python scripts/run_chapter.py 13 |
| Rebuild all listings | uv run python scripts/run_chapter.py --all |
| Execute the 34 notebooks and compare all 83 outputs | uv run python scripts/check_notebooks.py --jobs 4 --report build/notebook-execution.json |
| Rebuild one project's report, chart and numerical tables | uv run python scripts/rebuild_case.py P06 --output build/P06 |
| Acquire an approved public archive | uv run python scripts/fetch_credit.py --out build/downloads/south_german_credit.zip |
| Test the same procedure using the distributed copy | uv run python scripts/fetch_credit.py --from-local projects/P03/data/south_german_credit.zip --out build/credit-copy.zip |
| Render the reader site with all downloads | uv run python website/build_site.py --out ../reader-site --archive /path/to/data-science-with-python-companion-v1.0.1.zip |

Run from a new destination when comparing against your own modified results. The project runner stages its calculations in a temporary directory and publishes them only after their hashes agree with the frozen edition. The fetch procedure verifies a full archive before installing it. The credit archive is distributed with its CC BY 4.0 attribution notice. Other providers' data have their own access arrangements.

The numbered examples run in separate, single-threaded Python processes. The default readers use the frozen public data, permitted aggregates or identified synthetic fixtures. Five original Ghanaian or Nigerian empirical targets have permission or linkage limitations; their scope is explained project by project. Keep confidential inputs outside the checkout. The Mexico analysis in P12 is a distinct historical analysis, not an estimate of a Ghanaian eligibility-threshold effect.

To test the specific release source used for a published DOI, use the version verification procedure in archive/RELEASE.md. The source ZIP and the rendered site are different artifacts; the site is built from the verified source manifest and includes a download of the source ZIP.
