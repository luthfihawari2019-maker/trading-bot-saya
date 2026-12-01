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

## Uji out-of-sample (tiga saham)

Aturan ditetapkan sebelum pengujian: parameter dipilih dari data latihan 2019–2022 berdasarkan return strategi, lalu diuji satu kali di 2023–2024 tanpa diubah lagi. Kandidat parameter: MA10/30, MA20/50, dan MA50/200.

| Saham | Parameter | Return strategi | Return buy & hold | Max DD strategi | Max DD buy & hold | Transaksi |
|---|---|---|---|---|---|---|
| BBCA.JK | MA20/50 | 3,27% | 19,23% | -8,36% | -11,43% | 10 |
| BMRI.JK | MA10/30 | 39,93% | 26,90% | -11,75% | -23,83% | 14 |
| TLKM.JK | MA50/200 | -27,18% | -20,09% | -30,19% | -36,42% | 4 |

## Uji seleksi momentum (per bulan, satu saham)

Setiap akhir bulan, program memilih satu saham dari daftar dengan return 6 bulan (126 hari perdagangan) tertinggi. Pilihan berlaku mulai hari perdagangan berikutnya. Biaya 0,15% dihitung pada setiap perpindahan. IHSG hanya sebagai pembanding.

Daftar saham: BBCA.JK, BMRI.JK, TLKM.JK. Daftar ini dipilih dari saham yang masih ada hari ini, sehingga ada bias survivorship dan hasilnya cenderung lebih baik dari kenyataan.

**Periode uji 2023–2024**

| Strategi | Return | Max DD |
|---|---|---|
| Momentum (1 saham/bulan) | 15,95% | -20,62% |
| IHSG | 3,35% | -11,74% |
| Rata-rata saham | 9,36% | -18,17% |

**Periode 2019–2022 (uji terpisah, aturan sama)**

| Strategi | Return | Max DD |
|---|---|---|
| Momentum (1 saham/bulan) | 34,75% | -51,61% |
| IHSG | 10,83% | -39,86% |
| Rata-rata saham | 59,53% | -38,76% ||

**Kesimpulan:** momentum memberi return lebih tinggi dari IHSG di kedua periode, tetapi di 2019–2022 ia kalah dari rata-rata saham dan drawdown-nya paling dalam (-51,61%), termasuk saat krisis 2020. Keunggulannya belum konsisten terhadap pasar saham secara luas. Hasil ini hanya dari tiga saham dan dua periode, sehingga belum bisa digeneralisasi dan bukan rekomendasi untuk membeli saham tertentu.

Momentum memberi return lebih tinggi dari IHSG di kedua periode, tetapi di 2019–2022 kalah dari rata-rata saham dan drawdown-nya paling dalam (-51,61%), termasuk saat krisis 2020. Keunggulannya belum konsisten terhadap pasar saham secara luas

**Kesimpulan:** strategi MA tidak menunjukkan keunggulan yang konsisten di tiga saham yang diuji. BMRI menang di return dan drawdown, BBCA hanya menurunkan drawdown, dan TLKM rugi di kedua pendekatan. Hasil ini hanya mencakup satu periode uji dan tiga saham, sehingga belum bisa digeneralisasi.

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

## Pembanding: buy & hold masing-masing saham

Tabel ini membandingkan momentum dengan membeli satu saham lalu menahannya tanpa perubahan.

| Periode | Strategi / Saham | Return | Max DD |
|---|---|---|---|
| 2023–2024 | Momentum | 15,95% | -20,62% |
| 2023–2024 | Buy & hold BBCA | 19,23% | -11,43% |
| 2023–2024 | Buy & hold BMRI | 26,90% | -23,83% |
| 2023–2024 | Buy & hold TLKM | -20,09% | -36,42% |
| 2019–2022 | Momentum | 34,75% | -51,61% |
| 2019–2022 | Buy & hold BBCA | 76,13% | -35,56% |
| 2019–2022 | Buy & hold BMRI | 58,12% | -52,05% |
| 2019–2022 | Buy & hold TLKM | 19,29% | -41,39% |

**Kesimpulan:** momentum tidak mengungguli saham terbaik di kedua periode, dan drawdown-nya tidak lebih kecil dari saham tersebut. Dibandingkan rata-rata buy & hold ketiga saham, momentum menang di 2023–2024 tetapi kalah di 2019–2022. Dengan tiga saham dan dua periode, hasil ini belum cukup untuk menyimpulkan bahwa strategi ini layak dipakai.