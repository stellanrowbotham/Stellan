# Strategy lab results (2026-12-11)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-29 to 2026-12-10, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3332 | -2.7% | -42.0% | -0.21 | +15.6% | -30.2% | +9.3% (SPY) | +9.5% | ❌ |
| sma_cross | 16 | 866 | +8.3% | -25.5% | 0.71 | +15.6% | -30.2% | +9.3% (SPY) | +11.2% | ❌ |
| momentum | 16 | 317 | +24.5% | -45.9% | 0.81 | +15.6% | -30.2% | +9.3% (SPY) | +37.0% | ✅ |
| momentum_buffer | 16 | 400 | +14.1% | -40.0% | 0.62 | +15.6% | -30.2% | +9.3% (SPY) | +27.3% | ❌ |
| rsi2 | 16 | 6675 | -70.6% | -100.0% | -6.31 | +15.6% | -30.2% | +9.3% (SPY) | +4.9% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
