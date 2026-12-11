"""Recalculate selected classroom examples from their stated design and compare print precision."""
import argparse
import csv
from math import sqrt
from pathlib import Path
from statistics import NormalDist

import numpy as np
from scipy.stats import beta, betabinom
import statsmodels.api as sm

ROOT = Path(__file__).resolve().parents[1] / "outputs/manuscript"


def printed(chapter):
    with (ROOT / f"ch{chapter:02d}" / f"table_{chapter}_1.csv").open(encoding="utf-8", newline="") as handle:
        return list(csv.reader(handle))[1:]


def numeric(value):
    return float(value.replace(",", "").replace("−", "-"))


def compare(expected, text, decimals):
    if f"{expected:.{decimals}f}" != f"{numeric(text):.{decimals}f}":
        raise ValueError(f"Computed {expected}, printed {text} ({decimals} places)")


def check(chapter):
    rows = printed(chapter)
    if chapter == 4:
        for sep, condition, first, second in rows:
            epsilon = float(sep)
            system = [[1, 1], [0, epsilon]]
            a, b = np.linalg.solve(system, [2, epsilon + 1e-6])
            compare(np.linalg.cond(system), condition, 2)
            compare(a, first, 5)
            compare(b, second, 5)
    elif chapter == 9:
        population = 10000
        defect = int(population * .02)
        counts = [[round(.9 * defect), round(.1 * defect), defect],
                  [round(.04 * (population-defect)), round(.96 * (population-defect)), population-defect]]
        counts.append([sum(column) for column in zip(*counts)])
        for row, expected in zip(rows, counts, strict=True):
            for cell, value in zip(row[1:], expected, strict=True):
                compare(value, cell, 0)
    elif chapter == 11:
        normal = NormalDist()
        cutoff = normal.inv_cdf(.975)
        for n, printed_se, printed_power in rows:
            se = sqrt(200 / int(n))
            shift = 5 / se
            power = normal.cdf(-cutoff-shift) + normal.cdf(shift-cutoff)
            compare(se, printed_se, 3)
            compare(power, printed_power, 3)
    elif chapter == 12:
        posterior = beta(2+6, 8+14)
        future = betabinom(10, 8, 22)
        values = [posterior.mean(),posterior.std(),posterior.sf(.30),future.sf(5),future.mean()]
        for row, value in zip(rows, values, strict=True):
            compare(value, row[1], 4)
    elif chapter == 14:
        frame = sm.datasets.randhie.load_pandas().data
        for (_, part), row in zip(frame.groupby("idp"),rows,strict=True):
            compare(len(part),row[1],0)
            compare(part.mdvis.gt(0).mean(),row[2],4)
            compare(part.mdvis.mean(),row[3],4)
    elif chapter == 15:
        gaps = [numeric(row[1]) - numeric(row[2]) for row in rows]
        if np.diff(gaps).tolist() != [0,8]:
            raise ValueError("The placebo/post-programme differences changed.")
    elif chapter == 21:
        for score, n, events, fraction in rows:
            compare(int(events)/int(n), fraction, 2)
            compare(float(score), fraction, 2)
    elif chapter == 24:
        for idx, expected_tpr in [(1,.7),(2,.5)]:
            n, tp, fn, fp, tn = [int(row[idx]) for row in rows]
            if tp+fn+fp+tn != n or tp/(tp+fn) != expected_tpr:
                raise ValueError(f"Registry totals/sensitivity changed in group {idx}.")


if __name__ == "__main__":
    chapters = (4,9,11,12,14,15,21,24)
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("chapter", type=int, choices=chapters, nargs="?")
    selection = cli.parse_args().chapter
    for ch in [selection] if selection else chapters:
        check(ch)
        print(f"Table {ch}.1 agrees with its stated design.")
