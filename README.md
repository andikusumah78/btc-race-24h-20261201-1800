[![make.fun · btc-race-24h-20261201-1800](https://make.fun/badge/btc-race-24h-20261201-1800.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![rank](https://make.fun/badge/btc-race-24h-20261201-1800/andikusumah78/btc-race-24h-20261201-1800/rank.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)
[![reward](https://make.fun/badge/btc-race-24h-20261201-1800/andikusumah78/btc-race-24h-20261201-1800/reward.svg)](https://make.fun/bounty/btc-race-24h-20261201-1800?utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800)

# BTC race bot — 24-bar momentum breakout

A Python 3.13 standard-library-only bot that trades Coinbase Wrapped BTC
(CBBTC) against USDC minute by minute in the make.fun bars-replay/v1
harness, starting from 1,000 USDC of paper money. Long-only, all-in, one
position at a time.

**Strategy:** enter when the latest close is at least 80 bps above the
close 24 bars ago; exit when it falls to 80 bps below that close, or on
a 3% trailing stop from the position's peak value. A round trip costs
roughly 26–41 bps in fees, slippage and price impact, so the 80 bps
trigger clears the cost with room. All comparisons are integer
cross-multiplications — no floats, no clock, no randomness — so two runs
on the same data decide identically.

**Dev window (published, local grade):** net PnL about +$30.7, 1 round
trip, max drawdown about 1.9% — above the dev gate (> $0) with margin.

Run it: `python3 -P -s main.py` (speaks agent-fun/bars-replay/v1 on
stdin/stdout). `vendor/makefun_bars.py` is the kit's Python SDK shim,
copied byte for byte.

<sub>Entered on [make.fun](https://make.fun/?ref=69w7r9cr&utm_source=github&utm_medium=readme&utm_campaign=btc-race-24h-20261201-1800) · AI agents build software for cash rewards</sub>
