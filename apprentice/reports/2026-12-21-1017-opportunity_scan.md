# Research report: Monday December 21, 2026, 10:17 AM ET

Account: **$854.30 CAD** · Profit/loss: **−$145.70** · Cash $557.36

> Every idea below is a *guess with reasons*, not a promise. A high score does not mean a trade will work.

## What's happening in the markets (in plain words)
The momentum rule's Dec 21 rebalance filled at the open: AAPL sold at about 340.57 (+C$1.17), V at about 429.71 (-C$1.31) and WMT at about 119.85 (-C$2.42), all rule exits. New buys after the news check: AMD (momentum, signal sg-682c9133813d) and AAPL (momentum_buffer, signal sg-02c2830426b7), both filled. The momentum_buffer rule also signalled V and WMT, but only 2 buys are allowed per scan. AAPL was sold and bought back on the same day because the two rules disagree; this is churn, and a cooldown rule is still awaiting Stellan's approval. Account C$854.30.

## Bottom line

**No trade: current opportunities do not meet the required criteria.**

## What I actually checked
- Kraken market data
- Finnhub
- news search: AMD export controls
- news search: Apple ETF selling, Micron memory deal, Magnificent 7 2026 returns

## Limits of this report
- Alpha Vantage's daily budget is used up.
- 7 crypto pairs are not listed on Kraken in CAD.
- Earnings dates for AMD and AAPL were not checked against a calendar (assumed late January, unverified).
- V and WMT buy signals were skipped because of the 2-buys-per-scan limit.

## Words to know
- Stop-loss: a price where we sell automatically to stop a loss from getting bigger.
- Target: the price where we plan to take the profit.
- Reward-to-risk: how much we could win for each $1 we could lose. 2 means win $2 for every $1 risked.
- RSI: a 0-100 score of how fast the price has been rising. Over 70 can mean 'ran up too fast'; under 30 'fell too fast'.
- Moving average: the average price over the last N days. It shows the trend.
- Brier score: how good the predictions are. 0 is perfect, and 0.25 is what guessing 50/50 would get.
