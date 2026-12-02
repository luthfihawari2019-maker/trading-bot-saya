import os
import requests
from dotenv import load_dotenv

load_dotenv()
TOKEN = os.getenv("TELEGRAM_TOKEN")
CHAT_ID = os.getenv("TELEGRAM_CHAT_ID")

def kirim_pesan(teks):
    url = f"https://api.telegram.org/bot{TOKEN}/sendMessage"
    r = requests.post(url, data={"chat_id": CHAT_ID, "text": teks}, timeout=15)
    if r.status_code != 200:
        print("Gagal kirim:", r.status_code, r.text)
    return r

if __name__ == "__main__":
    print("TOKEN terbaca:", bool(TOKEN), "| CHAT_ID:", CHAT_ID)
    kirim_pesan("Halo, bel dari laptop berhasil berbunyi!")
    print("Selesai.")