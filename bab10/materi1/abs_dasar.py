#!/usr/bin/env python3
"""abs(): nilai mutlak, selisih, toleransi, dan jenis bilangan lain.

Tema: pembacaan suhu, ketinggian, dan panah dua dimensi.
"""

from decimal import Decimal
from fractions import Fraction


class Panah:
    """Panah pada bidang datar, dari titik nol ke (x, y)."""

    def __init__(self, x, y):
        self.x = x
        self.y = y

    def __abs__(self):
        """Panjang panah: akar dari x kuadrat ditambah y kuadrat."""
        return (self.x**2 + self.y**2) ** 0.5


def percobaan_dasar():
    """Percobaan 1: abs pada berbagai jenis bilangan."""
    print("== Percobaan 1: jenis bilangan ==")
    contoh = [-7, 7, 0, -3.5, -0.0, 3 + 4j, -2 - 2j, True]
    for nilai in contoh:
        hasil = abs(nilai)
        print(f"abs({nilai!r:8}) = {hasil!r:20} tipe {type(hasil).__name__}")


def percobaan_selisih():
    """Percobaan 2: selisih tanpa peduli urutan."""
    print("== Percobaan 2: selisih ==")
    suhu_makassar = 31
    suhu_bandung = 24
    print("makassar - bandung      :", suhu_makassar - suhu_bandung)
    print("bandung - makassar      :", suhu_bandung - suhu_makassar)
    print("abs(makassar - bandung) :", abs(suhu_makassar - suhu_bandung))
    print("abs(bandung - makassar) :", abs(suhu_bandung - suhu_makassar))
    puncak = 1500
    lembah = 300
    print("beda tinggi             :", abs(lembah - puncak), "meter")


def percobaan_toleransi():
    """Percobaan 3: toleransi untuk pembacaan sensor dan float."""
    print("== Percobaan 3: toleransi ==")
    target = 36.6
    batas = 0.5
    for baca in (36.4, 37.3, 36.6):
        selisih = abs(baca - target)
        layak = selisih <= batas
        print(f"baca {baca}: selisih {selisih:.2f}, dalam batas: {layak}")
    print("0.1 + 0.2 == 0.3                  :", 0.1 + 0.2 == 0.3)
    print("selisihnya                        :", abs(0.1 + 0.2 - 0.3))
    print("abs(0.1 + 0.2 - 0.3) < 1e-9       :", abs(0.1 + 0.2 - 0.3) < 1e-9)


def percobaan_presisi():
    """Percobaan 4: Decimal dan Fraction."""
    print("== Percobaan 4: Decimal dan Fraction ==")
    d = Decimal("-2.50")
    f = Fraction(-1, 3)
    print("abs(Decimal('-2.50'))  :", abs(d), type(abs(d)).__name__)
    print("abs(Fraction(-1, 3))   :", abs(f), type(abs(f)).__name__)


def percobaan_objek_sendiri():
    """Percobaan 5: kelas buatan dan jenis yang tidak didukung."""
    print("== Percobaan 5: kelas buatan dan error ==")
    p = Panah(3, 4)
    print("abs(Panah(3, 4))  :", abs(p))
    print("abs(Panah(-6, 8)) :", abs(Panah(-6, 8)))
    for isi in ("5", [1, -2], None):
        try:
            abs(isi)
        except TypeError as e:
            print("TypeError:", e)


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_selisih()
    percobaan_toleransi()
    percobaan_presisi()
    percobaan_objek_sendiri()


if __name__ == "__main__":
    main()
