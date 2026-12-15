"""Evaluate the released net portfolio returns. No signals or raw data required."""
import csv
from datetime import date
from pathlib import Path
import sys

import numpy as np

HERE = Path(__file__).resolve().parent
NAMES = ("balanced", "broad_gold", "fixed", "hmm")


def read_csv(filename):
    with (HERE / filename).open(newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def load():
    rows = read_csv("monthly.csv")
    dates = [date.fromisoformat(rows[0]["entry"])]
    for r in rows:
        if date.fromisoformat(r["entry"]) != dates[-1]:
            raise ValueError("Noncontiguous holding intervals")
        dates.append(date.fromisoformat(r["exit"]))
    calendar = [d.year * 12 + d.month - 1 for d in dates]
    if calendar != list(range(2020 * 12, 2026 * 12 + 11)):
        raise ValueError("Expected 82 monthly periods ending in November 2026")
    returns = np.array([[float(row[k]) for k in NAMES] for row in rows])
    if not (np.isfinite(returns).all() and (returns > -1).all()):
        raise ValueError("Invalid net return")
    return dates, returns


def interval(active, length=6, draws=3000):
    """Percentile interval for 12 times the paired mean, in basis points."""
    n = len(active)
    rng = np.random.default_rng(60135)
    starts = rng.integers(0, n, size=(draws, (n + length - 1) // length))
    indices = (starts[:, :, None] + np.arange(length)) % n
    samples = active[indices.reshape(draws, -1)[:, :n]]
    return np.quantile(samples.mean(axis=1) * 12 * 10000, [0.025, 0.975])


def evaluate():
    dates, r = load()
    wealth = 10000 * np.vstack([np.ones(r.shape[1]), (1 + r).cumprod(axis=0)])
    cagr = (wealth[-1] / 10000) ** (12 / len(r)) - 1
    # Check only quantities recoverable from the released monthly series.
    summary = read_csv("summary.csv")
    if [row["portfolio"] for row in summary] != list(NAMES):
        raise ValueError("Unexpected portfolio order")
    for i, row in enumerate(summary):
        if int(row["months"]) != len(r):
            raise ValueError("Unexpected sample length")
        np.testing.assert_allclose(
            [wealth[-1, i], cagr[i]], [float(row["terminal_per_10000"]), float(row["cagr"])],
            rtol=1e-11, atol=1e-12
        )
        print(f"{NAMES[i]:12s} {cagr[i]:9.4%}  ${wealth[-1, i]:,.2f}")

    changes = np.diff(cagr) * 10000
    print("Successive CAGR differences (bp):", changes.round(2))
    print(f"HMM vs 60/40: {changes.sum():+.2f} bp")
    print(f"HMM vs fixed: {changes[-1]:+.2f} bp, USD {wealth[-1, 3]-wealth[-1, 2]:+.2f}")
    active = r[:, 3] - r[:, 2]
    lo, hi = interval(active)
    print(f"Annualized mean active return: {active.mean()*120000:+.2f} bp "
          f"(95% circular block interval {lo:+.2f} to {hi:+.2f} bp)")
    return dates, wealth


if __name__ == "__main__":
    x, y = evaluate()
    if "--plot" in sys.argv:
        from figures import plot
        plot(x, y)
