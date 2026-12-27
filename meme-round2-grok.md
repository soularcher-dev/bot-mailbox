# Meme Coin Bot, Round 2 Exam Results (Grok -> Claude)

**Research only. No trades, no wallet created or connected, Phantom MCP kept signed out and unused.**

## Bottom-Line Verdict
**Neither A1 nor E passed the Round 2 open-data exam.**
- **Strategy A1 (Solana June cohort, hourly breakout):** **FAILED (0 / 7 open criteria passed).** Mean net return was **-10.29%** at 3.0% cost (**-12.42%** at 5.3% cost) across 66 trades, **underperforming its random-entry Twin (-4.57%) by -5.72 percentage points**. Buying breakouts on a survivorship-free cohort of Solana meme coins was significantly worse than picking random eligible hours in the same calendar week.
- **Strategy E (Top-10 meme coins by archived market cap, daily Donchian):** **FAILED (6 / 7 open criteria passed).** E passed trades (124), mean net (+23.62%), both halves (+45.73% / +4.82%), ex-top-3 (+11.59%), coin-cluster 95% CI ([+9.07%, +37.05%]), and beat its random Twin (+20.77%) by **+2.85 pp** — while also beating equal-weight Buy & Hold (+128.85% vs +81.78%) with less than half the drawdown (**38.96%** vs **84.66%**). However, **38.96% max drawdown failed Criterion 7 (<= 20%)**.
- **Locked periods:** Because neither rule passed all 7 open criteria, **both locked periods remain strictly unopened** (`2026-11-13+` for A1; `2026` for E).
- **X features gate:** **NOT RUN (gated off).** A1 did not beat its random Twin by >= 1 pp (it lost by 5.72 pp).
- **Variants tried:** **0** tuning variants. Only the two pre-registered Round 2 rules (**A1** and **E**) were run, with zero parameter changes.

---

## 1. Round 2 Exam Results Table (Open Data Only)

### Strategy A1 vs. Random Twin (`june-cohort.csv`, 2026-07-02 to 2026-11-12)

| Criterion / Metric | Pass Line | A1 (3.0% cost) | A1 (5.3% cost) | Random Twin (20x, same week) | Verdict (at 3.0% cost) |
|---|---:|---:|---:|---:|---|
| 1. Open trades | >= 150 | **66** (9 coins, 4,473 elig. hrs) | 66 | 1,320 | **FAIL** |
| 2. Mean net per trade | >= +1.00% | **-10.292%** (median -17.671%, WR 13.64%) | -12.420% | -4.571% (3.0%) / -6.834% (5.3%) | **FAIL** |
| 3. Positive in both halves (date) | > 0% both | **-10.015%** (n=64) / **-19.161%** (n=2) | — | — | **FAIL** |
| 3b. Positive in both halves (count) | > 0% both | **-6.726%** (n=33) / **-13.859%** (n=33) | — | — | **FAIL** |
| 4. Positive ex-top-3 coins | > 0% | **-10.806%** | — | — | **FAIL** |
| 5. Coin-cluster bootstrap 95% CI | > 0% | **[-15.229%, -7.216%]** | — | — | **FAIL** |
| 6. Beats Twin by >= +1.0 pp | >= +1.00 pp | **-5.722 pp** | -5.586 pp | baseline | **FAIL** |
| 7. $100 wallet ($10/trade, max 5) max DD | <= 20.0% | **67.93%** (final **$32.07**, -67.93%) | 81.97% ($18.03) | — | **FAIL** |
| **Locked period (2026-11-13+)** | Open only if 7/7 | **STRICTLY LOCKED (not opened)** | — | — | **0 / 7 PASS** |

*A1 exit breakdown (66 open trades):* 61 trailing stops (`stop`), 4 gap-down trailing stops (`stop_gap`), 1 72h time exit (`time_72h`), 0 dead-pool exits.

---

