# Strategy lab results (2026-12-18)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-05 to 2026-12-17, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3337 | -2.8% | -42.1% | -0.22 | +15.7% | -31.3% | +9.4% (SPY) | +9.1% | ❌ |
| sma_cross | 16 | 861 | +8.3% | -26.7% | 0.71 | +15.7% | -31.3% | +9.4% (SPY) | +10.7% | ❌ |
| momentum | 16 | 325 | +13.3% | -39.3% | 0.55 | +15.7% | -31.3% | +9.4% (SPY) | +28.5% | ❌ |
| momentum_buffer | 16 | 416 | +13.6% | -41.0% | 0.59 | +15.7% | -31.3% | +9.4% (SPY) | +30.0% | ❌ |
| rsi2 | 16 | 6714 | -70.9% | -100.0% | -6.35 | +15.7% | -31.3% | +9.4% (SPY) | +4.5% | ❌ |

Passing rules: none

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
