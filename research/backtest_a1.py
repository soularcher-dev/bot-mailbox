#!/usr/bin/env python3
"""
Round 2 Exam — Strategy A1 + Random Twin on june-cohort.csv
STRICTLY AS WRITTEN in meme-round2-claude.md.
STRICT LOCK RULE: Open data (2026-07-02 to 2026-11-12) evaluated FIRST.
Locked data (2026-11-13 onward) opened ONLY IF ALL 7 open-data pass criteria pass.
"""
import csv, gzip, json, math, os, random, statistics
from collections import defaultdict
from datetime import datetime, timezone
import numpy as np
import pandas as pd

COHORT_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "june-cohort.csv")
HOURLY_GZ = os.path.join(os.path.dirname(os.path.abspath(__file__)), "hourly_data.json.gz")
OUT_TRADES_CSV = os.path.join(os.path.dirname(os.path.abspath(__file__)), "a1_trades_open.csv")
OUT_SUMMARY_JSON = os.path.join(os.path.dirname(os.path.abspath(__file__)), "a1_summary.json")

OPEN_START_TS = int(datetime(2026, 7, 2, 0, 0, tzinfo=timezone.utc).timestamp())
OPEN_END_TS = int(datetime(2026, 11, 12, 23, 59, 59, tzinfo=timezone.utc).timestamp())
OPEN_MID_TS = int(datetime(2026, 9, 7, 0, 0, tzinfo=timezone.utc).timestamp())
LOCK_START_TS = int(datetime(2026, 11, 13, 0, 0, tzinfo=timezone.utc).timestamp())
LOCK_END_TS = int(datetime(2026, 12, 27, 23, 59, 59, tzinfo=timezone.utc).timestamp())

def parse_utc(s):
    return int(datetime.strptime(s, "%Y-%m-%d %H:%M:%S").replace(tzinfo=timezone.utc).timestamp())

def build_df(bars):
    if not bars:
        return None
    df = pd.DataFrame(bars, columns=["ts", "o", "h", "l", "c", "v"]).astype(float)
    df = df.drop_duplicates("ts").sort_values("ts").reset_index(drop=True)
    if len(df) < 2:
        return None
    full = np.arange(df.ts.iloc[0], df.ts.iloc[-1] + 3600, 3600)
    df = df.set_index("ts").reindex(full)
    missing = df.c.isna()
    df["c"] = df["c"].ffill()
    for col in ["o", "h", "l"]:
        df[col] = df[col].fillna(df["c"])
    df["v"] = df["v"].fillna(0.0)
    df["filled"] = missing.values
    df = df.reset_index().rename(columns={"index": "ts"})
    return df

def simulate_single_exit(o, h, l, c, ts, e_idx, period_end_ts, anchor_liq, anchor_price, trail=0.20, max_hold=72):
    """Simulate a single position entered at open[e_idx] with 20% trailing stop (prior bars only, gap fills at open), 72h time stop, and dead-pool loss rule."""
    n = len(o)
    entry = o[e_idx]
    if not (entry > 0):
        return None
    peak = entry
    exit_px = None
    reason = None
    j = e_idx
    for j in range(e_idx, n):
        if ts[j] > period_end_ts:
            # Close at last bar <= period_end_ts
            j_prev = max(e_idx, j - 1)
            exit_px = c[j_prev]
            reason = "period_end_mtm"
            j = j_prev
            break
        held = j - e_idx
        stop = peak * (1.0 - trail)
        if j > e_idx and o[j] <= stop:
            exit_px = o[j]
            reason = "stop_gap"
            break
        if l[j] <= stop and (j > e_idx or o[j] > stop):
            exit_px = stop
            reason = "stop"
            break
        peak = max(peak, h[j])
        if held + 1 >= max_hold:
            exit_px = c[j]
            reason = "time_72h"
            break

    if exit_px is None:
        j = n - 1
        # Pool stopped trading before 72h and before period_end_ts -> dead-pool rule!
        if ts[j] < period_end_ts - 3600:
            est_liq_last = anchor_liq * math.sqrt(max(c[j], 0.0) / anchor_price) if c[j] > 0 else 0.0
            if est_liq_last < 5000.0:
                exit_px = 0.0
                reason = "dead_pool_zero"
            else:
                exit_px = c[j]
                reason = "dead_pool_last_price"
        else:
            exit_px = c[j]
            reason = "period_end_mtm"

    return {
        "entry_ts": int(ts[e_idx]),
        "exit_ts": int(ts[j]),
        "entry_price": float(entry),
        "exit_price": float(exit_px),
        "gross_ret": (float(exit_px) / float(entry) - 1.0) if exit_px > 0 else -1.0,
        "exit_reason": reason,
        "hold_hours": int(j - e_idx + 1),
    }

