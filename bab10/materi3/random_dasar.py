#!/usr/bin/env python3
"""Modul random, bagian A: seed, random, randint, dan randrange.

Tema: dadu dan koin (peluang), taksiran pi (matematika), dan kala ulang
gempa (kebumian).

Sumber dan label data:
- Peluang koin 0,5 dan dadu 1/6: nilai teoretis baku.
- Kala ulang gempa 50 tahun: angka contoh untuk konsep, bukan data nyata.
- Jumlah percobaan dan seed: pilihan bebas; data contoh rekaan.
"""

import math
import random


def lempar_dadu(jumlah):
    """Lempar dadu enam sisi sebanyak jumlah kali; kembalikan dict."""
    hasil = {sisi: 0 for sisi in range(1, 7)}
    for _ in range(jumlah):
        hasil[random.randint(1, 6)] += 1
    return hasil


def lempar_koin(jumlah):
    """Lempar koin sebanyak jumlah kali; kembalikan banyak angka."""
    angka = 0
    for _ in range(jumlah):
        if random.random() < 0.5:
            angka += 1
    return angka


def taksir_pi(jumlah_titik):
    """Taksir pi dengan Monte Carlo: titik acak di persegi 1 x 1."""
    dalam = 0
    for _ in range(jumlah_titik):
        x = random.random()
        y = random.random()
        if x**2 + y**2 <= 1:
            dalam += 1
    return 4 * dalam / jumlah_titik


def simulasi_gempa(tahun, kala_ulang):
    """Cacah tahun yang mengalami gempa; peluang tahunan 1 / kala_ulang."""
    peluang = 1 / kala_ulang
    kejadian = 0
    for _ in range(tahun):
        if random.random() < peluang:
            kejadian += 1
    return kejadian


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_seed():
    """Percobaan 1: seed membuat deretan dapat diulang."""
    print("== Percobaan 1: seed ==")
    random.seed(42)
    pertama = [random.randint(1, 100) for _ in range(5)]
    random.seed(42)
    kedua = [random.randint(1, 100) for _ in range(5)]
    random.seed(2026)
    ketiga = [random.randint(1, 100) for _ in range(5)]
    print("seed 42 (pertama)    :", pertama)
    print("seed 42 (kedua)      :", kedua)
    print("seed 2026            :", ketiga)
    print("pertama == kedua     :", pertama == kedua)
    print("pertama == ketiga    :", pertama == ketiga)
    random.seed("kursuspy")
    a = random.random()
    random.seed("kursuspy")
    b = random.random()
    print("seed teks sama       :", a == b)
    print("jenis random()       :", type(a).__name__)


def percobaan_random():
    """Percobaan 2: random() dan rentang buatan sendiri."""
    print("== Percobaan 2: random() ==")
    random.seed(1)
    nilai = [random.random() for _ in range(1000)]
    print("terkecil             :", min(nilai))
    print("terbesar             :", max(nilai))
    print("semua di [0, 1)      :", all(0 <= x < 1 for x in nilai))
    print("rata-rata            :", sum(nilai) / len(nilai))
    # float acak suhu 20,0 sampai 30,0 derajat Celsius (rekaan)
    suhu = [20 + random.random() * (30 - 20) for _ in range(1000)]
    print("suhu terkecil (C)    :", min(suhu))
    print("suhu terbesar (C)    :", max(suhu))
    # kejadian berpeluang 0,3
    cocok = sum(1 for _ in range(10000) if random.random() < 0.3)
    print("kejadian p = 0,3 dari 10000:", cocok)


def percobaan_randint():
    """Percobaan 3: randint lawan randrange."""
    print("== Percobaan 3: randint lawan randrange ==")
    random.seed(7)
    randint_hasil = {random.randint(1, 6) for _ in range(2000)}
    randrange_hasil = {random.randrange(1, 6) for _ in range(2000)}
    randrange_tujuh = {random.randrange(1, 7) for _ in range(2000)}
    print("randint(1, 6)        :", sorted(randint_hasil))
    print("randrange(1, 6)      :", sorted(randrange_hasil))
    print("randrange(1, 7)      :", sorted(randrange_tujuh))
    genap = {random.randrange(0, 21, 2) for _ in range(2000)}
    print("randrange(0, 21, 2)  :", sorted(genap))
    lima = {random.randrange(5, 31, 5) for _ in range(2000)}
    print("randrange(5, 31, 5)  :", sorted(lima))
    sepuluh = {random.randrange(10) for _ in range(2000)}
    print("randrange(10)        :", sorted(sepuluh))
    print("jenis randint        :", type(random.randint(1, 6)).__name__)
    print("jenis randrange      :", type(random.randrange(5)).__name__)
    random.seed(3)
    a = random.randint(10, 20)
    random.seed(3)
    b = random.randrange(10, 21)
    print("randint(10,20) sama randrange(10,21):", a == b)


