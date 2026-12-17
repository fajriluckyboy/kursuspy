#!/usr/bin/env python3
"""Modul math, bagian C: fabs, fmod, fsum, factorial, gcd, isnan,
isinf, dan isclose.

Tema: jarum jam dan fase bulan (astronomi), data sensor suhu (fisika),
undian, kata sandi, dan genetika Mendel (peluang), resep dan rasio gigi
sepeda (rasio), serta perbandingan float (komputasi).

Sumber dan label data:
- Bulan sinodik rata-rata 29,530588 hari: PERKIRAAN rata-rata; tiap
  siklus sebenarnya bervariasi beberapa jam.
- Hari acuan fase bulan, pembacaan sensor, resep, dan gigi sepeda:
  data contoh rekaan.
- Rasio Mendel 3 : 1 (peluang dominan 0,75): nilai teoretis dari
  persilangan dua individu heterozigot.
- Kartu remi 52 lembar, undian 6 dari 49, dan sandi 8 karakter dari
  62 simbol: hitungan contoh.
"""

import math
from decimal import Decimal
from fractions import Fraction

# Panjang rata-rata satu siklus bulan (bulan sinodik), hari; perkiraan.
BULAN_SINODIK_HARI = 29.530588


def sudut_jarum(jam, menit):
    """Sudut terkecil (derajat) antara jarum jam dan jarum menit.

    Jarum jam berputar 30 derajat per jam dan 0,5 derajat per menit.
    Jarum menit berputar 6 derajat per menit.
    """
    sudut_jam = math.fmod(jam, 12) * 30 + menit * 0.5
    sudut_menit = menit * 6
    selisih = math.fabs(sudut_jam - sudut_menit)
    return min(selisih, 360 - selisih)


def fraksi_siklus(hari):
    """Posisi dalam siklus bulan, 0 sampai 1 (kurang dari 1)."""
    return (hari % BULAN_SINODIK_HARI) / BULAN_SINODIK_HARI


def peluang_binomial(n, k, p):
    """Peluang tepat k berhasil dari n percobaan, peluang berhasil p."""
    return math.comb(n, k) * p**k * (1 - p) ** (n - k)


def kombinasi_manual(n, k):
    """Kombinasi lewat tiga faktorial (untuk dibandingkan dengan comb)."""
    pembilang = math.factorial(n)
    penyebut = math.factorial(k) * math.factorial(n - k)
    return pembilang // penyebut


def klasifikasi(x):
    """Beri label untuk x: nan, tak hingga, atau normal."""
    if math.isnan(x):
        return "bukan angka (nan)"
    if math.isinf(x):
        return "tak hingga"
    return "normal"


def rata_rata_bersih(data):
    """Rata-rata data tanpa nan dan tak hingga."""
    bersih = []
    for x in data:
        if math.isfinite(x):
            bersih.append(x)
    if not bersih:
        raise ValueError("tidak ada data yang valid")
    return math.fsum(bersih) / len(bersih)


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, OverflowError, ZeroDivisionError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_fabs():
    """Percobaan 1: fabs lawan abs."""
    print("== Percobaan 1: fabs lawan abs ==")
    for x in (-5, 5, -2.5, 0.0, -0.0):
        print(f"x = {x!r:5} | abs = {abs(x)!r:5} | " f"fabs = {math.fabs(x)!r}")
    print("jenis abs(-5)        :", type(abs(-5)).__name__)
    print("jenis fabs(-5)       :", type(math.fabs(-5)).__name__)
    print("abs(3+4j)            :", abs(3 + 4j))
    print("abs(Fraction(-7, 2)) :", repr(abs(Fraction(-7, 2))))
    print("fabs(Fraction(-7, 2)):", repr(math.fabs(Fraction(-7, 2))))
    coba("fabs(3+4j)", math.fabs, 3 + 4j)
    coba('fabs(Decimal("-2.5"))', math.fabs, Decimal("-2.5"))
    coba("fabs(True)", math.fabs, True)
    coba("fabs(-inf)", math.fabs, -math.inf)
    coba("fabs(nan)", math.fabs, math.nan)
    coba("fabs(10 ** 400)", math.fabs, 10**400)
    coba('fabs("5")', math.fabs, "5")
    coba("fabs(None)", math.fabs, None)


