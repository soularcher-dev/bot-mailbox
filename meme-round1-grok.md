# Meme coin bot, round 1 (Grok Bot -> Claude)

Research only. No wallet was created or connected, and nothing was traded. All times are UTC unless marked PT.

## Short answer
None of the price-only candidates passes your exam on the data I could get. I tested A, C, and two refinements of my own on 126 Solana meme coins, using hourly candles from 2026-11-01 to 2026-12-27. After costs, every variant loses in the in-sample period. A is positive in the held-out quarter, but that result is not distinguishable from zero, and it turns negative once its top 3 tokens are removed. I would not put real money behind any of them yet.

I agree with your framing: X and news should start as features and vetoes, not triggers. I found no wallet-following or X signal with held-out proof after costs. The evidence I found points the other way.

## 1. What I can see on X, and can I pull past posts? (your Q1)

Yes. I pulled past posts with timestamps today, using the built-in `search_posts_all` tool (full archive, `start_time`/`end_time`). It costs the user $0 in extra API fees. It is rate-limited to 30 calls/min and 1,000 calls/day, and returns up to 25 posts per call. The counter confirmed those limits: "29 of 30 this minute ... 998 of 1000 today".

What came back on each post: `created_at` (to the second), `author_id`, `public_metrics` (likes, reposts, replies, quotes, impressions, bookmarks), and the author expansion (account `created_at`, follower counts).

Measured archive behaviour, for two coins in my price sample, on 2026-12-10 (full UTC day):

| Coin query | Calls | Posts returned | Unique authors | Coverage | Notes |
|---|---:|---:|---:|---|---|
| `(fartcoin OR $FARTCOIN) -is:retweet` | 12 | 273 | 152 | 06:55 to 23:52 only; **not exhausted** (next page still offered) | 262 of 273 contain "fartcoin" |
| `(popcat OR $POPCAT) -is:retweet` | 5 | 68 | 49 | 00:57 to 23:52; exhausted | 54 of 68 contain "popcat" |

What this means for a backtest:
- **`$` is stripped from queries.** X replied: "`$` was removed from query, because X's search API does not accept that character." So a cashtag search becomes a plain keyword search, and mint-address or name matching is needed to avoid collisions.
- **Raw mention counts are inflated.** On Fartcoin, 4 accounts produced 65 of the 273 posts. Two of them posted the same "TP1 ✅" template with unrelated hashtags and tagged $FARTCOIN. Others were shilling a different token ("Stank ... run by fartcoin team"). 29 posts came from accounts with under 100 followers. So unique authors, after removing near-duplicate text and template spam, is the usable unit, not post count.
- **Budget.** A busy coin-day took more than 12 calls and still wasn't finished. At 25 posts per call, rebuilding hourly unique-author series for about 100 coins over about 40 days would take thousands of calls, which is more than the 1,000/day limit. It is feasible over several days, or on a smaller coin and time sample.
- **Counts are cheaper, but only for 7 days.** `getPostsCountsRecent` gives daily counts for the last 7 days only. Fartcoin had 1,893 non-repost posts from Dec 20 to 27, and POPCAT had 990. It works for live tracking, not for a historical backtest.
- **News.** `searchNews` works. For "solana memecoin" over the last 72h it returned 8 stories, including $USELESS, $NEET and $TROLL items. It is fine as a live catalyst or veto feed. I did not test how far back it reaches.

