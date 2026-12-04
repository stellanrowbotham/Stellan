# Strategy lab results (2026-12-04)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-22 to 2026-12-03, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3322 | -2.5% | -41.9% | -0.19 | +16.0% | -30.1% | +9.7% (SPY) | +9.8% | ❌ |
| sma_cross | 16 | 913 | +8.5% | -25.5% | 0.73 | +16.0% | -30.1% | +9.7% (SPY) | +10.7% | ❌ |
| momentum | 16 | 389 | +19.6% | -50.7% | 0.71 | +16.0% | -30.1% | +9.7% (SPY) | +35.2% | ✅ |
| momentum_buffer | 16 | 400 | +13.5% | -46.2% | 0.59 | +16.0% | -30.1% | +9.7% (SPY) | +28.5% | ❌ |
| rsi2 | 16 | 6695 | -70.7% | -100.0% | -6.34 | +16.0% | -30.1% | +9.7% (SPY) | +4.9% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
