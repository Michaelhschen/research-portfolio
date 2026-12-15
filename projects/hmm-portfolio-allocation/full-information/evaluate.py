"""Verify the published portfolio arithmetic. Only --plot needs Matplotlib."""
import argparse
import csv
import math
from datetime import date
from itertools import accumulate
from operator import mul
from pathlib import Path

HERE = Path(__file__).resolve().parent
STUDIES = {
    "assets": ("2020-01", 69, "rebalance", "month_end", "revised"),
    "styles": ("2014-06", 137, "entry", "exit", "both"),
}


def read(name):
    with (HERE / (name + ".csv")).open(encoding="utf-8", newline="") as source:
        return list(csv.DictReader(source))


def wealth(returns):
    if not all(math.isfinite(r) and r > -1 for r in returns):
        raise ValueError("Invalid net return")
    return list(accumulate((1 + r for r in returns), mul, initial=1.0))


def cagr(path):
    return path[-1] ** (12 / (len(path) - 1)) - 1


def check(study):
    first, count, start, end, model = STUDIES[study]
    rows = read(study)
    stats = [r for r in read("summary") if r["study"] == study]
    names = set(rows[0]) - {"month", start, end}
    if len(rows) != count or len(stats) != len(names) or names != {s["portfolio"] for s in stats}:
        raise ValueError(f"Unexpected portfolio list or period count in {study}")
    year, month = map(int, first.split("-"))
    for i, r in enumerate(rows):
        y, m = divmod(year * 12 + month - 1 + i, 12)
        expected = f"{y:04}-{m + 1:02}"
        a, b = date.fromisoformat(r[start]), date.fromisoformat(r[end])
        if r["month"] != expected or r[start][:7] != expected or a >= b:
            raise ValueError(f"Invalid interval for {expected}")
        if study == "styles" and i and rows[i - 1][end] != r[start]:
            raise ValueError(f"Missing or overlapping interval at {expected}")
        if study == "assets" and r[end][:7] != expected:
            raise ValueError(f"Wrong month-end for {expected}")

    paths = {k: wealth([float(r[k]) for r in rows]) for k in names}
    for s in stats:
        k = s["portfolio"]
        rate = cagr(paths[k])
        bp = 10000 * (rate - cagr(paths["fixed"]))
        if (int(s["months"]) != count or abs(rate - float(s["cagr"])) > 1e-10
                or abs(bp - float(s["vs_fixed_bp"])) > 1e-5):
            raise ValueError(f"Check failed for {study}/{k}")
        print(f"{study:7} {k:16} {rate:9.4%}  vs fixed {bp:+8.2f} bp")
    gap = cagr(paths[model]) - cagr(paths["matched"])
    print(f"Revised HMM vs average weights: {gap * 10000:+.2f} bp/year")
    if study == "styles":
        for k in ("fixed", model):
            tail = [float(r[k]) for r in rows if r["month"] >= "2016-07"]
            print(f"After warm-up, {k}: {cagr(wealth(tail)):.4%}")
    # End-of-interval relative wealth is cumulative. The CAGR gap above is annual.
    return [100 * (a / b - 1) for a, b in zip(paths[model], paths["matched"], strict=True)]


def plot(series):
    import matplotlib.pyplot as plt
    from matplotlib.ticker import FuncFormatter

    navy, muted = "#162E47", "#485F73"
    fig, axes = plt.subplots(1, 2, figsize=(12, 4.45), sharey=True)
    fig.subplots_adjust(left=.065, right=.975, top=.70, bottom=.19, wspace=.12)
    fig.text(.027, .90, "Did changing weights beat holding their average?",
             fontsize=19, color=navy, weight="bold")
    fig.text(.028, .818, "Cumulative wealth relative to a monthly rebalanced portfolio at the HMM’s average targets",
             fontsize=12, color=muted)
    panels = [
        ("assets", "Stocks, bonds and gold", [1, 25, 49, 69], ["Jan ’20", "Jan ’22", "Jan ’24", "Sep ’25"]),
        ("styles", "Equity styles, bonds and gold", [1, 44, 92, 137], ["Jun ’14", "Jan ’18", "Jan ’22", "Oct ’25"]),
    ]
    for ax, (key, label, ticks, labels) in zip(axes, panels, strict=True):
        path = series[key]
        n = len(path) - 1
        color = "#A54120" if path[-1] < 0 else "#006D65"
        ax.set_title(label, loc="left", fontsize=13, color=navy, weight="bold", pad=10)
        ax.spines[:].set_visible(False)
        ax.set(ylim=(-4.3, 2.05), xlim=(-2, n * 1.21), yticks=[-4, -2, 0, 2])
        ax.yaxis.set_major_formatter(FuncFormatter(lambda y, _: f"{y:g}%"))
        ax.set_xticks(ticks, labels)
        ax.tick_params(length=0, labelsize=10, colors=muted, pad=6, labelleft=True)
        ax.grid(axis="y", color="#DEE6EA", linewidth=.8)
        ax.axhline(0, color=muted, lw=1)
        ax.fill_between(range(n + 1), path, 0, color=color, alpha=.09)
        ax.plot(path, color=color, linewidth=2)
        ax.scatter(n, path[-1], color=color, zorder=3)
        ax.text(n * 1.025, path[-1], f"{path[-1]:+.2f}%", va="center",
                fontsize=11, color=color, weight="bold")
    fig.text(.028, .035, "Each point represents a holding month. Both comparisons use revised data and include modeled costs.",
             fontsize=10.5, color=muted)
    fig.savefig(HERE / "relative-wealth.png", dpi=150, metadata={"Software": None})
    plt.close(fig)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--plot", action="store_true", help="regenerate the relative wealth figure")
    args = parser.parse_args()
    series = {name: check(name) for name in STUDIES}
    if args.plot:
        plot(series)
