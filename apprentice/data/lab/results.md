# Strategy lab results (2026-12-30)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-14 to 2026-12-29, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3321 | -2.6% | -41.0% | -0.20 | +15.9% | -31.2% | +9.6% (SPY) | +9.4% | ❌ |
| sma_cross | 16 | 860 | +8.5% | -26.6% | 0.73 | +15.9% | -31.2% | +9.6% (SPY) | +10.5% | ❌ |
| momentum | 16 | 329 | +20.9% | -46.7% | 0.73 | +15.9% | -31.2% | +9.6% (SPY) | +32.9% | ✅ |
| momentum_buffer | 16 | 420 | +13.9% | -49.6% | 0.61 | +15.9% | -31.2% | +9.6% (SPY) | +27.4% | ❌ |
| rsi2 | 16 | 6695 | -70.7% | -100.0% | -6.36 | +15.9% | -31.2% | +9.6% (SPY) | +4.4% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
