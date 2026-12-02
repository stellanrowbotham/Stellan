# Strategy lab results (2026-12-02)

Every number below comes from test years the rule was **not** tuned on, after trading costs.

## us_stocks_etfs (2007-01-18 to 2026-12-01, 25 assets)

| Rule | Test folds | Trades | Yearly return | Worst drop | Sharpe | Buy & hold yearly | Buy & hold worst drop | Index only yearly | If USD held: yearly | Passes? |
|---|---|---|---|---|---|---|---|---|---|---|
| trend | 16 | 3323 | -2.4% | -42.2% | -0.18 | +16.2% | -30.1% | +9.9% (SPY) | +9.9% | ❌ |
| sma_cross | 16 | 861 | +8.8% | -25.5% | 0.75 | +16.2% | -30.1% | +9.9% (SPY) | +10.8% | ❌ |
| momentum | 16 | 377 | +19.2% | -57.5% | 0.69 | +16.2% | -30.1% | +9.9% (SPY) | +35.0% | ✅ |
| momentum_buffer | 16 | 419 | +10.9% | -50.5% | 0.51 | +16.2% | -30.1% | +9.9% (SPY) | +26.1% | ❌ |
| rsi2 | 16 | 6718 | -70.7% | -100.0% | -6.34 | +16.2% | -30.1% | +9.9% (SPY) | +5.4% | ❌ |

Passing rules: momentum

## Limits

- Asset list is today's survivors (companies that did badly and vanished are missing), which flatters results.
- End-of-day prices only; real fills can be worse.
- US results include the 1.5% currency conversion on every buy and sell (about 3.3% per round trip with spreads).
- Canadian (TSX) stocks have no cached daily history yet, so the lab tests US stocks and ETFs (EWC stands in for Canada).
- Past results do not guarantee future results.