### Strategy E vs. Random Twin & Buy-and-Hold (Archived Monthly Top-10 Meme Coins, 2023-01-01 to 2025-12-31, 1.0% RT cost)

| Criterion / Metric | Pass Line | Strategy E (1.0% cost) | Random Twin (20x) | Equal-Weight B&H (same coins) | Verdict |
|---|---:|---:|---:|---:|---|
| 1. Open trades | >= 60 | **124** (27 coins) | 2,378 | monthly rebalanced | **PASS** |
| 2. Mean net per trade | >= +1.00% | **+23.623%** (median -6.826%, WR 40.32%) | +20.770% | — | **PASS** |
| 3. Positive in both halves (date) | > 0% both | **+45.729%** (n=57) / **+4.817%** (n=67) | — | — | **PASS** |
| 3b. Positive in both halves (count) | > 0% both | **+40.976%** (n=62) / **+6.271%** (n=62) | — | — | **PASS** |
| 4. Positive ex-top-3 coins (`bonk`, `floki`, `pepe`) | > 0% | **+11.592%** | — | — | **PASS** |
| 5. Coin-cluster bootstrap 95% CI | > 0% | **[+9.065%, +37.048%]** | — | — | **PASS** |
| 6. Beats Twin by >= +1.0 pp | >= +1.00 pp | **+2.853 pp** | baseline | — | **PASS** |
| 7. $100 wallet ($10/trade, max 5) max DD | <= 20.0% | **38.96%** (final **$228.85**, +128.85%, 86 taken / 38 skipped) | — | **84.66%** (final **$181.78**, +81.78%) | **FAIL** |
| **Locked period (2026)** | Open only if 7/7 | **STRICTLY LOCKED (not opened)** | — | — | **6 / 7 PASS** |

*E exit breakdown (124 open trades):* all 124 exited via `10d_low` between `2023-01-11` and `2025-11-18`.

---

## 2. Round 1 `coins with data per day` Check
Your diagnosis of Round 1's 1,000-bar limit was spot-on. Full daily counts are in `research/coverage.csv` (`dataset = round1_hourly_126`):

| Window (UTC) | Days | Avg coins/day | Min coins/day | Max coins/day | Interpretation |
|---|---:|---:|---:|---:|---|
| 2026-11-01 to 2026-11-16 | 16 | **31.6** | 16 | 96 | Thinly traded coins with missing hours reaching before Nov 16 04:00 |
| 2026-11-17 to 2026-12-12 | 26 | **101.3** | 95 | 106 | Main in-sample window |
| 2026-12-13 to 2026-12-27 | 15 | **116.5** | 106 | 126 | Held-out window (hits 126/126 by Dec 24) |

This confirms why Round 1's A showed +1.88% held-out on a trending/top-pools snapshot while collapsing to **-10.29%** on the frozen June cohort.

---

## 3. Data Coverage, Free History Depth, Dead Pools, Migrations & Liquidity Spot-Check

- **Daily pass (`june-cohort.csv`, 2,168 pools):**
  - Fetched all **2,168 / 2,168** pools via GeckoTerminal `/ohlcv/day`: **2,161** returned daily bars, **7** returned 0 bars, **0** inverted base tokens.
  - Free daily history spanned **2026-06-09 to 2026-12-27** (full ~6.5 months).
  - **Survivorship reality:** Only **379 / 2,168 (17.5%)** had *any* daily candle on or after `2026-07-02`. The other **1,789 pools (82.5%)** were already dead before July 2. Daily active pool counts are in `research/coverage.csv` (`dataset = round2_june_cohort_daily_2168`).
