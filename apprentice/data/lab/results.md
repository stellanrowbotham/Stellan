# Strategy lab results (2026-12-24)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-09 to 2026-12-23, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3320 | -2.6% | -40.8% | -0.20 | +15.9% | -31.3% | +9.6% (SPY) | +9.6% | ❌ |
| sma_cross | 16 | 858 | +8.5% | -26.7% | 0.73 | +15.9% | -31.3% | +9.6% (SPY) | +10.9% | ❌ |
| momentum | 16 | 320 | +13.1% | -48.3% | 0.53 | +15.9% | -31.3% | +9.6% (SPY) | +27.1% | ❌ |
| momentum_buffer | 16 | 429 | +13.6% | -37.5% | 0.59 | +15.9% | -31.3% | +9.6% (SPY) | +28.9% | ❌ |
| rsi2 | 16 | 6702 | -70.7% | -100.0% | -6.39 | +15.9% | -31.3% | +9.6% (SPY) | +4.3% | ❌ |

Passing rules: none

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
