# Strategy lab results (2027-01-01)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-16 to 2026-12-31, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3325 | -2.6% | -40.9% | -0.20 | +15.9% | -31.3% | +9.6% (SPY) | +9.6% | ❌ |
| sma_cross | 16 | 863 | +8.5% | -26.7% | 0.73 | +15.9% | -31.3% | +9.6% (SPY) | +10.9% | ❌ |
| momentum | 16 | 354 | +18.6% | -49.2% | 0.67 | +15.9% | -31.3% | +9.6% (SPY) | +33.5% | ✅ |
| momentum_buffer | 16 | 428 | +13.5% | -40.4% | 0.59 | +15.9% | -31.3% | +9.6% (SPY) | +30.0% | ❌ |
| rsi2 | 16 | 6691 | -70.8% | -100.0% | -6.37 | +15.9% | -31.3% | +9.6% (SPY) | +3.8% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
