# Strategy lab results (2026-12-03)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-19 to 2026-12-02, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3327 | -2.4% | -42.1% | -0.18 | +16.1% | -30.1% | +9.8% (SPY) | +9.9% | ❌ |
| sma_cross | 16 | 911 | +8.6% | -25.5% | 0.74 | +16.1% | -30.1% | +9.8% (SPY) | +11.2% | ❌ |
| momentum | 16 | 357 | +14.2% | -52.0% | 0.56 | +16.1% | -30.1% | +9.8% (SPY) | +35.0% | ❌ |
| momentum_buffer | 16 | 438 | +14.6% | -40.5% | 0.63 | +16.1% | -30.1% | +9.8% (SPY) | +24.1% | ❌ |
| rsi2 | 16 | 6722 | -70.9% | -100.0% | -6.35 | +16.1% | -30.1% | +9.8% (SPY) | +4.8% | ❌ |

Passing rules: none

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
