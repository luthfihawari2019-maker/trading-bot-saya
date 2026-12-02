# config.py - pengaturan proyek

SYMBOL = "BBCA.JK"          # saham yang diuji
START = "2019-01-01"        # tanggal mulai data
END = "2024-12-31"          # tanggal akhir data
FAST = 20                   # periode MA cepat
SLOW = 50                   # periode MA lambat
MODAL_AWAL = 10_000_000     # modal simulasi (Rp)
FEE = 0.0015                # biaya per transaksi (0,15%)
DAFTAR_SAHAM = ["BBCA.JK", "BMRI.JK", "TLKM.JK", "BBRI.JK", "ASII.JK", "UNVR.JK", "^JKSE"]