def percobaan_fmod():
    """Percobaan 2: fmod lawan %, sudut, jarum jam, dan fase bulan."""
    print("== Percobaan 2: fmod lawan % ==")
    for x, y in ((7, 3), (-7, 3), (7, -3), (-7, -3), (5.5, 2)):
        print(
            f"x={x!r:5} y={y!r:3} | x % y = {x % y!r:5} | "
            f"fmod = {math.fmod(x, y)!r}"
        )
    print("jenis 7 % 3          :", type(7 % 3).__name__)
    print("jenis fmod(7, 3)     :", type(math.fmod(7, 3)).__name__)
    print("1 % 0.1              :", 1 % 0.1)
    print("fmod(1, 0.1)         :", math.fmod(1, 0.1))
    print("-- sudut (derajat) --")
    for sudut in (400, 360, -30, -390):
        print(
            f"{sudut:5} derajat | fmod 360 = "
            f"{math.fmod(sudut, 360)!r:7} | % 360 = {sudut % 360}"
        )
    print("-- jarum jam --")
    for jam, menit in ((12, 0), (3, 0), (6, 0), (2, 30), (10, 10)):
        print(f"pukul {jam:02}:{menit:02} -> " f"{sudut_jarum(jam, menit):.1f} derajat")
    print("-- fase bulan (hari acuan rekaan) --")
    for hari in (0, 7.4, 14.8, 29.53, 100, -10):
        usia = hari % BULAN_SINODIK_HARI
        usia_fmod = math.fmod(hari, BULAN_SINODIK_HARI)
        print(
            f"hari {hari!r:6} | % = {usia:7.3f} | "
            f"fmod = {usia_fmod:7.3f} | "
            f"posisi siklus {fraksi_siklus(hari) * 100:5.1f} persen"
        )
    coba("fmod(5, 0)", math.fmod, 5, 0)
    coba("5 % 0", lambda: 5 % 0)
    coba("fmod(inf, 3)", math.fmod, math.inf, 3)
    coba("fmod(3, inf)", math.fmod, 3, math.inf)
    coba("fmod(nan, 3)", math.fmod, math.nan, 3)
    coba('fmod("7", 3)', math.fmod, "7", 3)


def percobaan_fsum():
    """Percobaan 3: fsum lawan sum lawan penjumlahan manual."""
    print("== Percobaan 3: fsum ==")
    # 1000 pembacaan, tiap selisih 0,1 derajat Celsius (data rekaan).
    data = [0.1] * 1000
    total_manual = 0.0
    for x in data:
        total_manual += x
    print("harapan matematis    : 100.0")
    print("total += x           :", total_manual)
    print("sum(data)            :", sum(data))
    print("math.fsum(data)      :", math.fsum(data))
    # Data rekaan dengan lonjakan besar; jumlah sebenarnya 2.0.
    lonjakan = [1e16, 1.0, -1e16, 1.0]
    total_manual = 0.0
    for x in lonjakan:
        total_manual += x
    print("-- data dengan lonjakan, harapan 2.0 --")
    print("total += x           :", total_manual)
    print("sum(lonjakan)        :", sum(lonjakan))
    print("math.fsum(lonjakan)  :", math.fsum(lonjakan))
    print("jenis sum([1, 2, 3]) :", type(sum([1, 2, 3])).__name__)
    print("jenis fsum([1, 2, 3]):", type(math.fsum([1, 2, 3])).__name__)
    coba("fsum([])", math.fsum, [])
    coba("fsum([inf, 1.0])", math.fsum, [math.inf, 1.0])
    coba("fsum([inf, -inf])", math.fsum, [math.inf, -math.inf])
    coba("fsum([nan, 1.0])", math.fsum, [math.nan, 1.0])
    coba('fsum(["a"])', math.fsum, ["a"])
    coba("fsum(1, 2)", math.fsum, 1, 2)
    coba("fsum(5)", math.fsum, 5)


