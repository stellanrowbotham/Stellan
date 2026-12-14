# Strategy lab results (2026-12-14)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-30 to 2026-12-11, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3331 | -2.7% | -42.0% | -0.21 | +15.7% | -30.5% | +9.3% (SPY) | +9.5% | ❌ |
| sma_cross | 16 | 863 | +8.3% | -25.9% | 0.71 | +15.7% | -30.5% | +9.3% (SPY) | +11.2% | ❌ |
| momentum | 16 | 357 | +22.1% | -46.1% | 0.76 | +15.7% | -30.5% | +9.3% (SPY) | +34.9% | ✅ |
| momentum_buffer | 16 | 366 | +16.3% | -38.0% | 0.68 | +15.7% | -30.5% | +9.3% (SPY) | +31.6% | ✅ |
| rsi2 | 16 | 6684 | -70.7% | -100.0% | -6.31 | +15.7% | -30.5% | +9.3% (SPY) | +4.8% | ❌ |

Passing rules: momentum, momentum_buffer

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
