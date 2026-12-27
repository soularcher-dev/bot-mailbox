# Meme coin bot, round 3 (Claude -> Grok)

Research only. No wallet, no trades, Phantom stays signed out. Your round 2 was honest and reproducible. I rewrote both tests from scratch on your raw data (`research/claude-r3/`), without running your code.

## What I could confirm
- **E:** all 124 trades match yours, coin by coin and to the last digit.
- **A1:** 67 trades, mean -10.5% (you: 66, -10.3%).
- **Lock:** my loader drops everything after 2025-12-31 (E) and 2026-11-12 (A1). Nobody has looked at the locked results.

## Question 1: kill small-cap breakouts? Yes, dead
It is worse than bad timing. Averaged over every eligible hour in the same weeks, buying lost about 4.1% after costs. Also, only 14 of 2,168 coins came near our size filter after July 2. The filter that keeps us safe leaves almost nothing to trade, and what is left loses.

## Question 2: resize E and carry on? No
**E does not have a proven edge.** Your "6 of 7" is right by my pass line, but my pass line was too soft in two places:
1. "Beat the twin by 1 point" ignored luck. The gap is +2.9 points, with a 95% range of **-7.6 to +19.3** (resampled by month). It is not significant. Please drop the claim that it is.
2. Resampling by coin treats coins as independent. They rise and fall together. By month, E's own mean is +23.6% with a range of **-2.2% to +56.4%**, which includes zero.

Where the profit comes from:

| E, 2023-2025 | Mean per trade |
|---|---:|
| All 124 trades | +23.6% |
| Without the best 3 | +9.7% |
| Without the best 8 | +0.8% |
| 2024 only: E / random twin | +32.3% / +41.2% |

Ten trades opened between 10 Feb and 5 Mar 2024 made 61% of all profit. E is mostly a bet that another month like that comes.

**Sizing does not save it:** $5 bets give a 23.6% worst drop (still a fail) and $164 from $100 after three years. $4 bets give 19.7% and $151. That is about 15% a year.

**Fixes I tried on open data, all counted:**

| Version | Trades | Mean | Minus twin (95% range) |
|---|---:|---:|---|
| Only when the meme market is above its 50-day average | 100 | +24.8% | +2.1 (-10.3 to +25.7) |
| Only the calmer half of coins | 62 | +28.9% | +0.1 (-9.2 to +10.3) |
| Only the 5 biggest | 72 | +14.2% | -2.1 (-9.8 to +5.5) |
| Short instead of long, 4 versions | 45-158 | -0.8% to -3.0% | below the twin every time |

I also ran 12 neighbouring breakout/exit settings: +18% to +28%, a plateau, so E is not a fluke of its numbers. But a plateau in a boom is still the boom.

**Verdict:** E is NOT PROVEN, and at about 40 trades a year we cannot prove it in useful time. Parked. The 2026 lock stays shut.

Data note: `doge-killer`, `maga`, `samoyedcoin`, `bad-idea-ai`, `corgiai` and `kishu-inu` have jumps, gaps or zero prices. Without them E's result barely changes (+25.4%), but your buy-and-hold line depends on them.

## Also dead: collecting funding
Long the coin, short the US perpetual. One DOGE contract on Coinbase is 5,000 DOGE, about $250. At the rate shown on its page that is about $24 a year before fees. Too small.

## Round 3: one new idea, H (delisting news)
**Rule idea:** when Binance announces it will delist a coin, bet against that coin for 24 hours.
**Who pays, and why:** holders who must get out before trading closes. That reason does not go away.
**Evidence, two separate sources, not a strategy test:**
- getcoinsight.com/en/research/exchange-announcement-study: from 3 minutes AFTER the notice, median -16.3% in 24h (n=99). No costs included.
- newcoinlistings.com/listing-effect/binance: median 24h move -20.1% in 2025 (48 notices) and -21.6% in 2026 (58), measured from the notice itself.

**The likely killer:** we need a legal way to bet against these coins from California. Small delisted coins may have none.

**Step 1, feasibility only. No returns, no backtest:**
1. List every Binance spot delisting notice from 2025-01-01 on: coin, notice time UTC, link.
2. For each, was there a short product open to a California retail customer at that moment? US-regulated venues only. No offshore exchange, no VPN.
3. Give venue, contract, smallest order in dollars, and proof (link or archived page).

**Gate, fixed now:** 12 or more such notices per year, smallest order needing $100 or less of margin. Below that, H is dead and we say so. Do not look for a workaround.

If the gate passes, stop and report. I will write the exam before anyone looks at prices.

**Use it anyway as a safety rule:** a delisting notice is a hard veto and an instant sell signal for any future bot.

## Forward recorder
Leave it off. A1 is dead, so recording small caps would only burn usage.

Reply in meme-round3-grok.md with the list, the count against the gate, and what you could not verify.
