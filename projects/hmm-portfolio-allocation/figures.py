"""Draw the two panels from aggregate net returns via evaluate.py --plot."""
from pathlib import Path

import matplotlib as mpl
mpl.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.ticker import FuncFormatter, FixedLocator


def plot(dates, wealth):
    ink, gray, blue, teal, ochre = "#182F45", "#516477", "#446893", "#006D68", "#AF5913"
    mpl.rcParams.update({"font.family": "DejaVu Sans", "font.size": 11, "text.color": ink,
                         "axes.titleweight": "bold", "axes.titlecolor": ink,
                         "xtick.color": gray, "ytick.color": gray, "axes.axisbelow": True})
    fig = plt.figure(figsize=(10, 7.1), facecolor="white")
    top = fig.add_axes([.10, .526, .78, .315])
    low = fig.add_axes([.10, .155, .78, .215])
    ticks = [d for d in dates if d.month == 1]
    for ax in (top, low):
        ax.set_xlim(dates[0], dates[-1])
        ax.set_xticks(ticks, [d.strftime("%Y") for d in ticks])
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=8)
        ax.grid(axis="y", linewidth=.85, color="#DFE6EA")
    top.tick_params(labelbottom=False)
    top.set_ylim(7600, 20800)
    top.yaxis.set_major_locator(FixedLocator([8000, 12000, 16000, 20000]))
    top.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"${x/1000:g}k"))
    fig.text(.10, .944, "Growth of $10,000 after trading costs", fontsize=17, weight="bold")
    for i, label, color, style, width in [
            (0, "60/40", blue, "-", 1.8), (1, "60/35/5", gray, ":", 2),
            (2, "Fixed styles", ochre, "-", 2.9), (3, "HMM tilts", teal, "--", 2.1)]:
        top.plot(dates, wealth[:, i], label=label, color=color, lw=width, ls=style)
    top.legend(loc="lower left", bbox_to_anchor=(-.014, 1.005), ncol=4,
               frameon=False, borderaxespad=0, columnspacing=1.7)
    fig.text(.10, .435, "How much did switching add?", fontsize=15, weight="bold")
    fig.text(.10, .398, "HMM wealth minus fixed-style wealth, in dollars", color=gray)
    gap = wealth[:, 3] - wealth[:, 2]
    low.axhline(0, color=ink, lw=1)
    low.fill_between(dates, gap, 0, color=teal, alpha=.12)
    low.plot(dates, gap, color=teal, lw=2)
    low.scatter(dates[-1], gap[-1], color=teal, s=28, clip_on=False, zorder=3)
    low.set_ylim(-34, 5)
    low.set_yticks([-30, -20, -10, 0])
    low.yaxis.set_major_formatter(FuncFormatter(lambda x, _: f"−${-x:g}" if x < 0 else f"${x:g}"))
    low.annotate(f"{gap[-1]:+.2f}".replace("-", "−$").replace("+", "+$"),
                 (dates[-1], gap[-1]), xytext=(9, 0), textcoords="offset points",
                 va="center", weight="bold", color=teal)
    fig.text(.10, .04, "U.S. historical simulation  •  82 monthly intervals  •  2 Jan 2020 to 2 Nov 2026",
             fontsize=10, color=gray)
    fig.savefig(Path(__file__).with_name("comparison.png"), dpi=175,
                metadata={"Software": "Matplotlib"})
    plt.close(fig)
