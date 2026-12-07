# portfolio-risk-toolkit

Dependency-free Python functions for the risk numbers people actually ask about:

- Historical **VaR** and **CVaR** (expected shortfall)
- **Maximum drawdown**
- Annualised **Sharpe ratio**
- A seeded synthetic return generator so every example is reproducible

```
python demo.py
python -m unittest discover
```

## Honest caveats
- Historical VaR assumes the past resembles the future and says nothing about losses beyond the sample.
- The demo uses Gaussian synthetic returns; real returns have fatter tails, so real VaR/CVaR will be worse.
- Educational code, not investment advice.

Written with AI assistance and reviewed by the author. MIT licensed.
