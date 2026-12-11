# Build the academic companion website

Quarto 1.8.27 renders the 34 chapter pages, 12 project pages and reader information. From the companion repository root, use a fresh output folder and the executable Quarto installation. The website supports a project-path deployment and local HTTP.

~~~sh
python website/build_site.py --out ../reader-site --archive /path/to/data-science-with-python-companion-v1.0.0.zip
python -m http.server --bind 127.0.0.1 8000 --directory ../reader-site
~~~

For a preview before producing the archive, omit --archive. The full companion ZIP and its checksum become available when the release ZIP is supplied. Smaller chapter and project downloads are created deterministically from the eligible release directories. The program copies data tables and notebooks directly to materials/ and generates a SHA-256 register for all 46 small ZIPs. A copy of every shipped font licence is in assets/fonts/. The Ghana series is attributed to World Bank World Development Indicators under CC BY 4.0. Its source and transformation notes accompany Project P01.
