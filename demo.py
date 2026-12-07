from risk_toolkit import (simulate_returns, historical_var, historical_cvar,
                          max_drawdown, sharpe_ratio)

r = simulate_returns()
print(f"VaR 95%   : {historical_var(r):.2%}")
print(f"CVaR 95%  : {historical_cvar(r):.2%}")
print(f"Max DD    : {max_drawdown(r):.2%}")
print(f"Sharpe    : {sharpe_ratio(r):.2f}")
print("(synthetic returns; illustrative only, not investment advice)")