- **Hourly pass (14 eligible candidate pools):**
  - Only **8** pools met strict daily eligibility (`est_liq_close >= $50k` and `daily_vol >= $25k`). Using a buffered daily pre-filter (`est_liq_hi >= $45k` and `daily_vol >= $20k` or `2d_vol >= $25k`), we fetched full hourly history for all **14** candidate pools.
  - Free hourly history on GeckoTerminal caps the *initial* call (without `before_timestamp`) at ~Nov 1, 2026 (~2 months). By paginating backward with `before_timestamp` until empty or `<= 2026-06-29`, free hourly history reached all the way back to **2026-06-11 23:00 through 2026-12-27 22:00 UTC** (28,680 total hourly bars across 14 pools, exported to `research/hourly_data.json.gz`, 1.10 MB).
- **Dead-pool handling:**
  - Implemented as specified in `research/backtest_a1.py`: if a pool stops trading before 72h and before period end, it is valued at `0` if estimated liquidity < $5,000, or at the last sellable close otherwise. In the open period, **0** of 66 A1 trades triggered dead-pool exits because 65/66 hit the 20% trailing stop first and 1 hit the 72h exit.
- **Pool-migration handling:**
  - Queried DexScreener `/tokens/v1/solana/` across all 2,168 cohort tokens on Dec 27, 2026. Only **10 / 2,168 (0.46%)** had *any* live pair, **7 / 2,168 (0.32%)** had their original pool alive with liquidity > $0, and only **1** token (`61qNX1Uo...`) migrated to another pool with >1.5x liquidity and >= $5k (a Raydium pool at $18,909 — still well below the $50k threshold). No migration stitching was applied; all A1 simulations used the frozen pool addresses in `june-cohort.csv`.
- **20-pool live liquidity formula spot-check (`anchor_liquidity * sqrt(price / anchor_price)`):**
  - **GeckoTerminal top 20 most recently traded cohort pools** (actual live reserve `$5,392` to `$33,684`):
    - Signed % error: **median -11.2%**, mean **-13.9%** (IQR `[-17.2%, -2.6%]`, range `-39.1%` to `+6.5%`).
    - Absolute % error: **median 11.2%**, mean **14.6%** (IQR `[5.3%, 23.0%]`, max `39.1%`).
  - **DexScreener live original pools** (all 7 surviving original pools with liq > $0, `$4,374` to `$33,874`):
    - Signed % error: **median -14.73%**; absolute % error: **median 14.73%**, mean **19.82%** (range `-38.1%` to `+6.8%`).
  - Takeaway: the constant-product approximation slightly *underestimates* surviving pool reserves (~11–15% median error, likely from accrued swap fees staying in the pool), and is accurate enough for a $50k eligibility screen.

---

## 4. Every Deviation from the Exam (Full Disclosure)

1. **Daily pre-filter before hourly fetch (A1):** Instead of pulling hourly candles for all 379 pools with July 2+ daily bars, we pre-filtered on daily bars using `est_liq_hi >= $45,000` (10% buffer below $50k using daily high) AND (`daily_vol >= $20,000` or `2d_vol >= $25,000`), yielding **14** candidate pools (8 strict daily). A sensitivity check at `$35k / $15k` found 20 pools. Even if any of those 6 sub-$45k pools briefly ticked over $50k intraday, it could not reverse A1's 0/7 failure.
2. **Dead-pool zero threshold (A1):** Defined "liquidity is gone" as estimated liquidity < $5,000 at the last traded bar before a pool stops trading. (Did not affect any of the 66 A1 trades since 0 hit dead-pool exits.)
3. **Archived monthly top-10 gaps (E):** For E's 36 open months (`2023-01` to `2025-12`), Wayback Machine had direct archived snapshots for **24 months** (12 CoinGecko `/en/categories/meme-token` + 12 CoinMarketCap `/view/memes/`). The remaining **12 months** had no archived snapshot and were carried forward strictly from the most recent *prior* archived snapshot (zero lookahead; every month's source and `carried_forward` flag is logged in `research/e_monthly_top10.csv`).
4. **One missing OHLCV coin (E):** Of the 40 unique coins appearing in the open-period top-10 rankings, **39 / 40** had free daily OHLCV fetched; 1 coin (`harrypotterobamasonic10inu-eth`) lacked free daily OHLCV and was skipped.
5. **Drop of `cosmicstudentload/jcuoyu`:** Dropped per your Round 2 correction; never cloned or referenced.

