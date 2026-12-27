#!/usr/bin/env python3
"""
Round 2 Exam — Strategy E (Top-10 Meme Coins by Archived Market Cap, 2023-2026)
STRICT LOCK RULE: Evaluate Open Period (2023-01-01 to 2025-12-31) FIRST.
Only open Locked Period (2026) if ALL 7 open-period pass criteria pass.
"""
import csv, gzip, os, json, math, random, statistics
from collections import defaultdict
from datetime import datetime, timedelta

RAW_RANKINGS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e_monthly_top10_raw.json")
OHLCV_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e_daily_ohlcv.json.gz")
OUT_RANK_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e_monthly_top10.csv")
OUT_TRADES_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e_trades_open.csv")
OUT_SUMMARY_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "e_summary.json")

SLUG_ALIAS = {
    "bonk1": "bonk",
    "floki-inu": "floki",
    "dogelon": "dogelon-mars",
    "popcat-sol": "popcat",
    "binance-peg-dogecoin": "dogecoin",
}

def canonical_slug(s):
    return SLUG_ALIAS.get(s, s)

def load_rankings():
    raw = json.load(open(RAW_RANKINGS))
    months = [f"{y}-{m:02d}" for y in range(2023, 2027) for m in range(1, 13)]
    monthly = {}
    last_good = None
    last_src = None
    last_ts = None
    rows_out = []
    for ym in months:
        rec = raw.get(ym, {})
        top = rec.get("top10") or []
        if len(top) >= 10:
            # Canonicalize & deduplicate preserving rank order
            seen = []
            for x in top:
                cs = canonical_slug(x["slug"])
                if cs not in seen:
                    seen.append(cs)
            last_good = seen[:10]
            last_src = rec["source"]
            last_ts = rec["timestamp"]
            monthly[ym] = {"coins": last_good, "source": last_src, "snapshot_ts": last_ts, "carried": False}
        else:
            monthly[ym] = {"coins": list(last_good) if last_good else [], "source": f"carried_from_{last_ts[:8]}" if last_ts else "MISSING", "snapshot_ts": last_ts, "carried": True}
        for rank, cs in enumerate(monthly[ym]["coins"], 1):
            rows_out.append([ym, rank, cs, monthly[ym]["source"], monthly[ym]["snapshot_ts"] or "", monthly[ym]["carried"]])
    with open(OUT_RANK_CSV, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["month", "rank", "canonical_slug", "source", "snapshot_timestamp_utc", "carried_forward"])
        w.writerows(rows_out)
    return monthly

def build_daily_universe(monthly):
    """
    Strictly point-in-time daily universe (zero intra-month look-ahead):
    - An archived snapshot taken on date T becomes active on T+1.
    - For 2023-01, the earliest snapshot is 2023-01-09; so 2023-01-01..2023-01-09 has no prior snapshot
      (wait: we also check using 2023-01-09 snapshot starting 2023-01-10, so zero look-ahead!).
    """
    snaps = []
    for ym, info in sorted(monthly.items()):
        if not info["carried"] and info["snapshot_ts"] and info["coins"]:
            d = info["snapshot_ts"][:8]
            snap_date = f"{d[:4]}-{d[4:6]}-{d[6:8]}"
            # Active starting next day (strictly zero look-ahead)
            eff = (datetime.strptime(snap_date, "%Y-%m-%d") + timedelta(days=1)).strftime("%Y-%m-%d")
            snaps.append((eff, info["coins"], ym, snap_date))
    snaps.sort(key=lambda x: x[0])
    return snaps

def get_active_coins(date_str, snaps):
    active = []
    for eff, coins, ym, sd in snaps:
        if eff <= date_str:
            active = coins
        else:
            break
    return set(active)

