# Strategy lab results (2026-12-17)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-02 to 2026-12-16, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3334 | -2.9% | -42.5% | -0.23 | +15.4% | -31.3% | +9.2% (SPY) | +9.3% | ❌ |
| sma_cross | 16 | 862 | +8.1% | -26.7% | 0.69 | +15.4% | -31.3% | +9.2% (SPY) | +10.7% | ❌ |
| momentum | 16 | 309 | +18.9% | -63.8% | 0.66 | +15.4% | -31.3% | +9.2% (SPY) | +33.1% | ✅ |
| momentum_buffer | 16 | 412 | +12.9% | -40.6% | 0.57 | +15.4% | -31.3% | +9.2% (SPY) | +24.0% | ❌ |
| rsi2 | 16 | 6706 | -70.8% | -100.0% | -6.36 | +15.4% | -31.3% | +9.2% (SPY) | +4.7% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
