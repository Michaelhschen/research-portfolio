"""Portfolio accounting examples for two separate experiments.

Use already-computed signals and total returns. No model fitting, stock
selection, trade connections or market data are included here.
"""
from math import isfinite, isclose
from benchmark import rebalance


def style_weights(equity=0.60, gold=0.05, momentum_share=1/3):
    """Dividend, value, momentum, bonds, gold. Momentum is a share of equity."""
    if not (0 <= equity <= 1 and 0 <= gold <= 1 - equity and 0 <= momentum_share <= 1):
        raise ValueError("Invalid allocation")
    momentum = equity * momentum_share
    other = (equity - momentum) / 2
    return other, other, momentum, 1 - equity - gold, gold


def stock_bond(equity=0.60):
    """Equity and bond targets. Default to fixed 60/40."""
    if not 0 <= equity <= 1:
        raise ValueError("Equity share must be in [0, 1]")
    return equity, 1 - equity


def switch(favorable):
    """The market experiment takes a precomputed monthly state as input."""
    if not isinstance(favorable, bool):
        raise TypeError("Expected a boolean state")
    return stock_bond(1.0 if favorable else 0.0)


def allocate(nav, positions, target, fee):
    """Post-cost position values, given current values and total NAV including cash."""
    if not (isfinite(nav) and nav > 0 and 0 <= fee <= 0.01):
        raise ValueError("Check wealth and fee per dollar traded")
    if not isclose(sum(target), 1) or not all(0 <= w <= 1 for w in target):
        raise ValueError("Expected long-only weights summing to one")
    if not all(isfinite(v) and v >= 0 for v in positions) or sum(positions) > nav * (1 + 1e-10):
        raise ValueError("Invalid pre-trade positions")
    drift = [v / nav for v in positions]
    after_cost = nav * rebalance(target, drift, fee)
    return tuple(after_cost * w for w in target)


def period(positions, target, returns, fee=0.0005):
    """Close-to-close study. Input sleeve returns already include stock costs."""
    if not all(isfinite(r) and r > -1 for r in returns):
        raise ValueError("Invalid period return")
    traded = allocate(sum(positions), positions, target, fee)
    return tuple(v * (1 + r) for v, r in zip(traded, returns, strict=True))


def market_path(sessions):
    """Daily close wealth starting at the first open with one dollar in cash.

    Supply (overnight factors, intraday factors, target or None) per session.
    Factors are gross multipliers ordered stock, bond. Use (1, 1) on the
    initial morning. An ex-date payout belongs in the overnight factor.
    """
    holdings = (0.0, 0.0)
    for i, (overnight, intraday, target) in enumerate(sessions):
        if not i and target is None:
            raise ValueError("First session needs a target")
        if not all(isfinite(x) and x > 0 for x in (*overnight, *intraday)):
            raise ValueError("Expected positive gross factors")
        opened = tuple(v * x for v, x in zip(holdings, overnight, strict=True))
        if target is not None:
            opened = allocate(sum(opened) if i else 1.0, opened, target, 0.001)
        holdings = tuple(v * x for v, x in zip(opened, intraday, strict=True))
        yield sum(holdings)


if __name__ == "__main__":
    # Invented observations to illustrate accounting only.
    end = period((21, 19, 20, 35, 5), style_weights(), (.02, -.01, .03, .005, 0))
    print(f"Illustrative style portfolio from $100: ${sum(end):.2f}")
    for label, target in [("60/40", stock_bond()), ("Switch", switch(False))]:
        sessions = [((1, 1), (1.02, .99), target), ((1, 1), (1, 1.01), None)]
        print(f"Illustrative {label} from $100: ${100 * list(market_path(sessions))[-1]:.2f}")
