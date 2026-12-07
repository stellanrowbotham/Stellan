# Strategy lab results (2026-12-07)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-23 to 2026-12-04, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3323 | -2.5% | -41.9% | -0.19 | +15.9% | -30.1% | +9.6% (SPY) | +9.8% | ❌ |
| sma_cross | 16 | 863 | +8.6% | -25.5% | 0.73 | +15.9% | -30.1% | +9.6% (SPY) | +11.3% | ❌ |
| momentum | 16 | 316 | +19.2% | -55.1% | 0.69 | +15.9% | -30.1% | +9.6% (SPY) | +38.7% | ✅ |
| momentum_buffer | 16 | 370 | +16.0% | -36.0% | 0.67 | +15.9% | -30.1% | +9.6% (SPY) | +29.8% | ✅ |
| rsi2 | 16 | 6712 | -70.8% | -100.0% | -6.35 | +15.9% | -30.1% | +9.6% (SPY) | +5.0% | ❌ |

Passing rules: momentum, momentum_buffer

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
