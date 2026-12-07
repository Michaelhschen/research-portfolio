"""Compare regenerated results with the pilot's archived estimates."""

import csv
import json
import math
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_table(folder, name, key):
    with (ROOT / folder / name).open(encoding="utf-8", newline="") as handle:
        rows = list(csv.DictReader(handle))
    indexed = {row[key]: row for row in rows}
    if len(indexed) != len(rows):
        raise ValueError(f"Duplicate {key} in {folder}/{name}")
    return indexed


def compare_value(name, actual, expected):
    if not math.isclose(float(actual), float(expected), abs_tol=1e-8, rel_tol=1e-8):
        raise ValueError(f"{name}: {actual} differs from {expected}")


def compare_table(name, key, fields):
    reference = read_table("reference", name, key)
    results = read_table("results", name, key)
    if reference.keys() != results.keys():
        raise ValueError(f"Result rows differ in {name}")
    for label, recorded in reference.items():
        for field in fields:
            compare_value(f"{label}/{field}", results[label][field], recorded[field])
    return len(results)


def main():
    if not (ROOT / "results/specification_results.csv").exists():
        raise SystemExit("Run python src/analyze.py first.")
    specs = compare_table("specification_results.csv", "specification", (
        "coefficient", "cluster_se", "descriptive_p_value", "ci95_low", "ci95_high",
        "implied_percent_difference", "n", "industry_clusters",
    ))
    bins = compare_table("event_study.csv", "period", ("coefficient", "se", "ci95_low", "ci95_high"))
    filename = "wild_cluster_bootstrap.json"
    reference = json.loads((ROOT / "reference" / filename).read_text(encoding="utf-8"))
    results = json.loads((ROOT / "results" / filename).read_text(encoding="utf-8"))
    for field in ("clusters", "sign_patterns", "observed_t", "p_value"):
        compare_value(field, results[field], reference[field])
    print(f"Verified {specs} specifications, {bins} event-study bins and the wild-cluster test.")


if __name__ == "__main__":
    main()
