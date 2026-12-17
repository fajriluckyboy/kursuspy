#!/usr/bin/env python3
"""round(): pembulatan, seri ke genap, dan jebakan float.

Tema: konstanta fisika dan astronomi, curah hujan (cuaca), indeks saham
(ekonomi), dan penjumlahan berulang (komputasi).

Sumber data (diakses 8 November 2026):
- Kecepatan cahaya dan satu satuan astronomi (AU): nilai tepat menurut
  definisi (SI dan Persatuan Astronomi Internasional, IAU).
- IHSG: penutupan 6 November 2026 sebesar 5.050,429 poin, naik 20,168
  poin (laporan Metro TV). Media lain menulis 5.050,42 dan 5.050,43.
- Curah hujan: data contoh rekaan, sengaja dibuat tepat di titik
  tengah untuk memperlihatkan seri. Bukan data pengukuran.
"""

from decimal import ROUND_HALF_UP, Decimal
from fractions import Fraction


def potong_dua_desimal(x):
    """Potong (bukan bulatkan) x menjadi dua angka di belakang koma."""
    return int(x * 100) / 100


def bulat_setengah_naik(angka):
    """Bulatkan ke bilangan bulat, seri menjauhi nol (setengah naik)."""
    return Decimal(str(angka)).quantize(Decimal("1"), rounding=ROUND_HALF_UP)


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, OverflowError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_dasar():
    """Percobaan 1: round() tanpa jumlah desimal."""
    print("== Percobaan 1: round(x) ==")
    for x in (2.4, 2.6, -2.6, 0.5, 1.5, 2.5, 3.5, 4.5, -0.5, -1.5, -2.5):
        print(f"round({x!r:5}) = {round(x)}")
    print("jenis round(2.5)       :", type(round(2.5)).__name__)
    print("int(2.6) dan round(2.6):", int(2.6), "dan", round(2.6))
    print("int(-2.6), round(-2.6) :", int(-2.6), "dan", round(-2.6))


def percobaan_desimal():
    """Percobaan 2: jumlah desimal positif, nol, dan negatif."""
    print("== Percobaan 2: round(x, ndigits) ==")
    pi = 3.14159
    print("round(3.14159, 2)     :", round(pi, 2))
    print("round(3.14159, 0)     :", round(pi, 0))
    print("round(3.14159)        :", round(pi))
    print("jenis round(pi, 0)    :", type(round(pi, 0)).__name__)
    print("jenis round(5, 2)     :", type(round(5, 2)).__name__)
    au = 149_597_870.7  # satu AU, kilometer (km)
    print("1 AU ke jutaan km     :", round(au, -6))
    print("1 AU ke ribuan km     :", round(au, -3))
    c = 299_792_458  # kecepatan cahaya, meter per sekon (m/s)
    print("c ke ratusan ribu m/s :", round(c, -5))
    print("c ke ribuan m/s       :", round(c, -3))
    print("jenis round(c, -5)    :", type(round(c, -5)).__name__)
    for n in (15, 25, 35):
        print(f"round({n}, -1) = {round(n, -1)}")
    for n in (1250, 1350):
        print(f"round({n}, -2) = {round(n, -2)}")


def percobaan_float():
    """Percobaan 3: nilai float yang tersimpan tidak persis."""
    print("== Percobaan 3: nilai tersimpan ==")
    for x in (0.125, 0.375, 2.675, 1.005):
        print(f"round({x!r}, 2) = {round(x, 2)}")
        print(f"   tersimpan : {Decimal(x)}")
    print("Decimal('2.675')      :", Decimal("2.675"))
    print("f-string 2.675 :.2f   :", f"{2.675:.2f}")
    print("f-string 2.5 :.0f     :", f"{2.5:.0f}")
    print("f-string 3.5 :.0f     :", f"{3.5:.0f}")
    pola = Decimal("0.01")
    naik = Decimal("2.675").quantize(pola, rounding=ROUND_HALF_UP)
    print("quantize setengah naik:", naik)