def percobaan_faktorial():
    """Percobaan 4: faktorial, permutasi, kombinasi, dan peluang."""
    print("== Percobaan 4: faktorial dan peluang ==")
    for n in (0, 1, 5, 10, 20):
        print(f"{n}! = {math.factorial(n):,}")
    print("jenis factorial(5)   :", type(math.factorial(5)).__name__)
    print("5! == 5 * 4!         :", math.factorial(5) == 5 * math.factorial(4))
    print(f"52! (susunan kartu)  : {math.factorial(52):.3e}")
    print("jumlah digit 100!    :", len(str(math.factorial(100))))
    print("jumlah digit 1000!   :", len(str(math.factorial(1000))))
    print("-- permutasi lawan kombinasi, 3 dari 10 --")
    print("perm(10, 3)          :", math.perm(10, 3))
    print("comb(10, 3)          :", math.comb(10, 3))
    print(
        "comb * 3! == perm    :",
        math.comb(10, 3) * math.factorial(3) == math.perm(10, 3),
    )
    print("comb lewat faktorial :", kombinasi_manual(10, 3))
    print("-- undian 6 dari 49 --")
    print(f"banyak kombinasi     : {math.comb(49, 6):,}")
    print(f"peluang satu tiket   : {1 / math.comb(49, 6):.3e}")
    print("-- kata sandi 8 karakter dari 62 simbol --")
    print(f"boleh berulang       : {62 ** 8:,}")
    print(f"tanpa pengulangan    : {math.perm(62, 8):,}")
    print("-- genetika Mendel, 4 keturunan, peluang dominan 0,75 --")
    peluang = []
    for k in range(5):
        peluang.append(peluang_binomial(4, k, 0.75))
        print(f"tepat {k} dominan      : {peluang[k]:.4f}")
    print("jumlah seluruhnya    :", math.fsum(peluang))
    coba("factorial(-1)", math.factorial, -1)
    coba("factorial(5.0)", math.factorial, 5.0)
    coba("factorial(2.5)", math.factorial, 2.5)
    coba('factorial("5")', math.factorial, "5")
    coba("factorial(True)", math.factorial, True)
    coba("float(factorial(171))", lambda: float(math.factorial(171)))
    coba("comb(3, 5)", math.comb, 3, 5)
    coba("comb(-1, 2)", math.comb, -1, 2)
    coba("comb(5.0, 2)", math.comb, 5.0, 2)
    coba("perm(5)", math.perm, 5)


def percobaan_gcd():
    """Percobaan 5: gcd dan lcm pada resep dan rasio gigi."""
    print("== Percobaan 5: gcd dan lcm ==")
    gula, tepung, mentega = 150, 450, 300  # gram (g), rekaan
    fpb = math.gcd(gula, tepung, mentega)
    print("gcd resep (g)        :", fpb)
    print(
        f"rasio resep          : {gula // fpb} : {tepung // fpb} : " f"{mentega // fpb}"
    )
    print("gcd bersarang        :", math.gcd(math.gcd(gula, tepung), mentega))
    print("Fraction(150, 450)   :", Fraction(150, 450))
    depan, belakang = 48, 18  # jumlah gigi, rekaan
    fpb = math.gcd(depan, belakang)
    kpk = math.lcm(depan, belakang)
    print(f"rasio gigi {depan}:{belakang}    : {depan // fpb} : " f"{belakang // fpb}")
    print(f"lcm gigi             : {kpk} gigi lewat")
    print(f"gigi depan berputar  : {kpk // depan} kali")
    print(f"gigi belakang berputar: {kpk // belakang} kali")
    coba("gcd(12, 18)", math.gcd, 12, 18)
    coba("gcd(-12, 18)", math.gcd, -12, 18)
    coba("gcd(0, 5)", math.gcd, 0, 5)
    coba("gcd(0, 0)", math.gcd, 0, 0)
    coba("gcd(7, 13)", math.gcd, 7, 13)
    coba("gcd(12, 18, 30)", math.gcd, 12, 18, 30)
    coba("gcd(5)", math.gcd, 5)
    coba("gcd()", math.gcd)
    coba("lcm(4, 6)", math.lcm, 4, 6)
    coba("lcm(0, 5)", math.lcm, 0, 5)
    coba("lcm()", math.lcm)
    coba("gcd(12.0, 18)", math.gcd, 12.0, 18)
    coba('gcd("12", 18)', math.gcd, "12", 18)