def percobaan_dadu():
    """Percobaan 4: dadu dan hukum bilangan besar."""
    print("== Percobaan 4: dadu ==")
    random.seed(11)
    for jumlah in (60, 6000, 600000):
        hasil = lempar_dadu(jumlah)
        print(f"-- {jumlah} lemparan --")
        for sisi, banyak in hasil.items():
            persen = banyak / jumlah * 100
            print(f"sisi {sisi}: {banyak:7} kali = {persen:6.2f} persen")
        print("peluang teoretis     :", f"{100 / 6:.2f} persen")


def percobaan_koin():
    """Percobaan 5: koin lawan peluang teoretis binomial."""
    print("== Percobaan 5: koin ==")
    random.seed(5)
    hasil = {}
    ulang = 100000
    for _ in range(ulang):
        angka = 0
        for _ in range(10):
            if random.random() < 0.5:
                angka += 1
        hasil[angka] = hasil.get(angka, 0) + 1
    print("10 lemparan, diulang", ulang, "kali")
    print("angka | simulasi | teori (binomial)")
    for k in range(11):
        simulasi = hasil.get(k, 0) / ulang
        teori = math.comb(10, k) * 0.5**10
        print(f"{k:5} | {simulasi:8.4f} | {teori:8.4f}")


def percobaan_pi():
    """Percobaan 6: taksiran pi Monte Carlo."""
    print("== Percobaan 6: Monte Carlo ==")
    random.seed(99)
    for titik in (100, 10000, 200000):
        taksiran = taksir_pi(titik)
        galat = abs(taksiran - math.pi)
        print(f"{titik:7} titik -> {taksiran:.5f} | " f"galat {galat:.5f}")
    print("pi sebenarnya        :", math.pi)


def percobaan_gempa():
    """Percobaan 7: kala ulang gempa 50 tahun (angka contoh)."""
    print("== Percobaan 7: kala ulang gempa ==")
    random.seed(8)
    kala_ulang = 50
    for tahun in (100, 1000, 100000):
        kejadian = simulasi_gempa(tahun, kala_ulang)
        print(
            f"{tahun:6} tahun -> {kejadian:5} gempa | "
            f"rata-rata tiap {tahun / kejadian:6.1f} tahun"
        )
    # peluang tidak ada gempa 50 tahun berturut-turut
    teori = (1 - 1 / kala_ulang) ** 50
    print("peluang 50 tahun tanpa gempa (teori):", f"{teori:.4f}")
    tanpa = 0
    percobaan = 20000
    for _ in range(percobaan):
        if simulasi_gempa(50, kala_ulang) == 0:
            tanpa += 1
    print("simulasi             :", f"{tanpa / percobaan:.4f}")


def percobaan_error():
    """Percobaan 8: masukan salah."""
    print("== Percobaan 8: error ==")
    coba("randint(5, 1)", random.randint, 5, 1)
    coba("randint(1, 6.5)", random.randint, 1, 6.5)
    coba("randint(1.0, 6)", random.randint, 1.0, 6)
    coba("randint(1)", random.randint, 1)
    coba("randrange(5, 5)", random.randrange, 5, 5)
    coba("randrange(0)", random.randrange, 0)
    coba("randrange(10, 0)", random.randrange, 10, 0)
    coba("randrange(0, 10, 0)", random.randrange, 0, 10, 0)
    coba("randrange(0, 10, -1)", random.randrange, 0, 10, -1)
    coba("randrange(2.5)", random.randrange, 2.5)
    coba('randint("1", 6)', random.randint, "1", 6)
    coba("random(5)", random.random, 5)
    coba("seed(None)", random.seed, None)
    coba("seed([1])", random.seed, [1])


def main():
    """Alur utama program."""
    percobaan_seed()
    percobaan_random()
    percobaan_randint()
    percobaan_dadu()
    percobaan_koin()
    percobaan_pi()
    percobaan_gempa()
    percobaan_error()


if __name__ == "__main__":
    main()
