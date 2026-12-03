"""Unit test untuk fungsi hitung_diskon di kasir.py."""

from kasir import hitung_diskon

def jalankan_tes():
    """Menjalankan minimal 6 kasus uji untuk hitung_diskon."""
    kasus = [
        (0, 0, 0, 0),
        (20000, 0, 20000, 0),
        (49999, 0, 49999, 0),
        (50000, 2500, 47500, 5),
        (60000, 3000, 57000, 5),
        (99000, 4950, 94050, 5),
        (100000, 10000, 90000, 10),
        (150000, 15000, 135000, 10),
    ]

    semua_lulus = True
    for total, exp_diskon, exp_bayar, exp_persen in kasus:
        diskon, bayar, persen = hitung_diskon(total)
        if diskon == exp_diskon and bayar == exp_bayar and persen == exp_persen:
            status = "LULUS"
        else:
            status = "GAGAL"
            semua_lulus = False
        print(f"total={total} -> diskon={diskon}, bayar={bayar}, {persen}% : {status}")

    print()
    if semua_lulus:
        print("Semua uji LULUS")
    else:
        print("Ada uji GAGAL")

if __name__ == "__main__":
    jalankan_tes()