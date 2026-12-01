# backtest.py - coba resep pakai data lama

import os
import pandas as pd
import yfinance as yf
import matplotlib.pyplot as plt

from config import SYMBOL, START, END, MODAL_AWAL, FEE
from strategi import buat_sinyal

# 1. Ambil data harga historis (pakai salinan lokal jika ada)
os.makedirs("data", exist_ok=True)
CACHE = f"data/{SYMBOL}.csv"

if os.path.exists(CACHE):
    df = pd.read_csv(CACHE, index_col=0, parse_dates=True)
    print("Data dibaca dari file lokal:", CACHE)
else:
    raw = yf.download(SYMBOL, start=START, end=END, auto_adjust=True, progress=False)
    if raw.empty:
        raise SystemExit("Data kosong dari Yahoo Finance. Coba lagi beberapa menit kemudian.")
    df = pd.DataFrame({"close": raw["Close"].squeeze()}).dropna()
    df.to_csv(CACHE)
    print("Data berhasil diunduh dan disimpan ke:", CACHE)

if df.empty:
    raise SystemExit("Data harga kosong. Hapus file di folder data/ lalu coba lagi.")

# 2. Buat sinyal dari strategi
df = buat_sinyal(df)

# 3. Hitung return strategi dan buy & hold
df["ret"] = df["close"].pct_change().fillna(0)
df["trade"] = df["position"].diff().abs().fillna(0)
df["strat_ret"] = df["position"] * df["ret"] - df["trade"] * FEE

df["equity_strategi"] = MODAL_AWAL * (1 + df["strat_ret"]).cumprod()
df["equity_bh"] = MODAL_AWAL * (1 + df["ret"]).cumprod()

# 4. Ringkasan hasil
ret_strategi = df["equity_strategi"].iloc[-1] / MODAL_AWAL - 1
ret_bh = df["equity_bh"].iloc[-1] / MODAL_AWAL - 1
max_dd = (df["equity_strategi"] / df["equity_strategi"].cummax() - 1).min()

print(f"Return strategi    : {ret_strategi:.2%}")
print(f"Return buy & hold  : {ret_bh:.2%}")
print(f"Jumlah transaksi   : {int(df['trade'].sum())}")
print(f"Max drawdown       : {max_dd:.2%}")

# 5. Simpan grafik untuk portofolio
plt.figure(figsize=(10, 5))
plt.plot(df["equity_strategi"], label="Strategi MA")
plt.plot(df["equity_bh"], label="Buy & Hold")
plt.legend()
plt.title("Simulasi MA20/MA50 pada BBCA")
plt.savefig("grafik_hasil.png")
print("Grafik tersimpan sebagai grafik_hasil.png")