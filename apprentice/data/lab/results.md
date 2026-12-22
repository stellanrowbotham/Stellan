# Strategy lab results (2026-12-22)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-07 to 2026-12-21, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3327 | -2.8% | -42.6% | -0.22 | +15.7% | -31.2% | +9.5% (SPY) | +9.4% | ❌ |
| sma_cross | 16 | 856 | +8.3% | -26.7% | 0.71 | +15.7% | -31.2% | +9.5% (SPY) | +10.6% | ❌ |
| momentum | 16 | 311 | +24.0% | -42.9% | 0.80 | +15.7% | -31.2% | +9.5% (SPY) | +41.6% | ✅ |
| momentum_buffer | 16 | 405 | +13.7% | -50.3% | 0.60 | +15.7% | -31.2% | +9.5% (SPY) | +26.0% | ❌ |
| rsi2 | 16 | 6703 | -70.8% | -100.0% | -6.36 | +15.7% | -31.2% | +9.5% (SPY) | +4.0% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
