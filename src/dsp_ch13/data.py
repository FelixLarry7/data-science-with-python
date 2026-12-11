"""Locked inputs, source order and public-data retrieval."""
from hashlib import sha256
from importlib.resources import files
from pathlib import Path
import pandas as pd
import numpy as np

FIELD = "796c3da0406291dd324c51901b51386be12b5f52e330afaf69584f57c06ad45c"
FIXTURE = "bae068c0b6236a49163380a30eebe7f6101fb08ef084b7ec98da012d842c313a"

def digest(path):
    return sha256(Path(path).read_bytes()).hexdigest()

def fetch(directory):
    directory = Path(directory)
    directory.mkdir(parents=True, exist_ok=True)
    dest = directory / "engel.csv"
    source = files("statsmodels.datasets.engel").joinpath("engel.csv").read_bytes()
    if sha256(source).hexdigest() != FIELD:
        raise ValueError("installed Engel data differ from the edition")
    if dest.exists():
        if digest(dest) != FIELD:
            raise ValueError("refusing to replace altered source records")
    else:
        with dest.open("xb") as stream:
            stream.write(source)
    return dest

def load_inputs(root):
    root = Path(root)
    field = root / "raw/engel.csv"
    fixture = root / "synthetic/fixture.csv"
    if digest(field) != FIELD or digest(fixture) != FIXTURE:
        raise ValueError("input checksum mismatch")
    data = pd.read_csv(field, float_precision="round_trip")
    example = pd.read_csv(fixture, float_precision="round_trip")
    if list(data) != ["income", "foodexp"] or len(data) != 235:
        raise ValueError("unexpected Engel schema or number of rows")
    if not np.isfinite(data.to_numpy()).all() or (data <= 0).any().any():
        raise ValueError("field sample breaks the edition data contract")
    data.index = pd.RangeIndex(1, len(data) + 1, name="row_id")
    if list(example) != ["id", "x", "y"] or list(example.id) != list("ABCD"):
        raise ValueError("fixture keys or schema differ")
    return data, example
