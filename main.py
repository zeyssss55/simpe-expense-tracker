from tracker import ExpenseTracker


def minta_angka(pesan):
    """Minta input angka dengan validasi."""
    while True:
        try:
            return float(input(pesan))
        except ValueError:
            print("❌ Masukkan angka yang valid!")


def tampilkan_transaksi(tracker):
    if not tracker.transactions:
        print("\n(Belum ada transaksi)")
        return
    print("\n=== Daftar Transaksi ===")
    for i, t in enumerate(tracker.transactions):
        tanda = "+" if t["jenis"] == "masuk" else "-"
        print(f"{i}. [{t['tanggal']}] {tanda}Rp{t['jumlah']:,.0f} "
              f"({t['kategori']}) {t['keterangan']}")


def main():
    tracker = ExpenseTracker()

    while True:
        print("\n===== EXPENSE TRACKER =====")
        print("1. Tambah pemasukan")
        print("2. Tambah pengeluaran")
        print("3. Lihat semua transaksi")
        print("4. Lihat saldo")
        print("5. Ringkasan per kategori")
        print("6. Hapus transaksi")
        print("0. Keluar")

        pilihan = input("Pilih menu: ")

        if pilihan == "1" or pilihan == "2":
            jenis = "masuk" if pilihan == "1" else "keluar"
            kategori = input("Kategori: ")
            jumlah = minta_angka("Jumlah (Rp): ")
            ket = input("Keterangan (opsional): ")
            tracker.add(jenis, kategori, jumlah, ket)
            print("✅ Transaksi tersimpan!")

        elif pilihan == "3":
            tampilkan_transaksi(tracker)

        elif pilihan == "4":
            print(f"\n💰 Saldo saat ini: Rp{tracker.saldo():,.0f}")

        elif pilihan == "5":
            ringkasan = tracker.ringkasan_kategori()
            if not ringkasan:
                print("\n(Belum ada pengeluaran)")
            else:
                print("\n=== Pengeluaran per Kategori ===")
                for kategori, total in ringkasan.items():
                    print(f"{kategori}: Rp{total:,.0f}")

        elif pilihan == "6":
            tampilkan_transaksi(tracker)
            idx = int(minta_angka("Nomor transaksi yang dihapus: "))
            if tracker.delete(idx):
                print("🗑️ Transaksi dihapus.")
            else:
                print("❌ Nomor tidak valid.")

        elif pilihan == "0":
            print("Sampai jumpa! 👋")
            break

        else:
            print("❌ Pilihan tidak dikenal.")


if __name__ == "__main__":
    main()