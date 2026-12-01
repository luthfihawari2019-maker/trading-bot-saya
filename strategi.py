# strategi.py - aturan beli dan jual (resep)

import pandas as pd
from config import FAST, SLOW


def buat_sinyal(df: pd.DataFrame) -> pd.DataFrame:
    """Menambahkan kolom MA dan posisi ke tabel harga."""
    df = df.copy()

    # hitung dua garis rata-rata
    df["ma_fast"] = df["close"].rolling(FAST).mean()
    df["ma_slow"] = df["close"].rolling(SLOW).mean()

    # 1 = pegang saham, 0 = tidak pegang
    df["signal"] = (df["ma_fast"] > df["ma_slow"]).astype(int)

    # sinyal hari ini baru dijalankan besok (menghindari look-ahead bias)
    df["position"] = df["signal"].shift(1).fillna(0)

    return df