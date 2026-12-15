"""Invented accounting cases plus checks against aggregate historical outcomes."""
import unittest
import numpy as np

from allocations import market_path, period, stock_bond, style_weights, switch
from market import evaluate_market


class AllocationChecks(unittest.TestCase):
    def test_styles(self):
        weights = style_weights()
        np.testing.assert_allclose(weights, [.2, .2, .2, .35, .05])
        np.testing.assert_allclose(style_weights(.5, .1, .4), [.15, .15, .2, .4, .1])
        np.testing.assert_allclose(period(weights, weights, [.1, 0, 0, 0, 0]),
                                   [.22, .2, .2, .35, .05])
        with self.assertRaises(ValueError):
            style_weights(.9, .2)

    def test_full_switch_charges_both_sides(self):
        sessions = [((1, 1), (1, 1), switch(True)), ((1, 1), (1, 1), switch(False))]
        start, end = market_path(sessions)
        self.assertAlmostEqual(start, 1 / 1.001)
        self.assertAlmostEqual(end / start, .999 / 1.001)

    def test_fixed_mix_drifts_between_trades(self):
        points = [((1, 1), (1.10, 1), stock_bond()), ((1, 1), (1.10, 1), None)]
        self.assertAlmostEqual(list(market_path(points))[-1], (.6 * 1.21 + .4) / 1.001)

    def test_market_summary(self):
        scores = evaluate_market()
        self.assertEqual(len(scores), 6)
        for bond, fixed, timed in [("IEF", 9.32, 7.89), ("TLT", 9.03, 6.56)]:
            self.assertAlmostEqual(100 * scores[bond + "_fixed_60_40"], fixed, places=2)
            self.assertAlmostEqual(100 * scores[bond + "_switch"], timed, places=2)


if __name__ == "__main__":
    unittest.main()
