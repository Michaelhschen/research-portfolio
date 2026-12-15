"""Check market-study returns using only published calendar-year aggregates."""
import csv
from datetime import date
from math import isclose, prod
from pathlib import Path

HERE = Path(__file__).resolve().parent


def records(file):
    with (HERE / file).open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def evaluate_market():
    rows = records("market_years.csv")
    if [int(r["year"]) for r in rows] != list(range(2013, 2027)):
        raise ValueError("Expected 2013 through October 2026 in order")
    years = ((date(2026, 10, 30) - date(2013, 1, 2)).days + 1) / 365.2425
    results = {}
    for row in records("market_summary.csv"):
        key = row["pair"].split("/")[1] + "_" + row["policy"]
        factor = prod(1 + float(r[key]) for r in rows)
        cagr = factor ** (1 / years) - 1
        if not (isclose(cagr, float(row["cagr"]), abs_tol=1e-12) and
                isclose(10000 * factor, float(row["ending_per_10000"]), rel_tol=1e-11)):
            raise ValueError(f"Could not reconcile {key}")
        results[key] = cagr
    return results


if __name__ == "__main__":
    for name, rate in evaluate_market().items():
        print(f"{name:18} {rate:.2%}")