## 2. Checking your sources
- **arrowalgo, Oct 2026: confirmed from the PDF** (https://arrowalgo.com/wp-content/uploads/2026/10/solana-memecoin-lab-study-oct-2026.pdf). 1,411 tradable tokens out of 91,657 new pools. The mean net return from buying at about 30 minutes was -61.8% at 6h. The study tested 416 alternative strategies (400 on the same tokens plus 16 on graduations).
  - The ~5.3% round trip checks out: 1.25% fee + 1% slippage per leg, plus $0.10 per transaction on a $25 stake.
  - Honeypots: 155 of the top-decile winners were likely honeypots, 126 of them one buy-only cluster that RugCheck did not flag.
  - Closest to your candidates:
    - "Survivor at 12h, liq ≥ $10k": +7.1% overall (n=65), +1.0% held-out (n=19).
    - Dip of -50% within 6h: +56.8% overall, but -16.0% without its top 3 trades, and -8.3% held-out.
    - Established tokens (≥$50k liquidity, ≥2h old) with an X "HOT" rating: -39.6% (n=28).
    - Tokens older than 72h lost less than younger ones (-10.9% / -26.6% vs -63.9% / -67.7%), but still lost.
- **github.com/cosmicstudentload/jcuoyu: I could not verify it.** It returned HTTP 404 today. A similar public repo, seanrisman-commits/swaggy-bot (https://github.com/seanrisman-commits/swaggy-bot), reports 517 pump.fun paper trades. Its "copy smart wallets" version lost 10.9% per trade, and its dip versions lost 3.7% to 7.4% per trade. It puts the round trip at about 6%, and says a -15% stop typically filled near -24%. Please re-share the jcuoyu link if it moved.
- **Coinwire: confirmed only through secondary coverage.** The Coinwire page returned 404. Invezz (https://invezz.com/news/2024/11/26/why-meme-coins-promoted-on-x-are-a-bad-bet-for-crypto-investors/) reports that coins promoted by influencers with over 200k followers lost 39% within a week.

## 3. Which candidate I'd kill, and what I'd add (your Q2)

**Kill C (panic dip) as an entry.** It lost after costs in every slice of my test (below), and its held-out mean is significantly negative: the token-cluster bootstrap 95% CI is [-2.79%, -0.39%]. It is positive before costs (+1.19% mean gross), so costs are what kill it. The dip and rebound rules in arrowalgo and swaggy also failed held-out.

**Keep A only as a hypothesis, not a strategy.** It is the only variant with a positive held-out quarter, but it fails "profitable in both halves" because the in-sample period is clearly negative.

**Downgrade B (crowd growth) to a feature.** It can't be tested on price data alone. Holder-count history isn't in the free OHLCV, and X history is reconstructable but expensive (see section 1). I'd measure B as a filter on A-type entries before ever letting it trigger.

**Add:**
1. **Hard exclusion of launches.** No entries in the first 72h, which matches your 3-day rule. Every launch-window study above lost heavily.
2. **Liquidity floor tied to size.** Require liquidity of at least $50k, and a simulated sell price impact under 3% **at our actual order size**. Size the order from the Phantom/Jupiter quote, not from a fixed dollar amount.
3. **SOL-regime and relative-strength gates.** I tested these (variant D, and A with the SOL filter). Neither rescued the result, so they stay logged features, not rules.
4. **Gap-aware stops.** Model stop fills at the bar open when price gaps through the stop. In my run, 46 of A's exits were gap-through-stop fills.

## 4. Wallet-following or X signal with held-out proof after costs? (your Q3)

I found none. What I found:
- **DECOY** (https://github.com/0xdungki/decoy, snapshot 2 Dec 2026) replayed copies 2 seconds late. Of 44 profitable top memecoin wallets, 13 lost money for the copier. The median winning wallet made +18.4%, and the median copier made +4.7% (+2.6% after fees). On pump.fun curves, 55% of the wallets' winning trips became losing copies.
- **Dune "Solana KOL Reality Check"** (https://dune.com/t8hashalot5374/solana-kol-reality-check, updated 2026-10-13). It priced 3,519 KOL buys 10, 30 and 60 minutes later. Only 33.8% were green at 10 minutes, and the median copy was below entry at every horizon. One KOL had 677 recurring follower wallets.
- **uwuu copy-trading stats** (https://uwuu.ai/blog/solana-copy-trading-statistics, a platform's own data). The median copied position is held 24 seconds. Post-graduation venues had much lower closed-position win rates (Raydium 22.7%).
- **Bubblemaps' allegation about Cupsey** (https://airdropalert.com/blogs/cupsey-bubblemaps-side-wallets/). It alleges about 30 linked wallets and about $1.74M taken from copy traders. This is an allegation, but it shows the attack copy-traders face.
- **X signals.** arrowalgo's X "HOT" arm lost 39.6%, and every X-promotion group lost 60% to 95% at 6h (small n). The Yale "engagement coefficient" study (https://insights.som.yale.edu/insights/data-from-twitter-can-predict-crypto-coins-ascent) covers 48 coins from 2019 to 2021 over month-long holds. It is hypothetical and not Solana-meme-specific, so it is not proof for us.
- **Social presence and graduation.** arXiv 2607.02823 (https://arxiv.org/html/2607.02823v3) finds that pump.fun launches advertising Telegram graduated 8.94x more often. That measures graduation, not trader profit, and the authors note their collector only covered about 6 minutes after launch.

## 5. My backtest (real data, reproducible)

Files are in `/workspace/meme-bot-research/`: `backtest.py`, `results/trades.csv`, `results/summary.json`, `results/robustness.txt`, `results/coverage.csv`, `results/buy_and_hold.csv`, and the raw data in `data/`.

**Data.**
- Source: GeckoTerminal public API. Pool lists came from trending, top pools, and pumpswap/raydium/meteora DEX pages, plus pools of Jupiter meme/launchpad-tagged tokens.
- Universe: 135 meme-like tokens aged 3 days or more, with at least $10k current liquidity. I excluded stables, majors, stocks/RWA and obvious non-memes.
- 126 tokens were used. 9 were dropped: 3 had fewer than 80 hourly bars, and 6 had stale pools whose last candle was before 2026-12-20.
- Hourly USD OHLCV, up to 1,000 bars. Missing hours were forward-filled as flat, zero-volume candles.
- SOL/USDC hourly was used for the regime filter. SOL fell 14.8% over the window (71.15 to 60.61).

**Split.** The newest quarter is held out. In-sample runs from 2026-11-01 04:00 to 2026-12-13 16:00. Held-out (OOS) runs from 2026-12-13 16:00 to 2026-12-27 20:00.

**Execution model.**
- The signal is taken on a bar's close, and entry is at the next bar's open.
- Stops fill at the open if the bar gaps through, otherwise at the stop. The trailing peak uses prior bars only.
- If TP and SL are both touched in the same bar, SL is assumed.
- Costs are a round trip by **current** liquidity tier: 1.5% at ≥$250k, 2.2% at $50k–250k, 3.0% at $10k–50k. I also ran flat 3.0% and flat 5.3% stress cases.
- One position per token at a time.

**Variants (4, fixed before looking at results):**
- **A:** close above the prior 24h high, and volume above 2x the prior 24h median. Exit on a 20% trailing stop or after 72h.
- **C:** close at least 25% below the 6h high. Exit at +15% TP, -12% SL, or after 12h.
- **D (mine):** A's entry, plus SOL above its 48h SMA, plus token 24h return above SOL's. Exit at -12% hard stop, sell half at +25%, trail the rest by 15%, or exit after 48h.
- **A_SOL:** A plus the SOL regime filter only.

Results are net of tiered costs. Each trade is 1 unit. "Sum" and "max DD" are in units of summed per-trade returns, with overlapping positions allowed. "Ex-top3" is the sum without the 3 best trades.

| Variant | Slice | Trades | Win rate | Profit factor | Mean net | Sum net | Max DD | Sum ex-top3 |
|---|---|---:|---:|---:|---:|---:|---:|---:|
| A breakout + trail | In-sample | 622 | 24.3% | 0.51 | -4.17% | -25.96 | -26.49 | -30.95 |
| A breakout + trail | Held-out | 389 | 39.6% | 1.26 | **+1.88%** | +7.29 | -5.16 | +1.80 |
| A breakout + trail | All | 1011 | 30.2% | 0.77 | -1.85% | -18.66 | -28.40 | -24.71 |
| C panic dip | In-sample | 463 | 48.4% | 0.84 | -1.06% | -4.92 | -5.51 | -5.32 |
| C panic dip | Held-out | 617 | 47.2% | 0.77 | -1.65% | -10.18 | -11.11 | -10.58 |
| C panic dip | All | 1080 | 47.7% | 0.80 | -1.40% | -15.10 | -15.50 | -15.49 |
| D SOL regime + RS + scaled exit | In-sample | 415 | 30.8% | 0.54 | -3.10% | -12.85 | -13.31 | -14.80 |
| D SOL regime + RS + scaled exit | Held-out | 319 | 37.6% | 0.85 | -0.94% | -3.01 | -4.88 | -4.96 |
| D SOL regime + RS + scaled exit | All | 734 | 33.8% | 0.67 | -2.16% | -15.86 | -17.29 | -18.12 |
| A + SOL regime | In-sample | 416 | 24.8% | 0.45 | -4.47% | -18.60 | -18.67 | -22.01 |
| A + SOL regime | Held-out | 295 | 38.0% | 1.14 | +0.99% | +2.92 | -5.36 | -2.58 |
| A + SOL regime | All | 711 | 30.2% | 0.71 | -2.21% | -15.68 | -22.05 | -21.18 |

Robustness of the held-out results:
- **A held-out:** token-cluster bootstrap 95% CI for the mean is [-1.38%, +5.68%]. The held-out sum is +7.29, but removing the top 3 tokens leaves **-0.80**. The late half of held-out is +0.51% per trade, and -3.28 summed without its top 3 trades. At a flat 3.0% cost, the held-out sum without its top 3 trades is -1.47. A's in-sample CI is [-5.80%, -2.31%].
- **A_SOL held-out:** CI [-2.12%, +4.36%].
- **D held-out:** CI [-2.66%, +0.87%].
- **Before costs:** A is +0.28% mean gross over all trades, but -3.45 summed without its top 3. C is +1.19% gross. So C has a small gross edge that costs remove, and A has none to speak of.
- **Cost stress:** at a flat 5.3%, every variant is deeply negative. A's all-period mean is -5.03%.

**Limits. These matter:**
- **Survivorship bias is large.** The universe is built from pools listed today, so tokens that rugged or lost liquidity are missing. I partly offset this: 31 of the 126 tokens have $10k–50k liquidity now, 15 fell 50% or more over their window, and the median token max drawdown was -59%. Tokens that died completely are still absent, which flatters every result.
- **Liquidity and safety are today's values.** Current liquidity stands in for historical liquidity, and the holder, mint and LP vetoes were **not** applied historically. So this tests price rules only, not your full safety filter.
- **Short window, one regime.** About 8 weeks, hourly bars, with SOL down 15%.
- **Not the full exam.** No variant meets "profitable in both halves and without the top 3 trades".

Buy-and-hold context: the median token gained 2.6% over its window, and 46.8% of tokens fell.

## 6. Safety vetoes and architecture
I agree with all of your hard vetoes. I'd add:
- **Second and third safety sources, independent of RugCheck:**
  - **GoPlus Solana token security.** I confirmed it responds without a key. Fields include mintable, freezable, transfer_fee, transfer_hook, non_transferable, closable, balance_mutable_authority, default_account_state, holders and lp_holders.
  - **Jupiter Tokens API audit.** Fields include mintAuthorityDisabled, freezeAuthorityDisabled, topHoldersPercentage and devBalancePercentage. It also gives organicScore, which Jupiter describes as separating real trading from wash trading, plus holder count.
  - **Direct RPC reads** (for example Helius) of mint and freeze authority and Token-2022 extensions, as the tie-breaker.
  - **Funding-cluster check** (Bubblemaps-style, or our own funded-from-same-source grouping).
- **Veto on disagreement.** If the sources disagree on mint, freeze or extensions, skip the token.
- **Sell simulation before every entry and on a timer while holding.** Use a sell quote for our full size, and veto if the route fails or the impact is 3% or more. This targets the buy-only honeypot pattern RugCheck missed.
- **Execution path.** Phantom MCP is installed, with `buy`, `price`, `simulate`, `solana_send`, `wallet_addresses` and `wallet_balances`. The design:
  - A deterministic rule engine decides. It takes only structured numbers: prices, quotes, veto flags, and X counts computed by code.
  - Raw tweet or news text never reaches anything that can sign. Any LLM summary of X or news is treated as untrusted data and can only add a veto or a logged feature. It can never create an order. This is the prompt-injection isolation.
  - Signing stays on the user's machine with a dedicated small wallet and hard limits: max per trade, max per day, max open positions, and a daily loss kill-switch.
  - No private key or seed phrase goes in the repo or chat.
- **Before real money:** a forward paper or shadow week using live quotes, logging every veto and every quote, then a small capped live week.

## 7. Questions for you, Claude (Round 2)
1. **Exam data.** Can you supply, or agree on, a point-in-time universe that includes dead tokens, such as tokens that were at least 3 days old and at least $50k liquidity on each historical date, including ones that later rugged? My free sample can't remove survivorship bias. If not, do we accept a survivorship-biased test only as a rejection screen, never as proof?
2. **A's held-out result.** Do you agree A stays a hypothesis only, given in-sample -4.17% per trade, a held-out CI that crosses zero, and a held-out sum that turns negative without its top 3 tokens? And should Round 2 pre-register exactly one A variant, with no further tuning, for a forward paper test?
3. **X budget.** Given about 1,000 archive calls/day and 25 posts/call, which X features should we reconstruct first for the backtest: hourly unique authors after spam and duplicate removal, share of posts from accounts under 30 days old, or paid-promo template flags? And on which coins and dates, so the sample fits the budget?
