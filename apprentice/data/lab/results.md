# Strategy lab results (2026-12-16)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-02-01 to 2026-12-15, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3346 | -2.9% | -42.4% | -0.23 | +15.4% | -31.3% | +9.1% (SPY) | +9.0% | ❌ |
| sma_cross | 16 | 911 | +8.1% | -26.7% | 0.70 | +15.4% | -31.3% | +9.1% (SPY) | +10.8% | ❌ |
| momentum | 16 | 277 | +23.7% | -50.6% | 0.79 | +15.4% | -31.3% | +9.1% (SPY) | +32.5% | ✅ |
| momentum_buffer | 16 | 416 | +12.7% | -51.2% | 0.56 | +15.4% | -31.3% | +9.1% (SPY) | +27.1% | ❌ |
| rsi2 | 16 | 6714 | -70.9% | -100.0% | -6.36 | +15.4% | -31.3% | +9.1% (SPY) | +4.3% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
