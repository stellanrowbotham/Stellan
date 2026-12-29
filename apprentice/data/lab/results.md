# Strategy lab results (2026-12-29)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-13 to 2026-12-28, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3322 | -2.5% | -40.7% | -0.20 | +16.0% | -31.3% | +9.7% (SPY) | +9.7% | ❌ |
| sma_cross | 16 | 858 | +8.6% | -26.7% | 0.73 | +16.0% | -31.3% | +9.7% (SPY) | +10.9% | ❌ |
| momentum | 16 | 390 | +16.4% | -47.6% | 0.63 | +16.0% | -31.3% | +9.7% (SPY) | +37.4% | ✅ |
| momentum_buffer | 16 | 366 | +16.4% | -40.4% | 0.68 | +16.0% | -31.3% | +9.7% (SPY) | +31.3% | ✅ |
| rsi2 | 16 | 6686 | -70.6% | -100.0% | -6.36 | +16.0% | -31.3% | +9.7% (SPY) | +4.3% | ❌ |

Passing rules: momentum, momentum_buffer

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
