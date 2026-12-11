# First-edition publication record

**Title** · Data Science with Python: Statistical Foundations, Machine Learning, and Real-World Applications
**Author** · Felix Larry Essilfie, PhD
**Publisher** · MetricScholar Press Ltd. · **Imprint** · MetricScholar
**Tag** · v1.0.0 · **Companion version** · 1.0.0
**Rights** · Free download and classroom use of MetricScholar original code, notebooks and teaching materials; other rights reserved. Third-party licences remain item-specific.

## GitHub and the downloadable resource

Use the publisher-authorised repository for this title. In the publisher's handoff, companion-history.bundle carries the precise source commit, main branch and annotated tag. A clone obtained from that bundle can be pushed to the new empty repository without changing the tag. Avoid creating a separate initial commit when creating the remote. In repository settings, the GitHub Pages build source must be GitHub Actions for this workflow. Push main, then v1.0.0. The tagged workflow installs the pinned environment, checks the original inputs and outputs, creates the version ZIP, renders the site and attaches the ZIP and its digest to a GitHub release. Its final Pages job returns the actual landing URL.

The public source archive is generated with **python scripts/package_release.py --tag v1.0.0 --out dist/data-science-with-python-companion-v1.0.0.zip** from a Git checkout containing the annotated tag. It is made from the tagged tree, independent of subsequent edits in the working directory. A download without the Git history still runs all learning resources.

## Zenodo

Deposit the exact tagged companion ZIP manually as a new public software record in the publisher’s Zenodo account. Enter the creator, version, title and description in record-metadata.json. Remove the default CC BY 4.0 record-wide licence. Use “Add custom” and enter the title “MetricScholar companion licence — Free download and classroom use” and the complete terms in LICENSE. Describe the separate third-party notices in data/metadata. Check the public preview for those terms before issuing the version DOI. Leave automatic GitHub-to-Zenodo archiving off for this release to prevent a duplicate deposit or default licence. Keep the precise version DOI in the edition dossier.

After the public deposit, run **python scripts/verify_publication.py --site ACTUAL_LANDING_URL --doi ISSUED_VERSION_DOI --source-zip dist/data-science-with-python-companion-v1.0.0.zip --out public-verification.json**. The check opens the landing page without credentials, compares the served ZIP byte for byte, tests title, creator and version against the issued record, and verifies the deposited ZIP. GitHub-generated enclosing directories and compression differences are recognised when every member's relative path and content agrees. Preserve the resulting evidence with the publisher's edition dossier.

## Book integration

Enter the tested landing URL in the printed companion-resources page and the EPUB link. Generate a high-contrast QR only for that actual landing URL, print the full URL next to it and retain a four-module quiet zone. Inspect the final EPUB link and scan a physical proof before clearing those format-specific controls. Record the issued version DOI and the actual public release date in the publisher's metadata.

Provider instructions: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site and https://help.zenodo.org/docs/deposit/describe-records/licenses/

To generate the edition-linked PNG/SVG, printable caption and accessible XHTML page after verifying the production record, run **uv run scripts/prepare_book_links.py --site ACTUAL_LANDING_URL --doi ISSUED_VERSION_DOI --source-zip dist/data-science-with-python-companion-v1.0.0.zip --out build/book-links**. The script independently reopens the public record and source ZIP, then decodes the generated QR. Its dependencies are isolated from the reader environment. A digital scan and a scan from the physical proof are separate checks.
