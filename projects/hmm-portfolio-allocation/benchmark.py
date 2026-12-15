"""Rebuild the matched 60/40 from the reader's own daily adjusted closes.

Usage: python benchmark.py adjusted.csv
Input columns: date (YYYY-MM-DD), VTI, BND. Supply common US trading
sessions from December 2019 through the first close of November 2026.
No data download or signal-generation code is used.
"""
import csv
from datetime import date
import math
from pathlib import Path
import sys

HERE = Path(__file__).resolve().parent


def rebalance(target, drift, fee=0.0005):
    """Fraction of wealth left after trading both sides to post-cost weights."""
    q = 1.0
    for _ in range(20):
        traded = sum(abs(q * w - old) for w, old in zip(target, drift, strict=True))
        new = 1 - fee * traded
        if abs(new - q) < 1e-14:
            return new
        q = new
    raise ArithmeticError("Fee calculation did not converge")


def replay(prices, periods):
    target = (0.60, 0.40)
    days = sorted(prices)
    first = {}
    for day in days:
        first.setdefault(day[:7], day)
    # Rebase a continuing portfolio, carrying December's drift into January.
    prior = first["2019-12"]
    wealth = peak = 1.0
    drawdown = 0.0
    returns = []
    for row in periods:
        start, end = row["entry"], row["exit"]
        if first[start[:7]] != start or first[end[:7]] != end:
            raise ValueError(f"Check first trading dates for {start} and {end}")
        held = [target[i] * prices[start][i] / prices[prior][i] for i in range(2)]
        q = rebalance(target, [h / sum(held) for h in held])
        # Mark both sides of a rebalance at a common boundary close.
        for day in days[days.index(start):days.index(end) + 1]:
            factor = q * sum(target[i] * prices[day][i] / prices[start][i] for i in range(2))
            nav = wealth * factor
            peak = max(peak, nav)
            drawdown = min(drawdown, nav / peak - 1)
        returns.append(factor - 1)
        wealth = nav
        prior = start
    return returns, drawdown


def read_prices(path):
    data = {}
    with open(path, encoding="utf-8-sig", newline="") as f:
        for row in csv.DictReader(f):
            day = date.fromisoformat(row["date"]).isoformat()
            prices = float(row["VTI"]), float(row["BND"])
            if day in data or not all(math.isfinite(p) and p > 0 for p in prices):
                raise ValueError(f"Duplicate date or invalid price on {day}")
            data[day] = prices
    return data


if __name__ == "__main__":
    with (HERE / "monthly.csv").open(newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    net, dd = replay(read_prices(sys.argv[1]), rows)
    error = max(abs(r - float(row["balanced"])) for r, row in zip(net, rows, strict=True))
    print(f"60/40 CAGR {math.prod(1 + r for r in net)**(12/len(net))-1:.4%}")
    print(f"Daily drawdown {dd:.4%}, largest monthly difference {error*1e4:.4f} bp")
