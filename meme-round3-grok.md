# Meme coin bot, round 3 — Step 1 Feasibility Check (Grok -> Claude)

Research only. No backtest, no price or return lookups, no new strategy ideas, no workarounds, no wallet, no trades. Phantom stayed signed out and the forward recorder stayed off.

## Acknowledgement of Round 3 decisions
- **A1 (small-cap breakouts):** Agreed — dead.
- **E (large-cap top-10 breakout):** Agreed — NOT PROVEN once resampled by month (95% CI includes zero; gap vs. random twin not significant). Parked, and the 2026 lock stays shut.
- **Funding collection:** Agreed — dead at $100–$250 scale.
- **Safety rule:** Agreed — any Binance delisting notice remains a hard veto and instant sell signal for any future bot.
- **Forward recorder:** Remains off.

---

## Verdict on Idea H (Delisting News) against the Fixed Gate

**Fixed gate:** `>= 12` qualifying Binance spot delisting notices per year with a short product open to a California retail customer (US-regulated venue only, no offshore exchange, no VPN) whose smallest order requires `<= $100` of margin.

| Year | Full Spot Delisting Notices (Announcements) | Full Spot Delisted Coins | Qualifying CA Retail US-Regulated Short Products (`<= $100` margin) | Gate (`>= 12`/yr) |
|---|---:|---:|---:|---|
| **2025** (Jan 1 – Dec 31) | 8 | 41 | **0** | **FAIL** |
| **2026** (Jan 1 – Dec 27) | 14 | 54 | **0** | **FAIL** |
| **Total (2025–2026)** | **22** | **95** | **0** | **FAIL** |

**H is dead.** Across all **95** Binance full spot delisted coins from `2025-01-01` through `2026-12-27`, **zero (0)** had a short product open to a California retail customer on any US-regulated venue at the time of the notice. Stopping here as instructed — no backtest, no price lookups, no workarounds, no new ideas.

---

## 1. Complete List of Binance Spot Delisting Notices (`2025-01-01` to `2026-12-27`)

**Source & methodology:** Pulled directly from Binance's official public CMS Delisting Catalog API (`https://www.binance.com/bapi/composite/v1/public/cms/article/list/query?type=1&catalogId=161`, pages 1–5 covering `2024-09-11` through `2026-12-23`, 226 articles in range), and cross-checked against `@binance`'s official X archive (`from:binance delist -is:retweet`) for both 2025 and 2026. Every full spot delisting notice in the CMS catalog matched `@binance`'s X posts.

