# Strategy lab results (2026-11-30)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-16 to 2026-11-27, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3317 | -2.4% | -41.9% | -0.18 | +16.1% | -30.1% | +9.7% (SPY) | +9.9% | ❌ |
| sma_cross | 16 | 855 | +8.7% | -25.5% | 0.74 | +16.1% | -30.1% | +9.7% (SPY) | +11.2% | ❌ |
| momentum | 16 | 328 | +18.9% | -46.4% | 0.68 | +16.1% | -30.1% | +9.7% (SPY) | +33.3% | ✅ |
| momentum_buffer | 16 | 368 | +16.3% | -36.7% | 0.67 | +16.1% | -30.1% | +9.7% (SPY) | +31.9% | ✅ |
| rsi2 | 16 | 6694 | -70.7% | -100.0% | -6.35 | +16.1% | -30.1% | +9.7% (SPY) | +4.8% | ❌ |

Passing rules: momentum, momentum_buffer

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
