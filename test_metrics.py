import unittest
from risk_toolkit import (historical_var, historical_cvar, max_drawdown,
                          sharpe_ratio, simulate_returns)


class MetricTests(unittest.TestCase):
    def test_var_known_values(self):
        r = [-0.05, -0.04, -0.03] + [0.01] * 97
        self.assertAlmostEqual(historical_var(r, 0.95), 0.0)  # tail is only 3% of data
        self.assertAlmostEqual(historical_var(r, 0.98), 0.04)  # 2nd-worst day of 100

    def test_cvar_at_least_var(self):
        r = simulate_returns()
        self.assertGreaterEqual(historical_cvar(r), historical_var(r) - 1e-12)

    def test_max_drawdown_simple(self):
        self.assertAlmostEqual(max_drawdown([0.10, -0.50, 0.20]), 0.5)

    def test_no_drawdown_when_always_up(self):
        self.assertEqual(max_drawdown([0.01, 0.02, 0.03]), 0.0)

    def test_sharpe_zero_vol(self):
        self.assertEqual(sharpe_ratio([0.01, 0.01, 0.01]), 0.0)

    def test_empty_var_raises(self):
        with self.assertRaises(ValueError):
            historical_var([])


if __name__ == "__main__":
    unittest.main()