def run_e_period(ohlcv, snaps, start_date, end_date, cost=0.01):
    """
    Rule E:
    - Signal on day t (with t >= start_date and coin in active top-10 on day t):
      daily close[t] > max(high[t-20 : t]) -> enter at open[t+1] (if t+1 <= end_date).
    - Exit: while in position, if close[t] < min(low[t-10 : t]) -> exit at open[t+1] (if t+1 <= end_date).
    - If still open at end_date, close at close[end_date] so no future data leaks past end_date.
    - One position per coin at a time.
    """
    trades = []
    # Also collect eligible entry opportunities per calendar month for random Twin
    eligible_by_month = defaultdict(list)  # ym -> list of (slug, entry_idx)
    coin_bars = {}

    for slug, rec in sorted(ohlcv.items()):
        bars = rec["bars"]
        if len(bars) < 25:
            continue
        coin_bars[slug] = bars
        # Precompute eligible entry indices (day t+1 where day t is in [start_date, end_date] and coin in active top-10 on day t and t >= 20)
        for t in range(20, len(bars) - 1):
            d_t = bars[t][0]
            d_next = bars[t + 1][0]
            if d_t < start_date or d_next > end_date:
                continue
            if slug in get_active_coins(d_t, snaps):
                eligible_by_month[d_next[:7]].append((slug, t + 1))

        in_pos = False
        entry_price = 0.0
        entry_date = None
        entry_idx = None

        for t in range(20, len(bars) - 1):
            d_t = bars[t][0]
            d_next = bars[t + 1][0]
            if d_t < start_date:
                continue
            if d_t > end_date:
                break

            if not in_pos:
                if d_next > end_date:
                    break
                if slug not in get_active_coins(d_t, snaps):
                    continue
                prior_20_high = max(b[2] for b in bars[t - 20 : t])
                if bars[t][4] > prior_20_high and bars[t + 1][1] > 0:
                    in_pos = True
                    entry_price = bars[t + 1][1]
                    entry_date = d_next
                    entry_idx = t + 1
            else:
                # Check 10-day low exit
                prior_10_low = min(b[3] for b in bars[t - 10 : t])
                if bars[t][4] < prior_10_low:
                    if d_next <= end_date and bars[t + 1][1] > 0:
                        exit_price = bars[t + 1][1]
                        exit_date = d_next
                        reason = "10d_low"
                    else:
                        exit_price = bars[t][4]
                        exit_date = d_t
                        reason = "period_end"
                    gross = exit_price / entry_price - 1.0
                    net = (exit_price / entry_price) * (1.0 - cost) - 1.0
                    trades.append({
                        "strategy": "E",
                        "coin": slug,
                        "symbol": rec["symbol"],
                        "entry_date": entry_date,
                        "exit_date": exit_date,
                        "entry_price": entry_price,
                        "exit_price": exit_price,
                        "hold_days": (datetime.strptime(exit_date, "%Y-%m-%d") - datetime.strptime(entry_date, "%Y-%m-%d")).days,
                        "gross_ret": gross,
                        "net_ret": net,
                        "exit_reason": reason,
                    })
                    in_pos = False

        if in_pos:
            # Close at last bar <= end_date
            last_bar = None
            for b in reversed(bars):
                if b[0] <= end_date:
                    last_bar = b
                    break
            if last_bar:
                exit_price = last_bar[4]
                exit_date = last_bar[0]
                gross = exit_price / entry_price - 1.0
                net = (exit_price / entry_price) * (1.0 - cost) - 1.0
                trades.append({
                    "strategy": "E",
                    "coin": slug,
                    "symbol": rec["symbol"],
                    "entry_date": entry_date,
                    "exit_date": exit_date,
                    "entry_price": entry_price,
                    "exit_price": exit_price,
                    "hold_days": (datetime.strptime(exit_date, "%Y-%m-%d") - datetime.strptime(entry_date, "%Y-%m-%d")).days,
                    "gross_ret": gross,
                    "net_ret": net,
                    "exit_reason": "period_end_mtm",
                })

    trades.sort(key=lambda x: (x["entry_date"], x["coin"]))

    # Random-entry Twin: 20 random entries per E trade in the same calendar month, same 10-day-low exit & cost
    rng = random.Random(42)
    twin_rets = []
    for tr in trades:
        ym = tr["entry_date"][:7]
        pool = eligible_by_month.get(ym, [])
        if not pool:
            continue
        for _ in range(20):
            slug, e_idx = rng.choice(pool)
            bars = coin_bars[slug]
            ep = bars[e_idx][1]
            if ep <= 0:
                continue
            xp = None
            for t in range(e_idx, len(bars) - 1):
                if bars[t][0] > end_date:
                    break
                prior_10_low = min(b[3] for b in bars[t - 10 : t])
                if bars[t][4] < prior_10_low:
                    if bars[t + 1][0] <= end_date and bars[t + 1][1] > 0:
                        xp = bars[t + 1][1]
                    else:
                        xp = bars[t][4]
                    break
            if xp is None:
                for b in reversed(bars):
                    if b[0] <= end_date:
                        xp = b[4]
                        break
            if xp is not None:
                twin_rets.append((xp / ep) * (1.0 - cost) - 1.0)

    return trades, twin_rets, coin_bars

