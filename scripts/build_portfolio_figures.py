#!/usr/bin/env python3
"""Render portfolio figures from already-public aggregate results; no model fitting."""
from pathlib import Path
import csv
import hashlib
import json

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "assets"
OUT.mkdir(exist_ok=True)
THESIS_SOURCE = ROOT / "projects/senior-honors-thesis/Code Revisions/V2.1/results/archived/summary.csv"
GDP_SOURCE = ROOT / "projects/gdp-nowcast-evaluation/README.md"
BLUE = "#215A7D"
DARK = "#172D40"
GREY = "#9BAAB5"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 12,
    "axes.labelcolor": DARK,
    "text.color": DARK,
    "xtick.color": "#4F6474",
    "ytick.color": DARK,
    "svg.fonttype": "none",
})

def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()

def finish(fig, name):
    fig.savefig(OUT / (name + ".png"), dpi=180, facecolor="white")
    fig.savefig(OUT / (name + ".svg"), facecolor="white",
                metadata={"Date": None, "Creator": "Portfolio aggregate-result renderer"})
    plt.close(fig)

with THESIS_SOURCE.open(newline="") as stream:
    rows = list(csv.DictReader(stream))
designs = [
    ("reproduction_5pc", "filtered", "legacy_heuristic",
     "Separately fitted models\nBaseline state labels"),
    ("reproduction_5pc", "filtered", "economic_profile_descriptive",
     "Separately fitted models\nEconomic-profile matching"),
    ("common_classifier", "filtered", "shared_FI_state_coordinates",
     "One common classifier\nShared state coordinates"),
]
selected = []
for config, mode, mapping, label in designs:
    matches = [r for r in rows if (r["configuration"], r["mode"], r["mapping"]) == (config, mode, mapping)]
    if len(matches) != 1:
        raise ValueError("Expected one source row for " + repr((config, mode, mapping)))
    row = matches[0]
    lagged = float(row["RT_L1"])
    augmented = float(row["NC_L1"])
    reduction = (lagged - augmented) / lagged * 100
    if abs(reduction - float(row["reduction_percent"])) > 1e-9:
        raise ValueError("Source arithmetic mismatch")
    selected.append({"configuration": config, "mode": mode, "mapping": mapping,
                     "label": label, "lagged_l1": lagged,
                     "nowcast_l1": augmented, "reduction_percent": reduction})

fig, ax = plt.subplots(figsize=(10.8, 5.6))
fig.subplots_adjust(left=.35, right=.95, top=.76, bottom=.23)
fig.text(.04, .94, "Regime agreement depends on comparison design",
         fontsize=19, weight="bold", va="top")
fig.text(.04, .865, "Reduction in mean L1 disagreement after adding public nowcasts",
         fontsize=12.5, color="#4F6474")
y = np.array([2, 1, 0])
values = [r["reduction_percent"] for r in selected]
ax.barh(y, values, height=.47, color=[BLUE, "#5788A4", DARK], zorder=3)
ax.set_yticks(y, [r["label"] for r in selected])
ax.set_xlim(0, 100)
ax.set_xticks([0, 20, 40, 60, 80, 100], [str(v) + "%" for v in [0, 20, 40, 60, 80, 100]])
ax.grid(axis="x", color="#E4EAF0", zorder=0)
ax.tick_params(axis="both", length=0, pad=9)
for p, val in zip(y, values):
    ax.text(val + 1.8, p, f"{val:.2f}%", va="center", fontsize=14, weight="bold")
for spine in ax.spines.values():
    spine.set_visible(False)
fig.text(.04, .12, "Filtered probabilities; full-sample fits; May 2014–September 2025 (137 months).",
         fontsize=10.5, color="#4F6474")
fig.text(.04, .072, "State matching and model fitting differ across designs. These are retrospective agreement diagnostics.",
         fontsize=10.5, color="#4F6474")
fig.text(.04, .025, "Source: code release V2.1, archived/summary.csv; current working paper V2.3, Table 2.",
         fontsize=9.5, color="#687D8C")
finish(fig, "thesis-comparison")

gdp_text = GDP_SOURCE.read_text()
gdp_rows = []
for line in gdp_text.splitlines():
    cells = [cell.strip() for cell in line.split("|")]
    if len(cells) == 6 and cells[1] in ("20", "10", "1") and cells[2] == "29":
        gdp_rows.append({"business_days": int(cells[1]), "quarters": int(cells[2]),
                         "research_mae": float(cells[3]), "gdpnow_mae": float(cells[4])})
if [r["business_days"] for r in gdp_rows] != [20, 10, 1]:
    raise ValueError("GDP table did not contain the expected three matched horizons")
fig, ax = plt.subplots(figsize=(10.8, 5.6))
fig.subplots_adjust(left=.22, right=.95, top=.74, bottom=.24)
fig.text(.04, .94, "GDP forecast errors vary across forecast horizons",
         fontsize=19, weight="bold", va="top")
fig.text(.04, .865, "Mean absolute error in annualized quarterly GDP growth (percentage points; lower is better)",
         fontsize=11.5, color="#4F6474")
research = [r["research_mae"] for r in gdp_rows]
benchmark = [r["gdpnow_mae"] for r in gdp_rows]
ax.barh(y + .16, research, height=.27, color=BLUE, label="Research nowcast", zorder=3)
ax.barh(y - .16, benchmark, height=.27, color=GREY, label="Atlanta Fed GDPNow", zorder=3)
labels = ["20 business days\nbefore release", "10 business days\nbefore release", "1 business day\nbefore release"]
ax.set_yticks(y, labels)
ax.set_xlim(0, 1.62)
ax.set_xticks([0, .4, .8, 1.2, 1.6])
ax.grid(axis="x", color="#E4EAF0", zorder=0)
ax.tick_params(axis="both", length=0, pad=8)
ax.legend(loc="lower left", bbox_to_anchor=(0, 1.025), ncol=2, frameon=False,
          borderaxespad=0, fontsize=11)
for p, a, b in zip(y, research, benchmark):
    ax.text(a + .025, p + .16, f"{a:.3f}", va="center", fontsize=11)
    ax.text(b + .025, p - .16, f"{b:.3f}", va="center", fontsize=11)
for spine in ax.spines.values():
    spine.set_visible(False)
fig.text(.04, .12, "2014Q3–2021Q3: 29 quarters at each horizon. Both forecasts are scored against BEA's third estimate.",
         fontsize=10.2, color="#4F6474")
fig.text(.04, .072, "GDPNow targets the advance estimate. Model development overlapped this historical evaluation period.",
         fontsize=10.2, color="#4F6474")
fig.text(.04, .025, "Source: GDP evaluation README historical summary. The public synthetic example is a separate scoring demonstration.",
         fontsize=9.4, color="#687D8C")
finish(fig, "gdp-forecast-errors")

record = {
    "generated_from": "existing public summaries; no model refit",
    "thesis": {"source": str(THESIS_SOURCE.relative_to(ROOT)), "sha256": digest(THESIS_SOURCE),
               "rows": selected},
    "gdp": {"source": str(GDP_SOURCE.relative_to(ROOT)), "sha256": digest(GDP_SOURCE),
            "rows": gdp_rows, "target": "BEA third estimate"},
}
(OUT / "figure-sources.json").write_text(json.dumps(record, indent=2) + "\n")
print("Generated two PNG figures, two SVG figures, and the source record.")
