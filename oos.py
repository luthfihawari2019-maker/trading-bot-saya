# oos.py - uji out-of-sample: pilih parameter di 2019-2022, uji di 2023-2024

import pandas as pd
import strategi
from config import SYMBOL, FEE
from strategi import buat_sinyal

# baca data dari cache
df_all = pd.read_csv(f"data/{SYMBOL}.csv", index_col=0, parse_dates=True)
df_all = df_all[["close"]].dropna()


def jalankan(fast, slow, mulai, selesai):
    """Hitung return dan max drawdown strategi serta buy & hold pada rentang tanggal."""
    strategi.FAST, strategi.SLOW = fast, slow

    # hitung sinyal di data penuh supaya MA50 sudah punya cukup data sejak awal
    d = buat_sinyal(df_all)
    d["ret"] = d["close"].pct_change().fillna(0)
    d["trade"] = d["position"].diff().abs().fillna(0)
    d["strat_ret"] = d["position"] * d["ret"] - d["trade"] * FEE

    # baru potong sesuai periode
    d = d.loc[mulai:selesai]
    eq_strat = (1 + d["strat_ret"]).cumprod()
    eq_bh = (1 + d["ret"]).cumprod()

    ret_strat = eq_strat.iloc[-1] - 1
    ret_bh = eq_bh.iloc[-1] - 1
    dd_strat = (eq_strat / eq_strat.cummax() - 1).min()
    dd_bh = (eq_bh / eq_bh.cummax() - 1).min()
    return ret_strat, ret_bh, dd_strat, dd_bh, int(d["trade"].sum())


kandidat = [(10, 30), (20, 50), (50, 200)]

# 1. Pilih parameter di data latihan (2019-2022) berdasarkan return
hasil_latih = []
for fast, slow in kandidat:
    rs, rb, ds, db, n = jalankan(fast, slow, "2019-01-01", "2022-12-31")
    hasil_latih.append((fast, slow, rs))
    print(f"LATIH MA{fast}/{slow}: strategi {rs:.2%}, buy&hold {rb:.2%}, "
          f"max DD strategi {ds:.2%}, max DD buy&hold {db:.2%}, transaksi {n}")

fast_terpilih, slow_terpilih, _ = max(hasil_latih, key=lambda x: x[2])
print(f"\nParameter terpilih dari latihan: MA{fast_terpilih}/{slow_terpilih}")

# 2. Uji SATU KALI di data uji (2023-2024)
rs, rb, ds, db, n = jalankan(fast_terpilih, slow_terpilih, "2023-01-01", "2024-12-31")
print(f"\nUJI MA{fast_terpilih}/{slow_terpilih}:")
print(f"  return strategi   : {rs:.2%}")
print(f"  return buy & hold : {rb:.2%}")
print(f"  max DD strategi   : {ds:.2%}")
print(f"  max DD buy & hold : {db:.2%}")
print(f"  jumlah transaksi  : {n}")