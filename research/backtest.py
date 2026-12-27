#!/usr/bin/env python3
"""
Round 2 Exam — Unified Reproducible Entry Point (Strategies A1+Twin and E+Twin+B&H).
Run from repository root: python3 research/backtest.py
Uses only files in research/ (june-cohort.csv, hourly_data.json.gz, e_monthly_top10_raw.json, e_daily_ohlcv.json.gz).
"""
import os, subprocess, sys

HERE = os.path.dirname(os.path.abspath(__file__))

def main():
    print("=" * 72)
    print("RUNNING STRATEGY A1 + TWIN (june-cohort.csv, open: 2026-07-02..2026-11-12)")
    print("=" * 72)
    subprocess.run([sys.executable, os.path.join(HERE, "backtest_a1.py")], check=True)
    print()
    print("=" * 72)
    print("RUNNING STRATEGY E + TWIN + B&H (archived monthly top-10, open: 2023..2025)")
    print("=" * 72)
    subprocess.run([sys.executable, os.path.join(HERE, "backtest_e.py")], check=True)

if __name__ == "__main__":
    main()