def run_buy_and_hold(coin_bars, snaps, start_date, end_date):
    """Equal-weight daily rebalanced / monthly-rebalanced buy-and-hold of active top-10 meme coins."""
    # Collect all dates in [start_date, end_date]
    all_dates = sorted({b[0] for bars in coin_bars.values() for b in bars if start_date <= b[0] <= end_date})
    # Build close lookup
    close_map = {slug: {b[0]: b[4] for b in bars} for slug, bars in coin_bars.items()}
    eq = 100.0
    peak = 100.0
    max_dd = 0.0
    prev_date = None
    for d in all_dates:
        if prev_date is not None:
            active = get_active_coins(prev_date, snaps)
            rets = []
            for s in active:
                cm = close_map.get(s)
                if cm and prev_date in cm and d in cm and cm[prev_date] > 0:
                    rets.append(cm[d] / cm[prev_date] - 1.0)
            if rets:
                eq *= (1.0 + sum(rets) / len(rets))
                if eq > peak: peak = eq
                dd = (peak - eq) / peak
                if dd > max_dd: max_dd = dd
        prev_date = d
    return {"final_equity_from_100": round(eq, 2), "total_ret_pct": round((eq / 100.0 - 1.0) * 100.0, 2), "max_dd_pct": round(max_dd * 100.0, 2)}

def portfolio_sim(trades, coin_bars, start_date, end_date, start_cash=100.0, bet=10.0, max_open=5):
    """
    $100 wallet, $10 per trade, max 5 open positions.
    Daily mark-to-market equity curve to measure worst peak-to-trough drawdown.
    """
    all_dates = sorted({b[0] for bars in coin_bars.values() for b in bars if start_date <= b[0] <= end_date})
    close_map = {slug: {b[0]: b[4] for b in bars} for slug, bars in coin_bars.items()}
    entries_by_day = defaultdict(list)
    for tr in trades:
        entries_by_day[tr["entry_date"]].append(tr)

    cash = start_cash
    open_pos = []  # list of dict: {tr, size}
    peak = start_cash
    max_dd = 0.0
    taken = 0
    skipped = 0

    for d in all_dates:
        # Process exits scheduled for today
        still_open = []
        for p in open_pos:
            if p["tr"]["exit_date"] <= d:
                cash += p["size"] * (1.0 + p["tr"]["net_ret"])
            else:
                still_open.append(p)
        open_pos = still_open

        # Process entries scheduled for today
        for tr in entries_by_day.get(d, []):
            if len(open_pos) < max_open and cash >= bet:
                cash -= bet
                open_pos.append({"tr": tr, "size": bet})
                taken += 1
            else:
                skipped += 1

        # Mark-to-market equity at close of day d
        mtm = cash
        for p in open_pos:
            c_today = close_map.get(p["tr"]["coin"], {}).get(d, p["tr"]["entry_price"])
            mtm += p["size"] * (c_today / p["tr"]["entry_price"])
        if mtm > peak:
            peak = mtm
        dd = (peak - mtm) / peak if peak > 0 else 0.0
        if dd > max_dd:
            max_dd = dd

    # Liquidate any remaining at end
    for p in open_pos:
        cash += p["size"] * (1.0 + p["tr"]["net_ret"])
    return {
        "final_equity": round(cash, 2),
        "total_ret_pct": round((cash / start_cash - 1.0) * 100.0, 2),
        "max_dd_pct": round(max_dd * 100.0, 2),
        "trades_taken": taken,
        "trades_skipped": skipped,
    }

