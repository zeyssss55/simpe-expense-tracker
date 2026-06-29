import json
import os
from datetime import datetime


class ExpenseTracker:
    def __init__(self, filename="data.json"):
        self.filename = filename
        self.transactions = []
        self.load()

    # --- Penyimpanan ---
    def load(self):
        """Muat data dari file JSON jika ada."""
        if os.path.exists(self.filename):
            try:
                with open(self.filename, "r") as f:
                    self.transactions = json.load(f)
            except (json.JSONDecodeError, IOError):
                print("⚠️  File data rusak, memulai dari kosong.")
                self.transactions = []

    def save(self):
        """Simpan data ke file JSON."""
        with open(self.filename, "w") as f:
            json.dump(self.transactions, f, indent=2)

    # --- Operasi utama ---
    def add(self, jenis, kategori, jumlah, keterangan=""):
        transaksi = {
            "jenis": jenis,              # "masuk" atau "keluar"
            "kategori": kategori,
            "jumlah": jumlah,
            "keterangan": keterangan,
            "tanggal": datetime.now().strftime("%Y-%m-%d %H:%M")
        }
        self.transactions.append(transaksi)
        self.save()

    def delete(self, index):
        if 0 <= index < len(self.transactions):
            self.transactions.pop(index)
            self.save()
            return True
        return False

    # --- Analisis ---
    def saldo(self):
        total = 0
        for t in self.transactions:
            if t["jenis"] == "masuk":
                total += t["jumlah"]
            else:
                total -= t["jumlah"]
        return total

    def ringkasan_kategori(self):
        """Total pengeluaran per kategori."""
        hasil = {}
        for t in self.transactions:
            if t["jenis"] == "keluar":
                hasil[t["kategori"]] = hasil.get(t["kategori"], 0) + t["jumlah"]
        return hasil