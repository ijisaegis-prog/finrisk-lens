"""FinRisk Lens: Paper-only portfolio max-drawdown & historical VaR analyzer."""
from typing import List, Dict


def analyze_returns(returns: List[float]) -> Dict[str, float]:
    if not returns:
        return {"max_drawdown": 0.0, "var_95": 0.0}
    equity, peak, max_dd = 1.0, 1.0, 0.0
    for r in returns:
        equity *= (1.0 + r)
        peak = max(peak, equity)
        max_dd = max(max_dd, (peak - equity) / peak)
    sorted_r = sorted(returns)
    idx = max(0, int(0.05 * len(sorted_r)) - 1)
    return {"max_drawdown": round(max_dd, 4), "var_95": round(sorted_r[idx], 4)}