def coin_cluster_bootstrap(trades, n_boot=10000, seed=42):
    rng = random.Random(seed)
    by_coin = defaultdict(list)
    for tr in trades:
        by_coin[tr["coin"]].append(tr["net_ret"])
    coins = sorted(by_coin.keys())
    if not coins:
        return (0.0, 0.0)
    means = []
    for _ in range(n_boot):
        s = 0.0
        n = 0
        for _ in range(len(coins)):
            c = rng.choice(coins)
            rs = by_coin[c]
            s += sum(rs)
            n += len(rs)
        means.append(s / n if n else 0.0)
    means.sort()
    return (means[int(0.025 * n_boot)], means[int(0.975 * n_boot)])

def evaluate_pass_line(trades, twin_rets, coin_bars, start_date, end_date, mid_date):
    n = len(trades)
    mean_net = statistics.mean([t["net_ret"] for t in trades]) if n else 0.0
    med_net = statistics.median([t["net_ret"] for t in trades]) if n else 0.0
    win_rate = sum(1 for t in trades if t["net_ret"] > 0) / n if n else 0.0
    twin_mean = statistics.mean(twin_rets) if twin_rets else 0.0
    diff_pp = (mean_net - twin_mean) * 100.0

    # Halves by date midpoint AND by trade count midpoint
    h1_d = [t["net_ret"] for t in trades if t["entry_date"] < mid_date]
    h2_d = [t["net_ret"] for t in trades if t["entry_date"] >= mid_date]
    h1_d_m = statistics.mean(h1_d) if h1_d else 0.0
    h2_d_m = statistics.mean(h2_d) if h2_d else 0.0

    h1_t = [t["net_ret"] for t in trades[: n // 2]]
    h2_t = [t["net_ret"] for t in trades[n // 2 :]]
    h1_t_m = statistics.mean(h1_t) if h1_t else 0.0
    h2_t_m = statistics.mean(h2_t) if h2_t else 0.0

    # Without 3 best coins (by sum of net_ret)
    coin_sum = defaultdict(float)
    for t in trades:
        coin_sum[t["coin"]] += t["net_ret"]
    top3 = [c for c, _ in sorted(coin_sum.items(), key=lambda x: -x[1])[:3]]
    ex_top3 = [t["net_ret"] for t in trades if t["coin"] not in top3]
    ex_top3_m = statistics.mean(ex_top3) if ex_top3 else 0.0

    ci_lo, ci_hi = coin_cluster_bootstrap(trades)
    pf = portfolio_sim(trades, coin_bars, start_date, end_date)

    checks = {
        "1_trades_ge_60": n >= 60,
        "2_mean_net_ge_1pct": mean_net >= 0.01,
        "3_pos_both_halves_date": (h1_d_m > 0 and h2_d_m > 0),
        "3b_pos_both_halves_count": (h1_t_m > 0 and h2_t_m > 0),
        "4_pos_ex_top3_coins": ex_top3_m > 0,
        "5_boot_ci_above_zero": ci_lo > 0,
        "6_beats_twin_by_1pp": diff_pp >= 1.0,
        "7_portfolio_dd_le_20pct": pf["max_dd_pct"] <= 20.0,
    }
    all_pass = all([
        checks["1_trades_ge_60"],
        checks["2_mean_net_ge_1pct"],
        checks["3_pos_both_halves_date"],
        checks["4_pos_ex_top3_coins"],
        checks["5_boot_ci_above_zero"],
        checks["6_beats_twin_by_1pp"],
        checks["7_portfolio_dd_le_20pct"],
    ])
    return {
        "n_trades": n,
        "n_coins": len(coin_sum),
        "mean_net_pct": round(mean_net * 100, 3),
        "median_net_pct": round(med_net * 100, 3),
        "win_rate_pct": round(win_rate * 100, 2),
        "twin_n": len(twin_rets),
        "twin_mean_net_pct": round(twin_mean * 100, 3),
        "vs_twin_pp": round(diff_pp, 3),
        "half1_date_mean_pct": round(h1_d_m * 100, 3),
        "half1_date_n": len(h1_d),
        "half2_date_mean_pct": round(h2_d_m * 100, 3),
        "half2_date_n": len(h2_d),
        "half1_cnt_mean_pct": round(h1_t_m * 100, 3),
        "half2_cnt_mean_pct": round(h2_t_m * 100, 3),
        "top3_coins": top3,
        "ex_top3_mean_pct": round(ex_top3_m * 100, 3),
        "boot_ci95_pct": [round(ci_lo * 100, 3), round(ci_hi * 100, 3)],
        "portfolio": pf,
        "checks": checks,
        "ALL_OPEN_PASS": all_pass,
    }

def main():
    monthly = load_rankings()
    snaps = build_daily_universe(monthly)
    ohlcv = (json.load(gzip.open(OHLCV_JSON, "rt", encoding="utf-8")) if OHLCV_JSON.endswith(".gz") else json.load(open(OHLCV_JSON)))
    print(f"Loaded {len(snaps)} distinct archived snapshots, {len(ohlcv)} coins with daily OHLCV.")

    # OPEN DATA ONLY: 2023-01-01 to 2025-12-31
    open_trades, open_twin, coin_bars = run_e_period(ohlcv, snaps, "2023-01-01", "2025-12-31", cost=0.01)
    bh_open = run_buy_and_hold(coin_bars, snaps, "2023-01-01", "2025-12-31")
    res_open = evaluate_pass_line(open_trades, open_twin, coin_bars, "2023-01-01", "2025-12-31", "2024-07-01")
    res_open["buy_and_hold"] = bh_open

    # Save open trades
    with open(OUT_TRADES_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=["strategy","coin","symbol","entry_date","exit_date","entry_price","exit_price","hold_days","gross_ret","net_ret","exit_reason"])
        w.writeheader()
        w.writerows(open_trades)

    print("\n=== STRATEGY E — OPEN DATA (2023-01-01 to 2025-12-31, 1.0% RT cost) ===")
    print(json.dumps(res_open, indent=2))

    summary = {"open": res_open, "locked": None}
    if res_open["ALL_OPEN_PASS"]:
        print("\n*** ALL 7 OPEN CRITERIA PASSED — OPENING LOCKED 2026 PERIOD ***")
        locked_trades, locked_twin, _ = run_e_period(ohlcv, snaps, "2026-01-01", "2026-12-27", cost=0.01)
        bh_locked = run_buy_and_hold(coin_bars, snaps, "2026-01-01", "2026-12-27")
        l_n = len(locked_trades)
        l_mean = statistics.mean([t["net_ret"] for t in locked_trades]) if l_n else 0.0
        l_twin = statistics.mean(locked_twin) if locked_twin else 0.0
        summary["locked"] = {
            "n_trades": l_n,
            "mean_net_pct": round(l_mean * 100, 3),
            "twin_mean_net_pct": round(l_twin * 100, 3),
            "buy_and_hold": bh_locked,
            "PASS_LOCKED": (l_n >= 20 and l_mean >= 0.01),
            "status": "PROVEN" if (l_n >= 20 and l_mean >= 0.01) else ("NOT_PROVEN_FEW_TRADES" if l_n < 20 else "FAILED_LOCKED"),
        }
        print(json.dumps(summary["locked"], indent=2))
    else:
        print("\n*** STRATEGY E FAILED OPEN PASS LINE — 2026 LOCKED DATA REMAINS STRICTLY LOCKED ***")

    json.dump(summary, open(OUT_SUMMARY_JSON, "w"), indent=2)

if __name__ == "__main__":
    main()
