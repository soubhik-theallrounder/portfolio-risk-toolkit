import random
from math import sqrt
from statistics import mean, stdev


def simulate_returns(n=750, mu=0.0004, sigma=0.01, seed=11):
    """Synthetic daily returns (Gaussian). For demonstration only."""
    rng = random.Random(seed)
    return [rng.gauss(mu, sigma) for _ in range(n)]


def historical_var(returns, level=0.95):
    """Historical Value-at-Risk: the loss not exceeded with probability `level`, returned as a positive number (floored at 0)."""
    if not returns:
        raise ValueError("no returns")
    s = sorted(returns)
    idx = max(0, int((1 - level) * len(s)) - 1)
    return max(0.0, -s[idx])


def historical_cvar(returns, level=0.95):
    """Expected shortfall: average loss in the tail beyond VaR."""
    s = sorted(returns)
    k = max(1, int((1 - level) * len(s)))
    return -mean(s[:k])


def equity_curve(returns, start=1.0):
    v, out = start, []
    for r in returns:
        v *= 1 + r
        out.append(v)
    return out


def max_drawdown(returns):
    peak, worst = float("-inf"), 0.0
    for v in equity_curve(returns):
        peak = max(peak, v)
        worst = max(worst, (peak - v) / peak)
    return worst


def sharpe_ratio(returns, risk_free_daily=0.0, periods=252):
    ex = [r - risk_free_daily for r in returns]
    sd = stdev(ex)
    return 0.0 if sd == 0 else mean(ex) / sd * sqrt(periods)