def percobaan_khusus():
    """Percobaan 6: isnan, isinf, dan isfinite pada data sensor."""
    print("== Percobaan 6: nan dan inf ==")
    # Pembacaan suhu (derajat Celsius), rekaan; dua sensor rusak.
    bacaan = [27.5, math.nan, 28.1, math.inf, 26.9]
    for x in bacaan:
        print(f"{x!r:6} -> {klasifikasi(x)}")
    print("rata-rata mentah     :", sum(bacaan) / len(bacaan))
    print("rata-rata bersih     :", rata_rata_bersih(bacaan))
    print("inf - inf            :", math.inf - math.inf)
    print("inf * 0              :", math.inf * 0)
    coba("0.0 / 0.0", lambda: 0.0 / 0.0)
    n = math.nan
    print("nan == nan           :", n == n)
    print("n != n (tidak baku)  :", n != n)
    print("isnan(nan)           :", math.isnan(n))
    print("isinf(-inf)          :", math.isinf(-math.inf))
    print("isnan(inf), isinf(nan):", math.isnan(math.inf), math.isinf(math.nan))
    print("-inf == float('inf') :", -math.inf == float("inf"))
    print("isfinite(1e308)      :", math.isfinite(1e308))
    print("isfinite(inf)        :", math.isfinite(math.inf))
    coba('isnan(Decimal("NaN"))', math.isnan, Decimal("NaN"))
    coba("isnan(10 ** 400)", math.isnan, 10**400)
    coba('isnan("5")', math.isnan, "5")
    coba("isnan(None)", math.isnan, None)
    coba("rata_rata_bersih([nan])", rata_rata_bersih, [math.nan])


def percobaan_isclose():
    """Percobaan 7: isclose, toleransi relatif dan mutlak."""
    print("== Percobaan 7: isclose ==")
    gabung = 0.1 + 0.2
    print("0.1 + 0.2 == 0.3     :", gabung == 0.3)
    print("isclose(0.1 + 0.2, 0.3):", math.isclose(gabung, 0.3))
    print("-- toleransi relatif (bawaan 1e-09) --")
    print("isclose(1e10, 1e10 + 1)  :", math.isclose(1e10, 1e10 + 1))
    print("isclose(1.0, 1.0 + 1e-8) :", math.isclose(1.0, 1.0 + 1e-8))
    print(
        "isclose(22 / 7, pi, rel_tol=1e-3):",
        math.isclose(22 / 7, math.pi, rel_tol=1e-3),
    )
    print(
        "isclose(22 / 7, pi, rel_tol=1e-4):",
        math.isclose(22 / 7, math.pi, rel_tol=1e-4),
    )
    print("selisih 22/7 dan pi  :", abs(22 / 7 - math.pi))
    print("-- dekat nol butuh abs_tol --")
    print("isclose(0.0, 1e-12)  :", math.isclose(0.0, 1e-12))
    print("dengan abs_tol=1e-9  :", math.isclose(0.0, 1e-12, abs_tol=1e-9))
    print("-- contoh suhu: target 37,0 derajat Celsius --")
    baca = 36.98
    print(
        "isclose(36.98, 37.0, rel_tol=0, abs_tol=0.05):",
        math.isclose(baca, 37.0, rel_tol=0, abs_tol=0.05),
    )
    print("abs(selisih) <= 0.05 :", abs(baca - 37.0) <= 0.05)
    print("-- simetris --")
    print("isclose(100, 101, rel_tol=0.01):", math.isclose(100, 101, rel_tol=0.01))
    print("isclose(101, 100, rel_tol=0.01):", math.isclose(101, 100, rel_tol=0.01))
    print("-- nilai khusus --")
    print("isclose(inf, inf)    :", math.isclose(math.inf, math.inf))
    print("isclose(inf, -inf)   :", math.isclose(math.inf, -math.inf))
    print("isclose(nan, nan)    :", math.isclose(math.nan, math.nan))
    coba("isclose(1, 2, rel_tol=-1)", lambda: math.isclose(1, 2, rel_tol=-1))
    coba("isclose(1, 2, 0.1)", math.isclose, 1, 2, 0.1)
    coba("isclose(1)", math.isclose, 1)
    coba('isclose("1", 1)', math.isclose, "1", 1)


def main():
    """Alur utama program."""
    percobaan_fabs()
    percobaan_fmod()
    percobaan_fsum()
    percobaan_faktorial()
    percobaan_gcd()
    percobaan_khusus()
    percobaan_isclose()


if __name__ == "__main__":
    main()
