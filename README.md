# Simulasi Strategi Moving Average Crossover pada BBCA

Proyek belajar otomatisasi trading dengan analisis teknikal sederhana. Program ini menguji apakah strategi moving average (MA) pernah menghasilkan keuntungan lebih baik dari sekadar membeli dan menahan saham (buy & hold) pada periode 2019 sampai 2024.

> Proyek ini untuk tujuan belajar. Ini bukan rekomendasi untuk membeli atau menjual saham tertentu.

## Strategi

- **Aset:** BBCA.JK (Bank Central Asia, Bursa Efek Indonesia)
- **Periode data:** 1 Januari 2019 sampai 31 Desember 2024
- **Aturan:** pegang saham saat MA20 berada di atas MA50, dan tidak pegang saat sebaliknya
- **Biaya transaksi:** 0,15% per perubahan posisi
- **Modal simulasi:** Rp 10.000.000
- **Eksekusi:** sinyal hari ini dijalankan keesokan harinya untuk menghindari look-ahead bias

## Hasil

| Ukuran | Nilai |
|---|---|
| Return strategi | [isi dari terminal, misalnya 35,88%] |
| Return buy & hold | 110,01% |
| Jumlah transaksi | 28 |
| Max drawdown strategi | -18,92% |

![Grafik hasil simulasi](grafik_hasil.png)

## Kesimpulan

Dalam periode 2019 sampai 2024, strategi MA20/MA50 pada BBCA **kalah dari buy & hold**. Strategi ini memang mengurangi kerugian pada beberapa periode penurunan, tetapi tidak mampu menangkap sebagian besar kenaikan harga. Hasil backtest tidak menjamin hasil di masa depan.

## Keterbatasan

- Belum memperhitungkan slippage, pajak, dan kondisi likuiditas.
- Data diambil dari Yahoo Finance melalui yfinance, yang tidak resmi dan bisa berubah.
- Parameter MA belum diuji di periode terpisah (out-of-sample), sehingga hasilnya masih bersifat in-sample.
- Hanya satu saham dan satu strategi.

## Cara menjalankan

```
pip install pandas numpy yfinance matplotlib
python backtest.py
```

## Struktur proyek

- `config.py`: pengaturan saham, periode, dan modal
- `strategi.py`: aturan beli dan jual
- `backtest.py`: simulasi dan pembuatan grafik
- `data/`: cache data harga