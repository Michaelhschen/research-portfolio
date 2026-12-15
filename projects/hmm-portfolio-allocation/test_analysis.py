"""Checks of published results and synthetic 60/40 accounting examples."""
import contextlib
import io
import unittest

import numpy as np

from benchmark import rebalance, replay
from evaluate import evaluate, interval, load


class PortfolioChecks(unittest.TestCase):
    def test_historical_comparison(self):
        with contextlib.redirect_stdout(io.StringIO()):
            dates, wealth = evaluate()
        self.assertEqual(len(dates), 83)
        rates = (wealth[-1] / 10000)**(12 / 82) - 1
        np.testing.assert_allclose(np.diff(rates)*1e4, [75.75, 94.03, -1.66], atol=.005)
        self.assertAlmostEqual(wealth[-1, 3] - wealth[-1, 2], -20.39, places=2)
        _, r = load()
        np.testing.assert_allclose(interval(r[:, 3] - r[:, 2]), [-8.15, 4.36], atol=.005)

    def test_post_cost_weights(self):
        self.assertEqual(rebalance([.6, .4], [.6, .4]), 1)
        q = rebalance([.6, .4], [.75, .25])
        self.assertAlmostEqual(1 - q, .0005 * ((.75 - .6*q) + (.4*q - .25)))

    def test_drift_and_daily_drawdown(self):
        # Invented data. Stocks double before the sample and dip mid-period.
        prices = {"2019-12-02": (50, 100), "2020-01-02": (100, 100),
                  "2020-01-15": (50, 100), "2020-02-03": (100, 100)}
        net, dd = replay(prices, [{"entry": "2020-01-02", "exit": "2020-02-03"}])
        q = (1 - .0005*.5) / (1 - .0005*.2)
        self.assertAlmostEqual(net[0], q - 1)
        self.assertAlmostEqual(dd, .7*q - 1)


if __name__ == "__main__":
    unittest.main()
