"""Score two forecasts against a common target on matched observations."""

import argparse
import csv
import math
from pathlib import Path
from statistics import mean


def read_errors(path):
    errors = {"model": [], "benchmark": []}
    seen = set()
    outcomes = {}
    with path.open(newline="", encoding="utf-8-sig") as source:
        rows = csv.DictReader(source)
        required = {"quarter", "checkpoint", "model", "benchmark", "actual"}
        if not required.issubset(rows.fieldnames or []):
            raise ValueError(f"Expected columns: {', '.join(sorted(required))}")
        for row in rows:
            quarter = (row["quarter"] or "").strip()
            checkpoint = (row["checkpoint"] or "").strip()
            key = (quarter, checkpoint)
            if not all(key) or key in seen:
                raise ValueError(f"Line {rows.line_num}: missing or duplicate forecast key")
            seen.add(key)
            try:
                values = {name: float(row[name]) for name in ("model", "benchmark", "actual")}
            except (ValueError, TypeError) as exc:
                raise ValueError(f"Line {rows.line_num}: expected numeric growth rates") from exc
            if not all(math.isfinite(value) for value in values.values()):
                raise ValueError(f"Line {rows.line_num}: expected finite growth rates")
            actual = values["actual"]
            if outcomes.setdefault(quarter, actual) != actual:
                raise ValueError(f"Line {rows.line_num}: inconsistent outcome for {quarter}")
            for name, series in errors.items():
                series.append(values[name] - actual)
    if not seen:
        raise ValueError("The input contains no matched observations")
    return errors


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", type=Path, nargs="?",
                        default=Path(__file__).with_name("synthetic_example.csv"))
    args = parser.parse_args()
    try:
        errors = read_errors(args.csv)
    except (OSError, ValueError, csv.Error) as exc:
        parser.exit(1, f"{exc}\n")
    print("Forecast    Issues      MAE     RMSE  (percentage points)")
    for name, series in errors.items():
        mae = mean(abs(error) for error in series)
        rmse = math.sqrt(mean(error**2 for error in series))
        print(f"{name:<10}  {len(series):>6}  {mae:>7.3f}  {rmse:>7.3f}")


if __name__ == "__main__":
    main()
