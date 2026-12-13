"""Render the relocatable Quarto companion and assemble its downloadable materials."""

import argparse
import csv
import hashlib
from pathlib import Path
import re
import shutil
import subprocess
import tempfile
from urllib.parse import unquote, urlsplit
import zipfile

SOURCE = Path(__file__).resolve().parent
ROOT = SOURCE.parent
VOLUME = "data-science-with-python-companion-v1.0.1.zip"


def sha256(path):
    with path.open("rb") as source:
        return hashlib.file_digest(source, "sha256").hexdigest()


def public_files(paths):
    selected = set()
    for path in paths:
        if not path.is_file() or path.is_symlink() or path.suffix == ".pyc":
            continue
        parts = path.relative_to(ROOT).parts
        if not any(part.startswith(".") or part == "__pycache__" for part in parts):
            selected.add(path)
    return sorted(selected)


def write_zip(paths, destination):
    with zipfile.ZipFile(destination, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        for path in public_files(paths):
            entry = zipfile.ZipInfo(path.relative_to(ROOT).as_posix(), (2026, 12, 13, 0, 0, 0))
            entry.compress_type = zipfile.ZIP_DEFLATED
            entry.external_attr = 0o100644 << 16
            archive.writestr(entry, path.read_bytes())


def exhibit_dependencies(index):
    """Preserve the relative links in the chapter's source, code and data inventory."""
    targets = re.findall(r"\]\(([^)\s]+)\)", index.read_text(encoding="utf-8"))
    dependencies = []
    for target in targets:
        url = urlsplit(target)
        if url.scheme or url.netloc or not url.path:
            continue
        path = (index.parent / unquote(url.path)).resolve()
        if not path.is_relative_to(ROOT) or not path.is_file():
            raise FileNotFoundError(f"{index.name} links to unavailable material: {target}")
        dependencies.append(path)
    return dependencies


def bundle(out, volume):
    materials = out / "materials"
    downloads = out / "downloads"
    downloads.mkdir(parents=True, exist_ok=True)
    copied = set()
    records = []

    def publish_file(path):
        if path in copied:
            return
        destination = materials / path.relative_to(ROOT)
        destination.parent.mkdir(parents=True, exist_ok=True)
        shutil.copy2(path, destination)
        copied.add(path)

    def publish_package(name, paths):
        files = public_files([*paths, ROOT / "LICENSE"])
        for path in files:
            publish_file(path)
        destination = downloads / name
        write_zip(files, destination)
        records.append((name, destination.stat().st_size, sha256(destination)))

    for number in range(1, 35):
        label = f"{number:02}"
        chapter = ROOT / "chapters" / label
        exhibits = ROOT / "outputs" / "manuscript" / ("ch" + label)
        if not (chapter / "lab.ipynb").is_file():
            raise FileNotFoundError(chapter / "lab.ipynb")
        paths = [*chapter.rglob("*"), *exhibits.rglob("*"), *exhibit_dependencies(exhibits / "index.md")]
        publish_package(f"chapter-{label}.zip", [*paths, ROOT/"data/metadata/source-rights.csv", ROOT/"reproducibility/exhibits.csv", ROOT/"reproducibility/equation-readings.csv", ROOT/"reproducibility/print-locators.csv"])

    for number in range(1, 13):
        label = f"P{number:02}"
        project = ROOT / "projects" / label
        if not (project / "report" / "index.html").is_file():
            raise FileNotFoundError(project / "report" / "index.html")
        publish_package(f"project-{label.lower()}.zip", project.rglob("*"))

    for relative in ("reproducibility/print-locators.csv", "reproducibility/equation-readings.csv", "CITATION.cff", "data/metadata/source-rights.csv",
                     "data/metadata/project-evidence.csv", "reproducibility/exhibits.csv"):
        publish_file(ROOT / relative)
    shutil.copy2(ROOT / "LICENSE", materials / "LICENSE.txt")
    with (downloads / "resource-checksums.csv").open("w", newline="", encoding="utf-8") as output:
        writer = csv.writer(output)
        writer.writerow(["Download", "Bytes", "SHA-256"])
        writer.writerows(records)
    if volume:
        destination = downloads / VOLUME
        shutil.copy2(volume, destination)
        (downloads / (VOLUME + ".sha256")).write_text(f"{sha256(destination)}  {VOLUME}\n", encoding="utf-8")
    (out / ".nojekyll").touch()


def tune_navigation(rendered):
    skip = '<a class="msp-skip" href="#quarto-document-content">Skip to main content</a>'
    pages = [*rendered.glob("*.html"), *rendered.glob("chapters/*.html"), *rendered.glob("projects/*.html")]
    for path in pages:
        page = path.read_text(encoding="utf-8")
        if skip not in page:
            raise ValueError(f"Missing skip link in {path}")
        page = page.replace(skip, "")
        page, count = re.subn(r"(<body(?: [^>]*)?>)", lambda m: m[1] + skip, page, count=1)
        if count != 1:
            raise ValueError(f"Missing body in {path}")
        page = page.replace('id="quarto-document-content"', 'id="quarto-document-content" tabindex="-1"', 1)
        if path == rendered / "index.html":
            # Keep the custom cover heading and remove Quarto's fallback title.
            page = re.sub(r'<header id="title-block-header"[^>]*>.*?</header>', "", page, flags=re.S)
        path.write_text(page, encoding="utf-8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--quarto", default="quarto")
    parser.add_argument("--out", type=Path, required=True)
    parser.add_argument("--archive", type=Path, help="The complete versioned release ZIP")
    stages = parser.add_mutually_exclusive_group()
    stages.add_argument("--assets-only", action="store_true")
    stages.add_argument("--render-only", action="store_true")
    args = parser.parse_args()
    out = args.out.resolve()
    if out == ROOT or out.is_relative_to(ROOT) or out in ROOT.parents:
        parser.error("Use a distinct output directory outside the release source tree")
    if not args.assets_only:
        with tempfile.TemporaryDirectory(prefix="msp-quarto-site-") as tmp:
            src = Path(tmp) / "website"
            shutil.copytree(SOURCE, src, ignore=shutil.ignore_patterns(".quarto", "_site", "__pycache__"))
            subprocess.run([args.quarto, "render", str(src)], check=True)
            rendered = src / "_site"
            tune_navigation(rendered)
            out.mkdir(parents=True, exist_ok=True)
            shutil.copytree(rendered, out, dirs_exist_ok=True)
    if not args.render_only:
        bundle(out, args.archive)


if __name__ == "__main__":
    main()
