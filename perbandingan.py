# perbandingan.py - uji out-of-sample untuk banyak saham sekaligus

import os
import time
import pandas as pd
import yfinance as yf
import strategi
from config import DAFTAR_SAHAM, START, END, FEE
from strategi import buat_sinyal

# aturan ditetapkan dulu, jangan diubah setelah melihat hasil
KANDIDAT = [(10, 30), (20, 50), (50, 200)]
LATIH = ("2019-01-01", "2022-12-31")
UJI = ("2023-01-01", "2024-12-31")

os.makedirs("data", exist_ok=True)


def ambil_data(symbol):
    """Baca dari cache jika ada, kalau belum unduh lalu simpan."""
    cache = f"data/{symbol}.csv"
    if os.path.exists(cache):
        return pd.read_csv(cache, index_col=0, parse_dates=True)[["close"]].dropna()

    raw = yf.download(symbol, start=START, end=END, auto_adjust=True, progress=False)
    time.sleep(3)  # jeda supaya Yahoo tidak membatasi permintaan
    if raw.empty:
        return None
    df = pd.DataFrame({"close": raw["Close"].squeeze()}).dropna()
    df.to_csv(cache)
    return df


def jalankan(df_all, fast, slow, mulai, selesai):
    """Return dan max drawdown strategi serta buy & hold pada satu rentang tanggal."""
    strategi.FAST, strategi.SLOW = fast, slow

    d = buat_sinyal(df_all)  # sinyal dihitung di data penuh dulu
    d["ret"] = d["close"].pct_change().fillna(0)
    d["trade"] = d["position"].diff().abs().fillna(0)
    d["strat_ret"] = d["position"] * d["ret"] - d["trade"] * FEE
    d = d.loc[mulai:selesai]

    eq_strat = (1 + d["strat_ret"]).cumprod()
    eq_bh = (1 + d["ret"]).cumprod()
    return {
        "ret_strat": eq_strat.iloc[-1] - 1,
        "ret_bh": eq_bh.iloc[-1] - 1,
        "dd_strat": (eq_strat / eq_strat.cummax() - 1).min(),
        "dd_bh": (eq_bh / eq_bh.cummax() - 1).min(),
        "transaksi": int(d["trade"].sum()),
    }


hasil = []
for symbol in DAFTAR_SAHAM:
    print(f"Memproses {symbol}...")
    df_all = ambil_data(symbol)
    if df_all is None:
        print(f"  Data {symbol} kosong, dilewati. Coba lagi nanti.")
        continue

    # pilih parameter dari data latihan berdasarkan return
    latih = {}
    for fast, slow in KANDIDAT:
        latih[(fast, slow)] = jalankan(df_all, fast, slow, *LATIH)["ret_strat"]
    fast, slow = max(latih, key=latih.get)

    # uji satu kali di data uji
    uji = jalankan(df_all, fast, slow, *UJI)
    hasil.append({
        "Saham": symbol,
        "Parameter": f"MA{fast}/{slow}",
        "Return strategi (%)": round(uji["ret_strat"] * 100, 2),
        "Return buy & hold (%)": round(uji["ret_bh"] * 100, 2),
        "Max DD strategi (%)": round(uji["dd_strat"] * 100, 2),
        "Max DD buy & hold (%)": round(uji["dd_bh"] * 100, 2),
        "Transaksi": uji["transaksi"],
    })

if hasil:
    tabel = pd.DataFrame(hasil)
    print("\nHasil uji out-of-sample (2023-2024):")
    print(tabel.to_string(index=False))
    tabel.to_csv("hasil_perbandingan.csv", index=False)
    print("\nTabel tersimpan di hasil_perbandingan.csv")