# Strategy lab results (2026-12-21)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-06 to 2026-12-18, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3329 | -2.8% | -42.4% | -0.22 | +15.7% | -31.3% | +9.4% (SPY) | +9.5% | ❌ |
| sma_cross | 16 | 862 | +8.3% | -26.7% | 0.71 | +15.7% | -31.3% | +9.4% (SPY) | +10.7% | ❌ |
| momentum | 16 | 333 | +26.1% | -40.6% | 0.85 | +15.7% | -31.3% | +9.4% (SPY) | +31.2% | ✅ |
| momentum_buffer | 16 | 364 | +16.4% | -39.2% | 0.68 | +15.7% | -31.3% | +9.4% (SPY) | +31.2% | ✅ |
| rsi2 | 16 | 6688 | -70.8% | -100.0% | -6.32 | +15.7% | -31.3% | +9.4% (SPY) | +3.7% | ❌ |

Passing rules: momentum, momentum_buffer

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
