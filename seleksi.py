# seleksi.py - pilih 1 saham momentum tertinggi tiap akhir bulan, uji di 2023-2024

import os
import time
import pandas as pd
import yfinance as yf
from config import DAFTAR_SAHAM, START, END, FEE

# aturan ditetapkan dulu, jangan diubah setelah melihat hasil
LOOKBACK = 126                  # sekitar 6 bulan perdagangan
BENCHMARK = "^JKSE"             # IHSG, hanya pembanding
SAHAM = [s for s in DAFTAR_SAHAM if not s.startswith("^")]
import sys

PERIODE = {
    "2019-2022": ("2019-01-01", "2022-12-31"),
    "2023-2024": ("2023-01-01", "2024-12-31"),
}
TAG = sys.argv[1] if len(sys.argv) > 1 else "2023-2024"
UJI = PERIODE[TAG]

os.makedirs("data", exist_ok=True)


def ambil(symbol):
    """Baca dari cache jika ada, kalau belum unduh lalu simpan."""
    cache = f"data/{symbol}.csv"
    if os.path.exists(cache):
        return pd.read_csv(cache, index_col=0, parse_dates=True)[["close"]].dropna()
    raw = yf.download(symbol, start=START, end=END, auto_adjust=True, progress=False)
    time.sleep(3)
    if raw.empty:
        return None
    df = pd.DataFrame({"close": raw["Close"].squeeze()}).dropna()
    df.to_csv(cache)
    return df


def ringkas(r):
    """Return total dan max drawdown dari deret return harian."""
    eq = (1 + r).cumprod()
    return eq.iloc[-1] - 1, (eq / eq.cummax() - 1).min()


# 1. Kumpulkan harga semua saham dan IHSG
semua = {}
for s in SAHAM + [BENCHMARK]:
    print(f"Membaca {s}...")
    d = ambil(s)
    if d is None:
        print(f"  Data {s} kosong, dilewati.")
        continue
    semua[s] = d["close"]

harga = pd.DataFrame(semua).sort_index().ffill(limit=5)
saham = [s for s in SAHAM if s in harga.columns]

# 2. Momentum 6 bulan, dihitung dari data sampai hari itu
mom = harga[saham].pct_change(LOOKBACK)

# 3. Pilih satu saham di setiap akhir bulan
akhir_bulan = mom.groupby(mom.index.to_period("M")).tail(1).index
pilihan = {}
for tgl in akhir_bulan:
    baris = mom.loc[tgl].dropna()
    if len(baris):
        pilihan[tgl] = baris.idxmax()
pilihan = pd.Series(pilihan)

# 4. Kepemilikan harian: pilihan berlaku mulai hari berikutnya
kepemilikan = pilihan.reindex(harga.index).ffill().shift(1)

# 5. Return strategi harian
ret_saham = harga[saham].pct_change().fillna(0)
ret_strat = pd.Series(0.0, index=harga.index)
for s in saham:
    masuk = kepemilikan == s
    ret_strat[masuk] = ret_saham.loc[masuk, s]

# biaya: beli saat masuk, jual+beli saat pindah saham
prev = kepemilikan.shift(1)
ada_ganti = kepemilikan.notna() & (kepemilikan != prev)
biaya = ada_ganti.astype(float) * FEE + (ada_ganti & prev.notna()).astype(float) * FEE
ret_strat = ret_strat - biaya

# 6. Pembanding
ret_ihsg = harga[BENCHMARK].pct_change().fillna(0)
ret_rata = ret_saham.mean(axis=1)  # rata-rata harian semua saham

# 7. Hitung hasil hanya pada periode uji
hasil = []
for nama, serie in {
    "Strategi momentum": ret_strat,
    "IHSG": ret_ihsg,
    "Rata-rata saham": ret_rata,
}.items():
    ret_total, dd = ringkas(serie.loc[UJI[0]:UJI[1]])
    hasil.append({
        "Strategi": nama,
        "Return (%)": round(ret_total * 100, 2),
        "Max DD (%)": round(dd * 100, 2),
    })

tabel = pd.DataFrame(hasil)
print("\nPilihan saham tiap bulan (periode uji):")
print(pilihan.loc[UJI[0]:UJI[1]].to_string())
print(f"\nHasil uji {TAG}:")
print(tabel.to_string(index=False))
tabel.to_csv(f"hasil_seleksi_{TAG}.csv", index=False)
print(f"\nTabel tersimpan di hasil_seleksi_{TAG}.csv")
# 8. Buy & hold masing-masing saham (pembanding tambahan, tabel utama tidak berubah)
bh = []
for s in saham:
    ret_total, dd = ringkas(ret_saham[s].loc[UJI[0]:UJI[1]])
    bh.append({
        "Saham": s,
        "Return (%)": round(ret_total * 100, 2),
        "Max DD (%)": round(dd * 100, 2),
    })
tabel_bh = pd.DataFrame(bh)
print(f"\nBuy & hold masing-masing saham ({TAG}):")
print(tabel_bh.to_string(index=False))
tabel_bh.to_csv(f"buyhold_saham_{TAG}.csv", index=False)
from notifikasi import kirim_pesan
kirim_pesan("Hasil uji " + TAG + ":\n" + tabel.to_string(index=False))