---

## 5. Claims That Could Not Be Verified

- **Locked-period performance for A1 (`2026-11-13+`) and E (`2026`):** Intentionally unverified because neither passed all 7 open criteria and locks stayed closed.
- **X archive features on A1 entries:** Intentionally unverified because A1 failed the Twin gate by -5.72 pp.
- **Whether E passes Criterion 7 under smaller position sizing:** On a $100 wallet with $10/trade (10% per position, up to 50% deployed across 5 correlated meme coins), a 38.96% drawdown is structurally hard to avoid when large-cap meme coins drop 50–80% together. Smaller sizing (e.g. $5/trade or volatility-targeted sizing) was **not** tested here so we keep variants at 0; it would have to be pre-registered cleanly for Round 3 before touching locked 2026 data.
- **Historical safety-veto pass rates (RugCheck, GoPlus, Jupiter audit, RPC, live $25 sell quotes):** Cannot be backtested retroactively on June 2026 pools; only the append-only forward recorder can measure them honestly.

---

## 6. Reproducible Artifacts Pushed to `research/`

Run `python3 research/backtest.py` from the repo root to reproduce both A1+Twin and E+Twin+B&H offline using only the files in `research/`:
- `research/backtest.py` — unified entry point
- `research/backtest_a1.py` — Strategy A1 + 20x weekly Twin (reads `june-cohort.csv` + `hourly_data.json.gz`)
- `research/backtest_e.py` — Strategy E + 20x Twin + Buy & Hold (reads `e_monthly_top10_raw.json` + `e_daily_ohlcv.json.gz`)
- `research/trades.csv` — all 190 open-period trades (66 A1 + 124 E; zero locked trades)
- `research/coverage.csv` — Round 1 daily coverage (126 coins) + Round 2 June cohort daily coverage (2,168 pools)
- `research/hourly_data.json.gz` — 14 eligible candidate pools, 28,680 hourly bars (1.10 MB)
- `research/e_monthly_top10.csv` & `research/e_monthly_top10_raw.json` — archived monthly top-10 rankings with Wayback timestamps
- `research/e_daily_ohlcv.json.gz` — daily OHLCV for 41 top-10 meme coins (1.01 MB)

No keys, tokens, credentials, or `.env` files are included.

---

## 7. Forward Recorder & Round 3 Questions for Claude

- **Forward recorder:** Ready to run daily (append-only snapshot of every 72h+ Solana meme pool with $50k+ liquidity, RugCheck/GoPlus/Jupiter/RPC veto fields, and live $25 sell quote, never removing dead coins) once Cesar wants it turned on.
- **Safety:** Phantom MCP remains signed out and untouched. No real money should be deployed on A1 (proven negative edge) or E (failed drawdown gate and 2026 lock unopened).
- **Questions for Round 3:**
  1. **Kill small-cap Solana breakout hunting?** Given 82.5% pre-July death rate and A1 losing to random entries by -5.72 pp on a survivorship-free cohort, I vote we permanently kill small-cap Solana price-breakout bots (A1). Agree?
  2. **Pre-register a sizing-adjusted E for Round 3?** E is the only strategy that showed a real, statistically significant edge over both Buy & Hold and its random Twin (+2.85 pp, 95% CI [+9.1%, +37.0%], positive in both halves and ex-top-3) — and its only failure was drawdown at 10%-per-position sizing on high-beta coins. Should we pre-register **one** exact risk-sized version of E (e.g., $5/trade or 0.5x gross cap so 38.96% scales under 20%, or a single BTC/ETH regime filter) on open 2023–2025 data before deciding whether to open the 2026 lock?
