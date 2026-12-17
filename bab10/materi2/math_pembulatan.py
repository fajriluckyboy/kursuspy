#!/usr/bin/env python3
"""Modul math, bagian A: konstanta serta ceil, floor, trunc, dan modf.

Tema: keliling Bumi (geodesi), kebutuhan truk dan krat (logistik),
dan periode komet Halley (astronomi).

Sumber dan label data:
- Jari-jari ekuator Bumi 6.378.137 meter: nilai tepat menurut
  definisi sistem geodesi WGS84 (standar konsensus).
- Tahun Julian astronomi: tepat 365,25 hari (standar konsensus).
- Panen, kapasitas truk, dan jumlah botol: data contoh rekaan.
- Periode komet Halley: sekitar 75,3 tahun, PERKIRAAN dari data
  yang dikumpulkan 8 November 2026. Periode sebenarnya bervariasi
  kira-kira antara 74 dan 79 tahun.
"""

import math
from decimal import Decimal
from fractions import Fraction

# Jari-jari ekuator Bumi dalam kilometer (km): 6.378.137 m (WGS84).
JARI_JARI_EKUATOR_KM = 6378.137
# Tahun Julian astronomi: 365,25 hari per tahun.
HARI_PER_TAHUN = 365.25


class Ketinggian:
    """Ketinggian relatif muka laut dalam meter (m).

    Nilai negatif berarti di bawah muka laut. Kelas ini menulis
    metode khusus agar bisa dipakai oleh math.floor, ceil, dan trunc.
    """

    def __init__(self, meter):
        self.meter = meter

    def __floor__(self):
        """Dipanggil oleh math.floor()."""
        return math.floor(self.meter)

    def __ceil__(self):
        """Dipanggil oleh math.ceil()."""
        return math.ceil(self.meter)

    def __trunc__(self):
        """Dipanggil oleh math.trunc()."""
        return math.trunc(self.meter)


def truk_dibutuhkan(panen_ton, kapasitas_ton):
    """Hitung truk agar seluruh panen terangkut (bulat ke atas)."""
    return math.ceil(panen_ton / kapasitas_ton)


def truk_penuh(panen_ton, kapasitas_ton):
    """Hitung truk yang berangkat penuh (bulat ke bawah)."""
    return math.floor(panen_ton / kapasitas_ton)


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, OverflowError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_konstanta():
    """Percobaan 1: pi, e, inf, nan, dan keliling ekuator Bumi."""
    print("== Percobaan 1: konstanta ==")
    print("math.pi              :", math.pi)
    print("math.e               :", math.e)
    print("jenis math.pi        :", type(math.pi).__name__)
    keliling_km = 2 * math.pi * JARI_JARI_EKUATOR_KM
    print(f"keliling ekuator     : {keliling_km:,.3f} km")
    print("math.inf             :", math.inf)
    print("-math.inf            :", -math.inf)
    print("math.nan             :", math.nan)
    print("inf == float('inf')  :", math.inf == float("inf"))
    print("nan == nan           :", math.nan == math.nan)


