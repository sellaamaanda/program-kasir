"""Program kasir berbasis terminal.

Menu:
1. Transaksi baru
2. Ringkasan hari ini
3. Keluar

Aturan diskon:
- total < 50.000 : diskon 0
- 50.000 <= total < 100.000 : diskon 5%
- total >= 100.000 : diskon 10%
"""

def baca_angka_positif(pesan):
    """Membaca input angka bulat positif dari pengguna.

    Terus meminta input sampai pengguna memasukkan angka
    bulat yang tidak negatif. Jika input tidak valid,
    tampilkan pesan dan minta ulang.

    Args:
        pesan (str): Teks prompt yang ditampilkan ke pengguna.

    Returns:
        int: Angka bulat >= 0 yang dimasukkan pengguna.
    """
    while True:
        try:
            nilai = int(input(pesan))
            if nilai < 0:
                print("Input tidak boleh negatif. Coba lagi.")
                continue
            return nilai
        except ValueError:
            print("Input tidak valid. Masukkan angka bulat.")
            continue

def hitung_diskon(total):
    """Menghitung diskon berdasarkan total belanja.

    Args:
        total (int): Total belanja sebelum diskon.

    Returns:
        tuple[int, int, int]: (diskon, total_bayar, persen_diskon)
    """
    if total >= 100000:
        persen = 10
    elif total >= 50000:
        persen = 5
    else:
        persen = 0

    diskon = total * persen // 100
    total_bayar = total - diskon
    return diskon, total_bayar, persen

def main():
    """Menjalankan menu utama program kasir."""
    jumlah_transaksi = 0
    total_penjualan = 0

    while True:
        print("\n=== PROGRAM KASIR ===")
        print("1. Transaksi baru")
        print("2. Ringkasan hari ini")
        print("3. Keluar")

        pilihan = input("Pilih menu (1/2/3): ").strip()

        if pilihan == "1":
            print("\n--- Transaksi Baru ---")
            print("Masukkan harga barang satu per satu.")
            print("Ketik 0 jika sudah selesai.")

            total = 0
            jumlah_barang = 0
            while True:
                harga = baca_angka_positif("Harga barang: ")
                if harga == 0:
                    break
                total += harga
                jumlah_barang += 1

            diskon, total_bayar, persen = hitung_diskon(total)

            print("\n--- Struk ---")
            print(f"Jumlah barang : {jumlah_barang}")
            print(f"Total         : Rp {total}")
            print(f"Diskon ({persen}%) : Rp {diskon}")
            print(f"Total bayar   : Rp {total_bayar}")

            jumlah_transaksi += 1
            total_penjualan += total_bayar

        elif pilihan == "2":
            print("\n--- Ringkasan Hari Ini ---")
            print(f"Jumlah transaksi : {jumlah_transaksi}")
            print(f"Total penjualan  : Rp {total_penjualan}")

        elif pilihan == "3":
            print("Terima kasih. Program selesai.")
            break

        else:
            print("Pilihan tidak valid.")

if __name__ == "__main__":
    main()