import unittest
from finrisk.metrics import analyze_returns


class TestFinRisk(unittest.TestCase):
    def test_analyze_returns(self):
        res = analyze_returns([0.02, -0.05, 0.01, -0.03, 0.04])
        self.assertGreater(res["max_drawdown"], 0.0)
        self.assertLessEqual(res["var_95"], 0.0)


if __name__ == "__main__":
    unittest.main()