def net_ret(gross, cost):
    if gross <= -1.0:
        return -1.0
    return (1.0 + gross) * (1.0 - cost) - 1.0

def iso_week(ts):
    dt = datetime.fromtimestamp(ts, tz=timezone.utc)
    iso = dt.isocalendar()
    return f"{iso[0]}-W{iso[1]:02d}"

def run_a1_period(series, start_ts, end_ts):
    trades = []
    eligible_by_week = defaultdict(list)  # week -> list of (pool, e_idx)
    total_eligible_hours = 0

    for pool, item in sorted(series.items()):
        df = item["df"]
        r = item["meta"]
        first_seen_ts = parse_utc(r["first_seen_utc"])
        anchor_liq = float(r["anchor_liquidity_usd"])
        anchor_price = float(r["anchor_price_usd"])
        if anchor_liq <= 0 or anchor_price <= 0:
            continue

        c = df.c.values
        h = df.h.values
        l = df.l.values
        o = df.o.values
        v = df.v.values
        ts = df.ts.values
        n = len(df)

        prior_high = df.h.shift(1).rolling(24, min_periods=24).max().values
        med_vol = df.v.shift(1).rolling(24, min_periods=24).median().values
        vol_24h = df.v.rolling(24, min_periods=1).sum().values
        est_liq = anchor_liq * np.sqrt(np.maximum(c, 0.0) / anchor_price)

        elig_mask = (
            (ts >= start_ts) &
            (ts <= end_ts) &
            (ts >= first_seen_ts + 72 * 3600) &
            (est_liq >= 50000.0) &
            (vol_24h >= 25000.0)
        )
        sig_mask = elig_mask & (c > prior_high) & (v > 2.0 * med_vol) & (med_vol > 0)

        for t in np.where(elig_mask)[0]:
            if t + 1 < n and ts[t + 1] <= end_ts and o[t + 1] > 0:
                total_eligible_hours += 1
                eligible_by_week[iso_week(int(ts[t + 1]))].append((pool, int(t + 1)))

        busy_until = -1
        for t in np.where(sig_mask)[0]:
            if t <= busy_until or t + 1 >= n:
                continue
            if ts[t + 1] > end_ts:
                continue
            sim = simulate_single_exit(o, h, l, c, ts, int(t + 1), end_ts, anchor_liq, anchor_price)
            if sim is None:
                continue
            sim["strategy"] = "A1"
            sim["pool"] = pool
            sim["token"] = r["token_address"]
            sim["signal_ts"] = int(ts[t])
            sim["entry_utc"] = datetime.fromtimestamp(sim["entry_ts"], tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
            sim["exit_utc"] = datetime.fromtimestamp(sim["exit_ts"], tz=timezone.utc).strftime("%Y-%m-%d %H:%M")
            sim["net_30"] = net_ret(sim["gross_ret"], 0.030)
            sim["net_53"] = net_ret(sim["gross_ret"], 0.053)
            trades.append(sim)
            # busy until exit bar index
            busy_until = int(t + 1 + sim["hold_hours"] - 1)

    trades.sort(key=lambda x: (x["entry_ts"], x["pool"]))

    # Random-entry Twin: 20 random entries per A1 trade in eligible hours in the same calendar week
    rng = random.Random(42)
    twin_gross = []
    for tr in trades:
        wk = iso_week(tr["entry_ts"])
        cands = eligible_by_week.get(wk, [])
        if not cands:
            continue
        for _ in range(20):
            p, e_idx = rng.choice(cands)
            item = series[p]
            df = item["df"]
            r = item["meta"]
            sim = simulate_single_exit(
                df.o.values, df.h.values, df.l.values, df.c.values, df.ts.values,
                e_idx, end_ts, float(r["anchor_liquidity_usd"]), float(r["anchor_price_usd"])
            )
            if sim is not None:
                twin_gross.append(sim["gross_ret"])

    return trades, twin_gross, total_eligible_hours

def coin_cluster_bootstrap(trades, key="net_30", n_boot=10000, seed=42):
    rng = random.Random(seed)
    by_coin = defaultdict(list)
    for tr in trades:
        by_coin[tr["token"]].append(tr[key])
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

def portfolio_sim_hourly(trades, series, start_ts, end_ts, key="net_30", start_cash=100.0, bet=10.0, max_open=5):
    if not trades:
        return {"final_equity": start_cash, "total_ret_pct": 0.0, "max_dd_pct": 0.0, "trades_taken": 0, "trades_skipped": 0}
    # Build hourly timeline over [start_ts, end_ts] at all trade timestamps + daily checkpoints
    close_maps = {p: dict(zip(item["df"].ts.values.astype(int), item["df"].c.values)) for p, item in series.items()}
    all_ts = sorted({tr["entry_ts"] for tr in trades} | {tr["exit_ts"] for tr in trades} | set(range(start_ts, end_ts + 1, 86400)))
    entries_by_ts = defaultdict(list)
    for tr in trades:
        entries_by_ts[tr["entry_ts"]].append(tr)

    cash = start_cash
    open_pos = []
    peak = start_cash
    max_dd = 0.0
    taken = 0
    skipped = 0

    for t in all_ts:
        still = []
        for p in open_pos:
            if p["tr"]["exit_ts"] <= t:
                cash += p["size"] * (1.0 + p["tr"][key])
            else:
                still.append(p)
        open_pos = still

        for tr in entries_by_ts.get(t, []):
            if len(open_pos) < max_open and cash >= bet:
                cash -= bet
                open_pos.append({"tr": tr, "size": bet})
                taken += 1
            else:
                skipped += 1

        mtm = cash
        for p in open_pos:
            cm = close_maps.get(p["tr"]["pool"], {})
            px = cm.get(t, p["tr"]["entry_price"])
            mtm += p["size"] * (px / p["tr"]["entry_price"])
        if mtm > peak:
            peak = mtm
        dd = (peak - mtm) / peak if peak > 0 else 0.0
        if dd > max_dd:
            max_dd = dd

    for p in open_pos:
        cash += p["size"] * (1.0 + p["tr"][key])
    return {
        "final_equity": round(cash, 2),
        "total_ret_pct": round((cash / start_cash - 1.0) * 100.0, 2),
        "max_dd_pct": round(max_dd * 100.0, 2),
        "trades_taken": taken,
        "trades_skipped": skipped,
    }

def evaluate_a1(trades, twin_gross, series, start_ts, end_ts, mid_ts):
    n = len(trades)
    mean_30 = statistics.mean([t["net_30"] for t in trades]) if n else 0.0
    med_30 = statistics.median([t["net_30"] for t in trades]) if n else 0.0
    mean_53 = statistics.mean([t["net_53"] for t in trades]) if n else 0.0
    win_30 = sum(1 for t in trades if t["net_30"] > 0) / n if n else 0.0

    twin_30 = [net_ret(g, 0.030) for g in twin_gross]
    twin_53 = [net_ret(g, 0.053) for g in twin_gross]
    twin_mean_30 = statistics.mean(twin_30) if twin_30 else 0.0
    twin_mean_53 = statistics.mean(twin_53) if twin_53 else 0.0
    diff_30_pp = (mean_30 - twin_mean_30) * 100.0
    diff_53_pp = (mean_53 - twin_mean_53) * 100.0

    h1_d = [t["net_30"] for t in trades if t["entry_ts"] < mid_ts]
    h2_d = [t["net_30"] for t in trades if t["entry_ts"] >= mid_ts]
    h1_d_m = statistics.mean(h1_d) if h1_d else 0.0
    h2_d_m = statistics.mean(h2_d) if h2_d else 0.0

    h1_t = [t["net_30"] for t in trades[: n // 2]]
    h2_t = [t["net_30"] for t in trades[n // 2 :]]
    h1_t_m = statistics.mean(h1_t) if h1_t else 0.0
    h2_t_m = statistics.mean(h2_t) if h2_t else 0.0

    coin_sum = defaultdict(float)
    for t in trades:
        coin_sum[t["token"]] += t["net_30"]
    top3 = [c for c, _ in sorted(coin_sum.items(), key=lambda x: -x[1])[:3]]
    ex_top3 = [t["net_30"] for t in trades if t["token"] not in top3]
    ex_top3_m = statistics.mean(ex_top3) if ex_top3 else 0.0

    ci_lo, ci_hi = coin_cluster_bootstrap(trades, "net_30")
    pf_30 = portfolio_sim_hourly(trades, series, start_ts, end_ts, "net_30")
    pf_53 = portfolio_sim_hourly(trades, series, start_ts, end_ts, "net_53")

    dead_zero = sum(1 for t in trades if t["exit_reason"] == "dead_pool_zero")
    dead_last = sum(1 for t in trades if t["exit_reason"] == "dead_pool_last_price")

    checks = {
        "1_trades_ge_150": n >= 150,
        "2_mean_net_ge_1pct": mean_30 >= 0.01,
        "3_pos_both_halves_date": (len(h1_d) > 0 and len(h2_d) > 0 and h1_d_m > 0 and h2_d_m > 0),
        "3b_pos_both_halves_count": (len(h1_t) > 0 and len(h2_t) > 0 and h1_t_m > 0 and h2_t_m > 0),
        "4_pos_ex_top3_coins": (len(ex_top3) > 0 and ex_top3_m > 0),
        "5_boot_ci_above_zero": ci_lo > 0,
        "6_beats_twin_by_1pp": diff_30_pp >= 1.0,
        "7_portfolio_dd_le_20pct": pf_30["max_dd_pct"] <= 20.0,
    }
    all_pass = all([
        checks["1_trades_ge_150"],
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
        "mean_net_30_pct": round(mean_30 * 100, 3),
        "median_net_30_pct": round(med_30 * 100, 3),
        "mean_net_53_pct": round(mean_53 * 100, 3),
        "win_rate_30_pct": round(win_30 * 100, 2),
        "twin_n": len(twin_gross),
        "twin_mean_30_pct": round(twin_mean_30 * 100, 3),
        "twin_mean_53_pct": round(twin_mean_53 * 100, 3),
        "vs_twin_30_pp": round(diff_30_pp, 3),
        "vs_twin_53_pp": round(diff_53_pp, 3),
        "half1_date_mean_30_pct": round(h1_d_m * 100, 3),
        "half1_date_n": len(h1_d),
        "half2_date_mean_30_pct": round(h2_d_m * 100, 3),
        "half2_date_n": len(h2_d),
        "half1_cnt_mean_30_pct": round(h1_t_m * 100, 3),
        "half2_cnt_mean_30_pct": round(h2_t_m * 100, 3),
        "top3_tokens": top3,
        "ex_top3_mean_30_pct": round(ex_top3_m * 100, 3),
        "boot_ci95_30_pct": [round(ci_lo * 100, 3), round(ci_hi * 100, 3)],
        "portfolio_30": pf_30,
        "portfolio_53": pf_53,
        "dead_pool_zero_exits": dead_zero,
        "dead_pool_last_price_exits": dead_last,
        "checks": checks,
        "ALL_OPEN_PASS": all_pass,
    }

def main():
    cohort = {r["pool_address"]: r for r in csv.DictReader(open(COHORT_CSV))}
    with gzip.open(HOURLY_GZ, "rt", encoding="utf-8") as gz:
        hourly = json.load(gz)

    series = {}
    oldest_hr = None
    newest_hr = None
    for pool, rec in hourly.items():
        if pool not in cohort:
            continue
        bars = rec.get("bars") or []
        if not bars:
            continue
        df = build_df(bars)
        if df is None:
            continue
        series[pool] = {"df": df, "meta": cohort[pool]}
        t0, t1 = int(df.ts.iloc[0]), int(df.ts.iloc[-1])
        if oldest_hr is None or t0 < oldest_hr: oldest_hr = t0
        if newest_hr is None or t1 > newest_hr: newest_hr = t1

    print(f"Loaded {len(series)} pools with hourly OHLCV. Range: "
          f"{datetime.fromtimestamp(oldest_hr, tz=timezone.utc).strftime('%Y-%m-%d %H:%M') if oldest_hr else 'N/A'} .. "
          f"{datetime.fromtimestamp(newest_hr, tz=timezone.utc).strftime('%Y-%m-%d %H:%M') if newest_hr else 'N/A'}")

    # OPEN DATA ONLY FIRST: 2026-07-02 to 2026-11-12
    open_trades, open_twin, elig_hrs = run_a1_period(series, OPEN_START_TS, OPEN_END_TS)
    res_open = evaluate_a1(open_trades, open_twin, series, OPEN_START_TS, OPEN_END_TS, OPEN_MID_TS)
    res_open["eligible_hours_open"] = elig_hrs
    res_open["hourly_pools_loaded"] = len(series)
    res_open["oldest_hourly_utc"] = datetime.fromtimestamp(oldest_hr, tz=timezone.utc).strftime("%Y-%m-%d %H:%M") if oldest_hr else None
    res_open["newest_hourly_utc"] = datetime.fromtimestamp(newest_hr, tz=timezone.utc).strftime("%Y-%m-%d %H:%M") if newest_hr else None

    fields = ["strategy","pool","token","signal_ts","entry_ts","exit_ts","entry_utc","exit_utc","entry_price","exit_price","hold_hours","gross_ret","net_30","net_53","exit_reason"]
    with open(OUT_TRADES_CSV, "w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields)
        w.writeheader()
        w.writerows(open_trades)

    print("\n=== STRATEGY A1 — OPEN DATA (2026-07-02 to 2026-11-12) ===")
    print(json.dumps(res_open, indent=2))

    summary = {"open": res_open, "locked": None}
    if res_open["ALL_OPEN_PASS"]:
        print("\n*** ALL 7 OPEN CRITERIA PASSED — OPENING LOCKED PERIOD (2026-11-13+) ***")
        locked_trades, locked_twin, l_elig = run_a1_period(series, LOCK_START_TS, LOCK_END_TS)
        l_n = len(locked_trades)
        l_m30 = statistics.mean([t["net_30"] for t in locked_trades]) if l_n else 0.0
        l_m53 = statistics.mean([t["net_53"] for t in locked_trades]) if l_n else 0.0
        l_t30 = statistics.mean([net_ret(g, 0.030) for g in locked_twin]) if locked_twin else 0.0
        summary["locked"] = {
            "n_trades": l_n,
            "mean_net_30_pct": round(l_m30 * 100, 3),
            "mean_net_53_pct": round(l_m53 * 100, 3),
            "twin_mean_30_pct": round(l_t30 * 100, 3),
            "PASS_LOCKED": (l_n >= 50 and l_m30 >= 0.01),
            "status": "PROVEN" if (l_n >= 50 and l_m30 >= 0.01) else ("NOT_PROVEN_FEW_TRADES" if l_n < 50 else "FAILED_LOCKED"),
        }
        print(json.dumps(summary["locked"], indent=2))
    else:
        print("\n*** STRATEGY A1 FAILED OPEN PASS LINE — LOCKED PERIOD (2026-11-13+) REMAINS STRICTLY LOCKED ***")

    json.dump(summary, open(OUT_SUMMARY_JSON, "w"), indent=2)

if __name__ == "__main__":
    main()
