# Strategy lab results (2026-12-10)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-26 to 2026-12-09, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3335 | -2.6% | -42.2% | -0.21 | +15.9% | -30.1% | +9.5% (SPY) | +9.6% | ❌ |
| sma_cross | 16 | 863 | +8.4% | -25.5% | 0.72 | +15.9% | -30.1% | +9.5% (SPY) | +11.3% | ❌ |
| momentum | 16 | 405 | +13.9% | -57.8% | 0.57 | +15.9% | -30.1% | +9.5% (SPY) | +33.1% | ❌ |
| momentum_buffer | 16 | 408 | +14.1% | -40.5% | 0.60 | +15.9% | -30.1% | +9.5% (SPY) | +24.5% | ❌ |
| rsi2 | 16 | 6698 | -70.8% | -100.0% | -6.34 | +15.9% | -30.1% | +9.5% (SPY) | +4.9% | ❌ |

Passing rules: none

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
