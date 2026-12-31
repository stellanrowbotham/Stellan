# Strategy lab results (2026-12-31)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-15 to 2026-12-30, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3323 | -2.6% | -41.4% | -0.20 | +15.9% | -31.3% | +9.5% (SPY) | +9.3% | ❌ |
| sma_cross | 16 | 858 | +8.5% | -26.7% | 0.72 | +15.9% | -31.3% | +9.5% (SPY) | +10.8% | ❌ |
| momentum | 16 | 316 | +16.8% | -49.8% | 0.62 | +15.9% | -31.3% | +9.5% (SPY) | +36.6% | ✅ |
| momentum_buffer | 16 | 374 | +15.9% | -47.8% | 0.65 | +15.9% | -31.3% | +9.5% (SPY) | +28.4% | ✅ |
| rsi2 | 16 | 6714 | -70.9% | -100.0% | -6.39 | +15.9% | -31.3% | +9.5% (SPY) | +4.0% | ❌ |

Passing rules: momentum, momentum_buffer

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