def percobaan_bias():
    """Percobaan 4: seri ke genap lawan seri ke atas."""
    print("== Percobaan 4: bias pembulatan ==")
    hujan_mm = [0.5, 1.5, 2.5, 3.5, 4.5, 5.5, 6.5, 7.5, 8.5, 9.5]
    genap = []
    naik = []
    for x in hujan_mm:
        genap.append(round(x))
        naik.append(int(bulat_setengah_naik(x)))
    asli = sum(hujan_mm)
    print("curah hujan (mm)      :", hujan_mm)
    print("jumlah asli (mm)      :", asli)
    print("dibulatkan ke genap   :", genap)
    print("   jumlahnya (mm)     :", sum(genap))
    print("dibulatkan setengah naik:", naik)
    print("   jumlahnya (mm)     :", sum(naik))
    print(f"bias ke genap : {sum(genap) - asli:+.1f} mm")
    print(f"bias ke atas  : {sum(naik) - asli:+.1f} mm")
    print("-- cara tidak baku: int(x + 0.5) --")
    for x in (3.7, -3.7, -2.5):
        print(
            f"x = {x!r:5} | int(x + 0.5) = {int(x + 0.5):3} | "
            f"round(x) = {round(x):3}"
        )


def percobaan_jenis_lain():
    """Percobaan 5: jenis bilangan lain dan masukan bermasalah."""
    print("== Percobaan 5: jenis lain dan error ==")
    coba('round(Decimal("2.5"))', round, Decimal("2.5"))
    coba('round(Decimal("2.665"), 2)', round, Decimal("2.665"), 2)
    pola = Decimal("0.01")
    naik = Decimal("2.665").quantize(pola, rounding=ROUND_HALF_UP)
    print(f"{'quantize setengah naik':28} -> {naik!r}")
    coba("round(Fraction(5, 2))", round, Fraction(5, 2))
    coba("round(Fraction(7, 2))", round, Fraction(7, 2))
    coba("round(Fraction(7, 3), 2)", round, Fraction(7, 3), 2)
    coba('round(float("inf"))', round, float("inf"))
    coba('round(float("nan"))', round, float("nan"))
    coba('round(float("inf"), 2)', round, float("inf"), 2)
    coba('round("3.5")', round, "3.5")
    coba("round(3.14159, 2.0)", round, 3.14159, 2.0)
    coba('round(float("3.5"))', lambda: round(float("3.5")))


def percobaan_ihsg():
    """Percobaan 6: IHSG, memotong lawan membulatkan."""
    print("== Percobaan 6: IHSG, potong lawan bulatkan ==")
    penutupan = 5050.429  # poin
    naik_poin = 20.168  # poin
    print("potong dua desimal    :", potong_dua_desimal(penutupan))
    print("round(x, 2)           :", round(penutupan, 2))
    print("f-string :.2f         :", f"{penutupan:.2f}")
    sebelumnya = penutupan - naik_poin
    persen = naik_poin / sebelumnya * 100
    print("penutupan sebelumnya  :", round(sebelumnya, 3), "poin")
    print("persen, tak dibulatkan:", persen)
    print("round(persen, 2)      :", round(persen, 2))
    print("f-string persen       :", f"{persen:.2f}")
    print(
        "jenis round / f-string:",
        type(round(persen, 2)).__name__,
        "/",
        type(f"{persen:.2f}").__name__,
    )


def percobaan_jumlah():
    """Percobaan 7: penjumlahan berulang pada float."""
    print("== Percobaan 7: jumlah berulang ==")
    total = 0.0
    for _ in range(10):
        total += 0.1
    print("total += 0.1 (10 kali):", total)
    print("sama dengan 1.0 ?     :", total == 1.0)
    print("sum([0.1] * 10)       :", sum([0.1] * 10))
    print("round(total, 2)       :", round(total, 2))
    print("round(total, 2) == 1.0:", round(total, 2) == 1.0)
    gabung = 0.1 + 0.2
    print("0.1 + 0.2             :", gabung)
    print("round(0.1 + 0.2, 2)   :", round(gabung, 2))
    print("hasil bulat == 0.3 ?  :", round(gabung, 2) == 0.3)
    print("abs(selisih) < 1e-9 ? :", abs(gabung - 0.3) < 1e-9)


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_desimal()
    percobaan_float()
    percobaan_bias()
    percobaan_jenis_lain()
    percobaan_ihsg()
    percobaan_jumlah()


if __name__ == "__main__":
    main()
