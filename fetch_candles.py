#!/usr/bin/env python3
"""
Fetch 15-minute candlestick data for BTC, ETH, SOL, XRP from Binance API.
Goes back ~5 years from the current date.
Saves data as CSV files.
"""

import requests
import csv
import time
import os
from datetime import datetime, timedelta

BINANCE_KLINES_URL = "https://api.binance.com/api/v3/klines"

SYMBOLS = {
    "BTC": "BTCUSDT",
    "ETH": "ETHUSDT",
    "SOL": "SOLUSDT",
    "XRP": "XRPUSDT",
}

INTERVAL = "15m"
LIMIT = 1000  # max per request
OUTPUT_DIR = "candle_data"


def fetch_klines(symbol, interval, start_time, end_time):
    """Fetch klines from Binance API with pagination."""
    all_klines = []
    current_start = start_time

    while current_start < end_time:
        params = {
            "symbol": symbol,
            "interval": interval,
            "startTime": current_start,
            "endTime": end_time,
            "limit": LIMIT,
        }

        for attempt in range(5):
            try:
                resp = requests.get(BINANCE_KLINES_URL, params=params, timeout=30)
                if resp.status_code == 429:
                    wait = 2 ** (attempt + 1)
                    print(f"  Rate limited, waiting {wait}s...")
                    time.sleep(wait)
                    continue
                resp.raise_for_status()
                break
            except requests.RequestException as e:
                if attempt < 4:
                    wait = 2 ** (attempt + 1)
                    print(f"  Request error: {e}, retrying in {wait}s...")
                    time.sleep(wait)
                else:
                    raise

        data = resp.json()
        if not data:
            break

        all_klines.extend(data)
        # Move start to after the last candle's close time
        current_start = data[-1][6] + 1

        # Brief pause to avoid rate limits
        time.sleep(0.2)

    return all_klines


def save_to_csv(klines, filename):
    """Save klines data to CSV."""
    headers = [
        "open_time", "open", "high", "low", "close", "volume",
        "close_time", "quote_volume", "trades", "taker_buy_base",
        "taker_buy_quote", "datetime"
    ]

    with open(filename, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(headers)
        for k in klines:
            dt = datetime.utcfromtimestamp(k[0] / 1000).strftime("%Y-%m-%d %H:%M:%S")
            writer.writerow([
                k[0],       # open_time (ms)
                k[1],       # open
                k[2],       # high
                k[3],       # low
                k[4],       # close
                k[5],       # volume
                k[6],       # close_time (ms)
                k[7],       # quote asset volume
                k[8],       # number of trades
                k[9],       # taker buy base asset volume
                k[10],      # taker buy quote asset volume
                dt,         # human-readable datetime
            ])


def main():
    os.makedirs(OUTPUT_DIR, exist_ok=True)

    end_dt = datetime.utcnow()
    start_dt = end_dt - timedelta(days=5 * 365)

    start_ms = int(start_dt.timestamp() * 1000)
    end_ms = int(end_dt.timestamp() * 1000)

    print(f"Fetching 15-min candles from {start_dt.strftime('%Y-%m-%d')} to {end_dt.strftime('%Y-%m-%d')}")
    print(f"Estimated candles per symbol: ~{5 * 365 * 24 * 4:,}")
    print()

    for name, symbol in SYMBOLS.items():
        print(f"Fetching {name} ({symbol})...")
        t0 = time.time()

        klines = fetch_klines(symbol, INTERVAL, start_ms, end_ms)

        filename = os.path.join(OUTPUT_DIR, f"{name}_15m_5yr.csv")
        save_to_csv(klines, filename)

        elapsed = time.time() - t0
        print(f"  {len(klines):,} candles saved to {filename} ({elapsed:.1f}s)")
        print()

    print("Done! All data saved to", OUTPUT_DIR)


if __name__ == "__main__":
    main()
