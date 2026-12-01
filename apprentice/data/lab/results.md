# Strategy lab results (2026-12-01)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-17 to 2026-11-30, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3323 | -2.5% | -42.0% | -0.19 | +16.0% | -30.1% | +9.7% (SPY) | +9.8% | ❌ |
| sma_cross | 16 | 857 | +8.6% | -25.5% | 0.74 | +16.0% | -30.1% | +9.7% (SPY) | +10.8% | ❌ |
| momentum | 16 | 321 | +12.8% | -51.7% | 0.53 | +16.0% | -30.1% | +9.7% (SPY) | +38.2% | ❌ |
| momentum_buffer | 16 | 401 | +15.0% | -47.6% | 0.64 | +16.0% | -30.1% | +9.7% (SPY) | +27.1% | ❌ |
| rsi2 | 16 | 6722 | -70.7% | -100.0% | -6.33 | +16.0% | -30.1% | +9.7% (SPY) | +5.7% | ❌ |

Passing rules: none

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