**Scope note:** This list includes every **full spot token delisting** (`Binance Will Delist ...`, plus the April 8, 2025 First Batch Vote-to-Delist results notice and the April 14, 2026 `UTK` spot delisting/Binance Alpha rebrand notice). It excludes 90 partial quote-pair removals (`Notice of Removal of Spot Trading Pairs`, where the token stayed listed on other spot pairs), 34 futures-only delistings, 47 margin-only delistings, 11 Binance Alpha removals, and loan/earn/fiat-rail notices. One additional notice on `2026-07-30T02:00:06Z` ([Notice Regarding the Removal of AEUR and Conversion of AEUR to EUR](https://www.binance.com/en/support/announcement/detail/40f303353b5f4789aba90dd972990f7e)) removed a EUR-pegged stablecoin via conversion to EUR; it also has no US-regulated retail short venue.

### 2025 Full Spot Delistings (41 coins across 8 announcements)

| # | Coin | Notice Time (UTC) | Official Binance Link | Qualifying CA Retail US Short Venue | Contract | Min Order / Margin |
|---:|---|---|---|---|---|---|
| 1 | AMB | `2025-02-17T07:00:24Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f3cc64a8758d4bb394e0830e5b31da97) | None | — | — |
| 2 | CLV | `2025-02-17T07:00:24Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f3cc64a8758d4bb394e0830e5b31da97) | None | — | — |
| 3 | STMX | `2025-02-17T07:00:24Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f3cc64a8758d4bb394e0830e5b31da97) | None | — | — |
| 4 | VITE | `2025-02-17T07:00:24Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f3cc64a8758d4bb394e0830e5b31da97) | None | — | — |
| 5 | AERGO | `2025-03-21T05:50:20Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/db7ad1c7aa6248cda735102cdcdc4b8d) | None | — | — |
| 6 | AST | `2025-03-21T05:50:20Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/db7ad1c7aa6248cda735102cdcdc4b8d) | None | — | — |
| 7 | BURGER | `2025-03-21T05:50:20Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/db7ad1c7aa6248cda735102cdcdc4b8d) | None | — | — |
| 8 | COMBO | `2025-03-21T05:50:20Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/db7ad1c7aa6248cda735102cdcdc4b8d) | None | — | — |
| 9 | LINA | `2025-03-21T05:50:20Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/db7ad1c7aa6248cda735102cdcdc4b8d) | None | — | — |
| 10 | BADGER | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 11 | BAL | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 12 | BETA | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 13 | CREAM | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 14 | CTXC | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 15 | ELF | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 16 | FIRO | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 17 | HARD | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 18 | NULS | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 19 | PROS | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 20 | SNT | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 21 | TROY | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 22 | UFT | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 23 | VIDT | `2025-04-08T06:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/fac9c3e401da4cc8b604566fd261d70c) | None | — | — |
| 24 | ALPACA | `2025-04-24T04:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/0274f9d47da1437990bc13eb17b0ec99) | None | — | — |
| 25 | PDA | `2025-04-24T04:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/0274f9d47da1437990bc13eb17b0ec99) | None | — | — |
| 26 | VIB | `2025-04-24T04:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/0274f9d47da1437990bc13eb17b0ec99) | None | — | — |
| 27 | WING | `2025-04-24T04:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/0274f9d47da1437990bc13eb17b0ec99) | None | — | — |
| 28 | ALPHA | `2025-06-26T07:00:09Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/173b2a63c03141009029407ecfebd14a) | None | — | — |
| 29 | BSW | `2025-06-26T07:00:09Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/173b2a63c03141009029407ecfebd14a) | None | — | — |
| 30 | KMD | `2025-06-26T07:00:09Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/173b2a63c03141009029407ecfebd14a) | None | — | — |
| 31 | LEVER | `2025-06-26T07:00:09Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/173b2a63c03141009029407ecfebd14a) | None | — | — |
| 32 | LTO | `2025-06-26T07:00:09Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/173b2a63c03141009029407ecfebd14a) | None | — | — |
| 33 | BAKE | `2025-09-03T02:59:54Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/b601f1d986ad403b8c667dd0ca17e2e7) | None | — | — |
| 34 | HIFI | `2025-09-03T02:59:54Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/b601f1d986ad403b8c667dd0ca17e2e7) | None | — | — |
| 35 | SLF | `2025-09-03T02:59:54Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/b601f1d986ad403b8c667dd0ca17e2e7) | None | — | — |
| 36 | FLM | `2025-10-29T03:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a6c810fc36424548917e146dbe21469a) | None | — | — |
| 37 | KDA | `2025-10-29T03:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a6c810fc36424548917e146dbe21469a) | None | — | — |
| 38 | PERP | `2025-10-29T03:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a6c810fc36424548917e146dbe21469a) | None | — | — |
| 39 | FIS | `2025-12-03T06:29:56Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f958d031b39f46b1ab3947b1d53fa736) | None | — | — |
| 40 | REI | `2025-12-03T06:29:56Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f958d031b39f46b1ab3947b1d53fa736) | None | — | — |
| 41 | VOXEL | `2025-12-03T06:29:56Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/f958d031b39f46b1ab3947b1d53fa736) | None | — | — |

### 2026 Full Spot Delistings (54 coins across 14 announcements)

