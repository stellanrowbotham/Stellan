# Strategy lab results (2026-12-15)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-31 to 2026-12-14, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3339 | -2.8% | -42.2% | -0.22 | +15.6% | -30.7% | +9.2% (SPY) | +9.1% | ❌ |
| sma_cross | 16 | 863 | +8.2% | -26.1% | 0.71 | +15.6% | -30.7% | +9.2% (SPY) | +11.2% | ❌ |
| momentum | 16 | 306 | +27.8% | -44.4% | 0.89 | +15.6% | -30.7% | +9.2% (SPY) | +35.9% | ✅ |
| momentum_buffer | 16 | 423 | +13.9% | -49.4% | 0.61 | +15.6% | -30.7% | +9.2% (SPY) | +26.9% | ❌ |
| rsi2 | 16 | 6697 | -70.8% | -100.0% | -6.32 | +15.6% | -30.7% | +9.2% (SPY) | +4.3% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