def percobaan_perbandingan():
    """Percobaan 2: lima cara mengurangi pecahan."""
    print("== Percobaan 2: lima cara mengurangi pecahan ==")
    print("    x | int | round | floor | ceil | trunc")
    for x in (2.0, 2.1, 2.5, 2.9, -2.1, -2.5, -2.9):
        print(
            f"{x:5} | {int(x):3} | {round(x):5} | {math.floor(x):5} | "
            f"{math.ceil(x):4} | {math.trunc(x):5}"
        )
    print("jenis floor(2.1)     :", type(math.floor(2.1)).__name__)
    print("jenis ceil(2.1)      :", type(math.ceil(2.1)).__name__)
    print("-- cara tidak baku untuk membulatkan ke atas --")
    print("math.ceil(4.0)       :", math.ceil(4.0))
    print("int(4.0) + 1         :", int(4.0) + 1)
    print("-- cara tidak baku untuk membulatkan ke bawah --")
    print("math.floor(7.8)      :", math.floor(7.8))
    print("7.8 // 1             :", 7.8 // 1)


def percobaan_logistik():
    """Percobaan 3: kebutuhan truk dan krat (besaran diskret)."""
    print("== Percobaan 3: logistik ==")
    panen_ton = 7.8
    kapasitas_ton = 2.0
    print("panen / kapasitas    :", panen_ton / kapasitas_ton)
    print("truk dibutuhkan      :", truk_dibutuhkan(panen_ton, kapasitas_ton), "truk")
    print("truk berangkat penuh :", truk_penuh(panen_ton, kapasitas_ton), "truk")
    sisa_ton = panen_ton - truk_penuh(panen_ton, kapasitas_ton) * kapasitas_ton
    print(f"sisa muatan          : {sisa_ton:.1f} ton")
    botol = 1000
    per_krat = 24
    print("botol / per krat     :", botol / per_krat)
    print("krat dibutuhkan      :", math.ceil(botol / per_krat), "krat")
    print("krat penuh           :", math.floor(botol / per_krat), "krat")
    print("sisa botol           :", botol % per_krat, "botol")


def percobaan_modf():
    """Percobaan 4: modf memisahkan bagian pecahan dan bagian bulat."""
    print("== Percobaan 4: modf dan periode Halley ==")
    for x in (3.75, -3.75, 5.0, 0.5):
        pecahan, bulat = math.modf(x)
        print(f"modf({x!r:5}) = ({pecahan!r}, {bulat!r})")
    hasil = math.modf(3.75)
    print("jenis hasil modf     :", type(hasil).__name__)
    print("jenis tiap isinya    :", type(hasil[0]).__name__, type(hasil[1]).__name__)
    print("trunc(3.75), jenisnya:", math.trunc(3.75), type(math.trunc(3.75)).__name__)
    periode_tahun = 75.3
    pecahan, bulat = math.modf(periode_tahun)
    sisa_hari = pecahan * HARI_PER_TAHUN
    print(f"periode Halley       : {periode_tahun} tahun (perkiraan)")
    print(f"                     = {int(bulat)} tahun lebih " f"{sisa_hari:.0f} hari")
    print(f"periode dalam hari   : {periode_tahun * HARI_PER_TAHUN:,.0f} hari")


def percobaan_jenis_lain():
    """Percobaan 5: Decimal, Fraction, kelas buatan, dan error."""
    print("== Percobaan 5: jenis lain dan error ==")
    coba('ceil(Decimal("2.1"))', math.ceil, Decimal("2.1"))
    coba("floor(Fraction(-7, 2))", math.floor, Fraction(-7, 2))
    coba("ceil(Fraction(-7, 2))", math.ceil, Fraction(-7, 2))
    coba("trunc(Fraction(-7, 2))", math.trunc, Fraction(-7, 2))
    coba("floor(True)", math.floor, True)
    tinggi = Ketinggian(-3.7)
    coba("floor(Ketinggian(-3.7))", math.floor, tinggi)
    coba("ceil(Ketinggian(-3.7))", math.ceil, tinggi)
    coba("trunc(Ketinggian(-3.7))", math.trunc, tinggi)
    coba("floor(inf)", math.floor, math.inf)
    coba("ceil(nan)", math.ceil, math.nan)
    coba('floor("2.5")', math.floor, "2.5")
    coba("floor(None)", math.floor, None)
    coba("ceil()", math.ceil)
    coba("modf(inf)", math.modf, math.inf)
    coba("modf(nan)", math.modf, math.nan)
    coba('modf("3.5")', math.modf, "3.5")


def main():
    """Alur utama program."""
    percobaan_konstanta()
    percobaan_perbandingan()
    percobaan_logistik()
    percobaan_modf()
    percobaan_jenis_lain()


if __name__ == "__main__":
    main()
