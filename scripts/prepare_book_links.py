# /// script
# requires-python = ">=3.12,<3.13"
# dependencies = ["segno==1.6.6", "zxing-cpp==2.3.0", "pillow>=11,<13"]
# ///
"""Produce edition-bound book links and a tested QR after live archive verification."""
from argparse import ArgumentParser
from html import escape
from pathlib import Path
import json,os
from tempfile import TemporaryDirectory
import segno,zxingcpp
from PIL import Image
from verify_publication import observe

def write_assets(site,doi,target):
    target.mkdir(parents=True,exist_ok=False)
    qr=segno.make_qr(site,error="m")
    qr.save(target/"companion-qr.svg",border=4,scale=8,dark="black",light="white")
    qr.save(target/"companion-qr.png",border=4,scale=12,dark="black",light="white")
    with Image.open(target/"companion-qr.png") as im:result=zxingcpp.read_barcode(im.convert("L"))
    if not result or result.text!=site:raise ValueError("QR fails digital round-trip")
    # The vector is accompanied by text for print and an explicit EPUB link.
    safe=escape(site,quote=True);d=escape(doi,quote=True)
    (target/"companion-resources.xhtml").write_text(
        '<?xml version="1.0" encoding="utf-8"?>\n<html xmlns="http://www.w3.org/1999/xhtml" lang="en"><head>'
        '<title>Companion resources</title></head><body><h1>Companion resources</h1>'
        f'<p><a href="{safe}">Open the first-edition Data Science with Python companion</a>.</p>'
        f'<p>Companion URL: {safe}</p><p><img src="companion-qr.svg" alt="QR code for the first-edition companion" /></p>'
        f'<p>Permanent archive: <a href="https://doi.org/{d}">{d}</a>.</p></body></html>\n')
    (target/"print-caption.txt").write_text("Scan for the first-edition Data Science with Python companion.\n"+site+"\nVersion DOI: https://doi.org/"+doi+"\n")
if __name__=="__main__":
    p=ArgumentParser(description=__doc__);p.add_argument("--site",required=True);p.add_argument("--doi",required=True);p.add_argument("--source-zip",type=Path,required=True);p.add_argument("--out",type=Path,required=True);a=p.parse_args()
    result=observe(a.site,a.doi,a.source_zip)
    target=a.out.resolve();target.parent.mkdir(parents=True,exist_ok=True)
    if target.exists():raise SystemExit("Choose a new output directory.")
    with TemporaryDirectory(dir=target.parent) as td:
        stage=Path(td)/"assets";write_assets(result["site"],result["version_doi"],stage)
        (stage/"verified-destination.json").write_text(json.dumps(result,indent=2)+"\n")
        stage.rename(target)
    print("QR, accessible links and captions created. Inspect and scan the physical proof.")