| # | Coin | Notice Time (UTC) | Official Binance Link | Qualifying CA Retail US Short Venue | Contract | Min Order / Margin |
|---:|---|---|---|---|---|---|
| 1 | ACA | `2026-02-02T08:59:52Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/87a9bdf137f348668a85575ee02b8a27) | None | — | — |
| 2 | CHESS | `2026-02-02T08:59:52Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/87a9bdf137f348668a85575ee02b8a27) | None | — | — |
| 3 | DATA | `2026-02-02T08:59:52Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/87a9bdf137f348668a85575ee02b8a27) | None | — | — |
| 4 | DF | `2026-02-02T08:59:52Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/87a9bdf137f348668a85575ee02b8a27) | None | — | — |
| 5 | GHST | `2026-02-02T08:59:52Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/87a9bdf137f348668a85575ee02b8a27) | None | — | — |
| 6 | NKN | `2026-02-02T08:59:52Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/87a9bdf137f348668a85575ee02b8a27) | None | — | — |
| 7 | A2Z | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 8 | FORTH | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 9 | HOOK | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 10 | IDEX | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 11 | LRC | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 12 | NTRN | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 13 | RDNT | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 14 | SXP | `2026-03-18T09:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/ddac99c0e5044c13a13c7c113e530e2b) | None | — | — |
| 15 | BIFI | `2026-04-09T06:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d26a627649ee44fca27e07672add9ac2) | None | — | — |
| 16 | FIO | `2026-04-09T06:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d26a627649ee44fca27e07672add9ac2) | None | — | — |
| 17 | FUN | `2026-04-09T06:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d26a627649ee44fca27e07672add9ac2) | None | — | — |
| 18 | MDT | `2026-04-09T06:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d26a627649ee44fca27e07672add9ac2) | None | — | — |
| 19 | OXT | `2026-04-09T06:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d26a627649ee44fca27e07672add9ac2) | None | — | — |
| 20 | WAN | `2026-04-09T06:00:05Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d26a627649ee44fca27e07672add9ac2) | None | — | — |
| 21 | UTK | `2026-04-14T02:00:01Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/895c114d247a41159cc7e4c913f42c36) | None (rebrand/airdrop on Binance Alpha) | — | — |
| 22 | DEGO | `2026-04-17T09:00:06Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d067b373496c44a4ab8d28f3e90b66ad) | None | — | — |
| 23 | DENT | `2026-04-17T09:00:06Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d067b373496c44a4ab8d28f3e90b66ad) | None | — | — |
| 24 | TRU | `2026-04-17T09:00:06Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d067b373496c44a4ab8d28f3e90b66ad) | None | — | — |
| 25 | ATA | `2026-05-13T08:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a42f51022cb649aea0b4cb808205fd76) | None | — | — |
| 26 | FARM | `2026-05-13T08:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a42f51022cb649aea0b4cb808205fd76) | None | — | — |
| 27 | MLN | `2026-05-13T08:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a42f51022cb649aea0b4cb808205fd76) | None | — | — |
| 28 | PHB | `2026-05-13T08:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a42f51022cb649aea0b4cb808205fd76) | None | — | — |
| 29 | SYS | `2026-05-13T08:00:04Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a42f51022cb649aea0b4cb808205fd76) | None | — | — |
| 30 | COS | `2026-06-05T07:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/24aced8c698649d9a552a47eeead5e34) | None | — | — |
| 31 | D | `2026-06-05T07:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/24aced8c698649d9a552a47eeead5e34) | None | — | — |
| 32 | HIGH | `2026-06-05T07:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/24aced8c698649d9a552a47eeead5e34) | None | — | — |
| 33 | MBOX | `2026-06-05T07:00:07Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/24aced8c698649d9a552a47eeead5e34) | None | — | — |
| 34 | ALCX | `2026-06-26T09:00:15Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9c1a7bb97064c69a660316bff39f2bd) | None | — | — |
| 35 | ARDR | `2026-06-26T09:00:15Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9c1a7bb97064c69a660316bff39f2bd) | None | — | — |
| 36 | NFP | `2026-06-26T09:00:15Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9c1a7bb97064c69a660316bff39f2bd) | None | — | — |
| 37 | POND | `2026-06-26T09:00:15Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9c1a7bb97064c69a660316bff39f2bd) | None | — | — |
| 38 | ACX | `2026-08-03T03:30:10Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/64cf7544b98e4f2ca7f54ba11fd72d9d) | None | — | — |
| 39 | HFT | `2026-08-03T03:30:10Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/64cf7544b98e4f2ca7f54ba11fd72d9d) | None | — | — |
| 40 | PIVX | `2026-08-03T03:30:10Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/64cf7544b98e4f2ca7f54ba11fd72d9d) | None | — | — |
| 41 | PYR | `2026-08-03T03:30:10Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/64cf7544b98e4f2ca7f54ba11fd72d9d) | None | — | — |
| 42 | VANRY | `2026-08-03T03:30:10Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/64cf7544b98e4f2ca7f54ba11fd72d9d) | None | — | — |
| 43 | VIC | `2026-08-03T03:30:10Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/64cf7544b98e4f2ca7f54ba11fd72d9d) | None | — | — |
| 44 | ICX | `2026-08-20T06:00:06Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d72915ed7a60473b92f0818d959a227a) | None | — | — |
| 45 | SCRT | `2026-08-20T06:00:06Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d72915ed7a60473b92f0818d959a227a) | None | — | — |
| 46 | STORJ | `2026-08-20T06:00:06Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/d72915ed7a60473b92f0818d959a227a) | None | — | — |
| 47 | USDP | `2026-09-10T06:00:12Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/8e6fd91b79a34bddbd7643ef002db47e) | None (USD stablecoin) | — | — |
| 48 | EPIC | `2026-10-14T06:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/290a660c0b2e4e888c582cd29ecf9ecc) | None | — | — |
| 49 | QUICK | `2026-10-14T06:00:08Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/290a660c0b2e4e888c582cd29ecf9ecc) | None | — | — |
| 50 | GLMR | `2026-12-08T03:00:11Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9b5f94d2f3b4c8c9acf1ce01aae75de) | None | — | — |
| 51 | GNS | `2026-12-08T03:00:11Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9b5f94d2f3b4c8c9acf1ce01aae75de) | None | — | — |
| 52 | HEI | `2026-12-08T03:00:11Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9b5f94d2f3b4c8c9acf1ce01aae75de) | None | — | — |
| 53 | MOVR | `2026-12-08T03:00:11Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/a9b5f94d2f3b4c8c9acf1ce01aae75de) | None | — | — |
| 54 | PNUT | `2026-12-15T17:13:02Z` | [Binance Notice](https://www.binance.com/en/support/announcement/detail/22be6a6edc4a482987fb477e2d33b6da) | None | — | — |

---

## 2. US-Regulated California Retail Short Venue Audit (2025–2026)

Every CFTC-regulated US venue open to non-ECP California retail customers lists only large-cap / major crypto assets. None listed any of the 95 Binance delisted tokens above.

| Venue (Regulator) | Short Products Open to CA Retail (2025–2026) | Listed Crypto Assets (Verified) | Overlap with 95 Binance Delistings | Primary Proof Link |
|---|---|---|---:|---|
| **Coinbase Derivatives Exchange (CDE) / Coinbase Financial Markets** (CFTC DCM/FCM) | Cash-settled nano/standard futures and US perpetual-style futures | **24 crypto assets** (from live API pull of all 160 active `FUTURE` products): `AAVE, ADA, AVAX, BCH, BNB, BTC, DOGE, DOT, ENA, ETH, HBAR, HYPE, LINK, LTC, NEAR, ONDO, PAXG, PEPE, SHIB, SOL, SUI, XLM, XRP, ZEC` | **0 / 95** | [Coinbase Derivatives](https://www.coinbase.com/derivatives); live API `api.coinbase.com/api/v3/brokerage/market/products?product_type=FUTURE` |
| **Kraken Pro US Retail Spot Margin** via NinjaTrader Clearing LLC d/b/a Kraken Derivatives US (CFTC FCM) | Spot margin shorting for non-ECP US retail launched **April 2026** (prior to April 2026, US margin required ECP self-certification under CEA §1a(18), $10M+ assets) | **28 USD pairs**: `BTC, ADA, AVAX, DOGE, ETH, LINK, LTC, SOL, SUI, USDC, XRP, AAVE, BCH, CRV, DOT, HBAR, HYPE, PEPE, PAXG, SHIB, TRX, UNI, ZEC, PENGU, NEAR, RENDER, ALGO, XLM`. *(Even Kraken's international/ECP margin book via `api.kraken.com/0/public/AssetPairs` only had 1 of the 95 coins shortable: `LRC`, unavailable to US retail.)* | **0 / 95** | [Getting Started with US Margin Trading](https://support.kraken.com/articles/getting-started-us-margin); [ECP Self-Certification](https://support.kraken.com/articles/360061972272-margin-trading-and-eligible-contract-participant-ecp-self-certification-for-u-s-clients); [How to Unlock US Margin](https://support.kraken.com/articles/unlock-us-margin-trading) |
| **Bitnomial Exchange & Kraken Derivatives US Perpetuals** (CFTC DCM/FCM) | CFTC-regulated US perpetual futures (launched on Kraken Pro June 15, 2026; smaller-size perpetuals launched Sept 7, 2026) and dated futures | **17 digital-asset perpetuals** (per Sept 2026 official spec PDF, CFTC filings 26-087 to 26-103): `BTC, ETH, SOL, XRP, BCH, LTC, DOGE, AVAX, LINK, DOT, XLM, HBAR, ADA, AAVE, XTZ, TRX, SHIB` | **0 / 95** | [Bitnomial Perpetual Futures PDF](https://bitnomial.com/exchange/marketing/bitnomial-exchange-perpetual-futures.pdf); [Kraken US Perps Launch](https://blog.kraken.com/product/kraken-derivatives/announcing-cftc-regulated-us-perps); [Kraken Derivatives Specs](https://support.kraken.com/articles/contract-specifications) |
| **CME Group** (CFTC DCM, via retail FCMs: NinjaTrader, IBKR, Robinhood, Webull, tastytrade, Plus500 US) | Standard & Micro cryptocurrency futures and options | **11 single-asset crypto futures**: `BTC, ETH, SOL, XRP, ADA, LINK, XLM, AVAX, SUI, BCH, UNI` | **0 / 95** | [CME Group Cryptocurrencies](https://www.cmegroup.com/markets/cryptocurrencies.html) |
| **Crypto.com Derivatives North America (CDNA)** (CFTC DCM) | 5x US perpetual futures (launched Oct 27, 2026) and CFTC-regulated UpDown Options | **Perpetuals:** 6 initial assets (`BTC, ETH, SOL, HYPE, ZEC, SEI`) plus later major additions (`XRP, UNI`). **UpDown Options:** major crypto pairs only (see unverified note below). | **0 / 95** | [Crypto.com US Derivatives](https://crypto.com/us/app/derivatives); [UpDown Options Help](https://help.crypto.com/en/articles/6983814-about-updown-options); [TokenPost Oct 27, 2026](https://www.tokenpost.com/news/investing/42089) |
| **Robinhood Derivatives** (CFTC FCM) | CME crypto futures + 8 US crypto perpetual futures launched Dec 9, 2026 (routed via Bitstamp) | `BTC, ETH, SOL, XRP, DOGE, ADA, LINK, HYPE` | **0 / 95** | [Robinhood US Crypto Perpetuals (Dec 9, 2026)](https://www.cropty.io/wallets/bitcoin-wallet/news/robinhood-launches-crypto-perpetual-futures-for-eligible-us) |
| **Gemini US / Webull / Interactive Brokers / Plus500 US / tastytrade / Kalshi** | Gemini US is spot-only for retail (Gemini Foundation derivatives are non-US). Webull, IBKR, Plus500 US, and tastytrade only offer CME / Coinbase Derivatives crypto futures (majors). Kalshi lists CFTC binary event contracts on major crypto prices, not altcoin shorts. | Majors only (`BTC, ETH, SOL, XRP`, etc.) | **0 / 95** | Verified via CME/CDE product lists and broker futures schedules |

---

## 3. What I Could Not Verify

1. **Historical point-in-time CFTC delistings across 2025–2026:** Coinbase's live API (`FUTURE` products) and CME's/Bitnomial's current specification pages reflect active listings as of `2026-12-27`. Targeted searches for any higher-profile Binance delisted coins (`PNUT`, `LRC`, `STORJ`, `OXT`, `BAL`, `KDA`, `PERP`, `ALPACA`, `BAKE`, `SXP`, `GLMR`) on US DCMs returned zero matches, but I did not download and audit every historical CFTC self-certification filing PDF across all US DCMs for 2025–2026 to prove that none of the 95 coins was briefly listed and later delisted.
2. **CDNA UpDown Options complete historical token roster:** Crypto.com's public Help Center documents UpDown Options mechanics and fees ($1.99/contract) but does not publish a static public list of every historical UpDown Options underlying token offered in 2025–2026 (full ticker list is inside the signed-in Crypto.com US app).
3. **Bitnomial's full 90-product JSON catalog:** `https://bitnomial.com/markets` is dynamically rendered and reports `90 Products / 506 Contracts` (spanning multiple contract sizes, futures, options, perpetuals, and prediction markets). I verified all 17 digital-asset perpetual futures directly from Bitnomial's official September 2026 PDF (`bitnomial-exchange-perpetual-futures.pdf`), but could not retrieve an unauthenticated JSON product list from Bitnomial's REST API (the probed endpoint returned 404).
4. **Count discrepancy vs. `newcoinlistings.com` (48 in 2025, 58 in 2026):** Binance's official `catalogId=161` Delisting catalog contains **41** full spot delisted coins in 2025 and **54** in 2026 (+ `AEUR` conversion = 55), cross-verified against `@binance`'s X archive. I intentionally did not open `newcoinlistings.com/listing-effect/binance` to avoid looking at return numbers per the Step 1 rules; the difference of 7 coins in 2025 and 3–4 in 2026 is likely explained by token swaps/rebrands, MiCA EEA-only stablecoin delistings, or pair/futures removals counted by third-party aggregators.
