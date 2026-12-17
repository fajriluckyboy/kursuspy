#!/usr/bin/env python3
"""Modul statistics, bagian B: ukuran sebaran data.

Isi: variance, pvariance, stdev, pstdev, quantiles, rentang,
rentang antarkuartil (IQR), batas pencilan Tukey, galat baku lewat
bootstrap, dan pengenalan NormalDist.

Tema: kurs JISDOR (valuta), kedalaman gempa BMKG (kebumian), suhu dua
kota (cuaca), serta gaji dan paket tender (ekonomi).

Sumber dan label data (diakses 14-15 Des 2026):
- Kurs JISDOR (Bank Indonesia): 30 Nov - 11 Des 2026, Rp per USD.
- Gempa: daftar M 5,0+ BMKG 8-12 Des 2026 (bmkg.go.id), parameter awal;
  kedalaman dalam kilometer (km).
- Suhu harian dua kota (derajat Celsius), gaji pegawai (juta rupiah per
  bulan), dan nilai paket tender (juta rupiah): data contoh rekaan.
"""

import math
import random
import statistics

# (waktu, wilayah, magnitudo, kedalaman km)
GEMPA = (
    ("8 Des 08.03", "Pulau Panjang, NTB", 5.3, 10),
    ("8 Des 12.56", "Maluku Barat Daya", 5.4, 150),
    ("9 Des 16.54", "Laut Banda, Maluku", 5.2, 111),
    ("10 Des 01.01", "Pacitan, Jatim", 5.3, 10),
    ("12 Des 18.20", "Kep. Talaud, Sulut", 5.4, 10),
)

# JISDOR (Rp per USD), 30 Nov - 11 Des 2026
KURS = [18392, 18392, 18403, 18431, 18417, 18404, 18380, 18391, 18387, 18423]

# Suhu harian dua kota selama 10 hari (derajat Celsius), data rekaan
SUHU_PESISIR = [29.5, 30.0, 30.5, 29.0, 30.0, 31.0, 29.5, 30.0, 30.5, 30.0]
SUHU_PEDALAMAN = [24.0, 36.0, 26.5, 35.0, 25.0, 34.5, 27.0, 33.5, 29.0, 29.5]

# Gaji sebulan di satu kantor (juta rupiah), data rekaan
GAJI = [6, 7, 7, 8, 8, 9, 9, 10, 12, 150]

# Nilai paket tender (juta rupiah), data rekaan
NILAI_PAKET = [450, 1200, 85, 3200, 450, 780, 1200, 95, 450]


def rentang(data):
    """Selisih nilai terbesar dan terkecil."""
    return max(data) - min(data)


def batas_tukey(data):
    """Batas bawah dan atas pencilan menurut aturan Tukey (1,5 x IQR)."""
    q1, _, q3 = statistics.quantiles(data, n=4)
    iqr = q3 - q1
    return q1 - 1.5 * iqr, q3 + 1.5 * iqr


def pencilan(data):
    """Kembalikan list nilai di luar batas Tukey."""
    bawah, atas = batas_tukey(data)
    return [x for x in data if x < bawah or x > atas]


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (statistics.StatisticsError, TypeError, ValueError, ZeroDivisionError) as e:
        print(f"{label:34} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:34} -> {hasil!r}")


def percobaan_variansi():
    """Percobaan 1: variansi dan simpangan baku."""
    print("== Percobaan 1: variansi dan simpangan baku ==")
    data = [2, 4, 4, 4, 5, 5, 7, 9]
    rata = statistics.mean(data)
    print("data                 :", data)
    print("mean                 :", rata)
    selisih = [x - rata for x in data]
    kuadrat = [d**2 for d in selisih]
    print("selisih dari mean    :", selisih)
    print("kuadrat selisih      :", kuadrat)
    print("jumlah kuadrat       :", sum(kuadrat))
    print("pvariance            :", statistics.pvariance(data))
    print("sum / n              :", sum(kuadrat) / len(data))
    print("variance             :", statistics.variance(data))
    print("sum / (n - 1)        :", sum(kuadrat) / (len(data) - 1))
    print("pstdev               :", statistics.pstdev(data))
    print("stdev                :", statistics.stdev(data))
    print("sqrt(pvariance)      :", math.sqrt(statistics.pvariance(data)))
    print("-- sampel kecil lawan besar --")
    for n in (2, 5, 50, 5000):
        sampel = [data[i % len(data)] for i in range(n)]
        print(
            f"n = {n:4} | variance {statistics.variance(sampel):8.4f} | "
            f"pvariance {statistics.pvariance(sampel):8.4f}"
        )
    print("-- data seragam dan satuan --")
    print("stdev([5, 5, 5])     :", statistics.stdev([5, 5, 5]))
    print("pstdev([7])          :", statistics.pstdev([7]))
    print("-- mu dan xbar diberikan --")
    print("pvariance(mu=5)      :", statistics.pvariance(data, mu=5))
    print("variance(xbar=5)     :", statistics.variance(data, xbar=5))
    print("-- kurs JISDOR --")
    print("mean (Rp per USD)    :", statistics.mean(KURS))
    print("stdev (Rp per USD)   :", round(statistics.stdev(KURS), 3))
    print("pstdev (Rp per USD)  :", round(statistics.pstdev(KURS), 3))
    print("variance (Rp^2)      :", round(statistics.variance(KURS), 3))
    coba("variance([1])", statistics.variance, [1])
    coba("variance([])", statistics.variance, [])
    coba("stdev([1])", statistics.stdev, [1])
    coba("pvariance([])", statistics.pvariance, [])
    coba("pstdev([])", statistics.pstdev, [])
    coba("stdev(['a', 'b'])", statistics.stdev, ["a", "b"])
    coba("stdev(5)", statistics.stdev, 5)


def percobaan_sebaran():
    """Percobaan 2: rata-rata sama, sebaran berbeda."""
    print("== Percobaan 2: dua kota (suhu rekaan) ==")
    kota = (("pesisir", SUHU_PESISIR), ("pedalaman", SUHU_PEDALAMAN))
    for nama, data in kota:
        print(f"-- {nama} --")
        print("data (derajat C)     :", data)
        print("mean                 :", round(statistics.mean(data), 2))
        print("median               :", statistics.median(data))
        print("terkecil, terbesar   :", min(data), max(data))
        print("rentang              :", rentang(data))
        print("stdev                :", round(statistics.stdev(data), 3))
        print("variance (derajat^2) :", round(statistics.variance(data), 3))
    print("-- koefisien variasi: stdev / mean --")
    perbandingan = (
        ("suhu pesisir", SUHU_PESISIR),
        ("suhu pedalaman", SUHU_PEDALAMAN),
        ("kurs JISDOR", KURS),
        ("gaji (rekaan)", GAJI),
        ("nilai paket (rekaan)", NILAI_PAKET),
    )
    for nama, data in perbandingan:
        kv = statistics.stdev(data) / statistics.mean(data)
        print(f"{nama:22}: {kv * 100:7.2f} persen")


def percobaan_kuartil():
    """Percobaan 3: quantiles, kuartil, dan persentil."""
    print("== Percobaan 3: quantiles ==")
    data = list(range(1, 10))
    print("data                 :", data)
    print("quantiles (bawaan)   :", statistics.quantiles(data))
    print("n=4 exclusive        :", statistics.quantiles(data, n=4, method="exclusive"))
    print("n=4 inclusive        :", statistics.quantiles(data, n=4, method="inclusive"))
    print("n=2 (median)         :", statistics.quantiles(data, n=2))
    print("median               :", statistics.median(data))
    print("n=1                  :", statistics.quantiles(data, n=1))
    print("n=10 (desil)         :", statistics.quantiles(data, n=10))
    print("banyak titik n=4     :", len(statistics.quantiles(data, n=4)))
    print("banyak titik n=100   :", len(statistics.quantiles(data, n=100)))
    print("-- data tidak terurut --")
    acak = [9, 1, 7, 3, 5, 2, 8, 4, 6]
    print(
        "sama dengan terurut  :",
        statistics.quantiles(acak) == statistics.quantiles(data),
    )
    print("-- IQR dan batas pencilan (aturan Tukey) --")
    kumpulan = (
        ("kurs JISDOR", KURS),
        ("kedalaman gempa (km)", [g[3] for g in GEMPA]),
        ("gaji (rekaan)", GAJI),
        ("nilai paket (rekaan)", NILAI_PAKET),
    )
    for nama, isi in kumpulan:
        q1, q2, q3 = statistics.quantiles(isi, n=4)
        bawah, atas = batas_tukey(isi)
        print(f"-- {nama} --")
        print("Q1, Q2, Q3           :", q1, q2, q3)
        print("IQR                  :", q3 - q1)
        print("batas bawah, atas    :", round(bawah, 2), round(atas, 2))
        print("pencilan             :", pencilan(isi))
    print("-- persentil 90 gaji (rekaan) --")
    persen = statistics.quantiles(GAJI, n=100, method="inclusive")
    print("persentil ke-90      :", round(persen[89], 2))
    coba("quantiles([1])", statistics.quantiles, [1])
    coba("quantiles([])", statistics.quantiles, [])
    coba("quantiles(n=0)", statistics.quantiles, data, n=0)
    coba("quantiles(n=-2)", statistics.quantiles, data, n=-2)
    coba("quantiles(n=2.5)", statistics.quantiles, data, n=2.5)
    coba("quantiles(method='x')", statistics.quantiles, data, method="x")
    coba("quantiles(['a', 'b'])", statistics.quantiles, ["a", "b"])
    coba("quantiles(5)", statistics.quantiles, 5)


def percobaan_galat_baku():
    """Percobaan 4: galat baku rata-rata dan bootstrap."""
    print("== Percobaan 4: galat baku ==")
    n = len(KURS)
    sd = statistics.stdev(KURS)
    galat = sd / math.sqrt(n)
    print("n                    :", n)
    print("stdev                :", round(sd, 3))
    print("galat baku (sd/sqrt n):", round(galat, 3))
    random.seed(11)
    rata = [statistics.fmean(random.choices(KURS, k=n)) for _ in range(5000)]
    print("stdev dari 5000 rata-rata bootstrap:", round(statistics.stdev(rata), 3))
    print("mean dari rata-rata bootstrap      :", round(statistics.fmean(rata), 3))
    print("-- makin banyak data, makin kecil galat --")
    for banyak in (10, 100, 1000, 10000):
        print(f"n = {banyak:5} | sd/sqrt(n) = " f"{sd / math.sqrt(banyak):8.3f}")


def percobaan_normal():
    """Percobaan 5: pengenalan NormalDist."""
    print("== Percobaan 5: NormalDist ==")
    baku = statistics.NormalDist()
    print("NormalDist()         :", baku)
    print("mean, stdev          :", baku.mean, baku.stdev)
    print("cdf(0)               :", baku.cdf(0))
    print("cdf(1) - cdf(-1)     :", round(baku.cdf(1) - baku.cdf(-1), 4))
    print("cdf(2) - cdf(-2)     :", round(baku.cdf(2) - baku.cdf(-2), 4))
    print("cdf(3) - cdf(-3)     :", round(baku.cdf(3) - baku.cdf(-3), 4))
    print("inv_cdf(0.975)       :", round(baku.inv_cdf(0.975), 4))
    print("inv_cdf(0.5)         :", baku.inv_cdf(0.5))
    print("pdf(0)               :", round(baku.pdf(0), 5))
    print("-- dari data kurs --")
    dist = statistics.NormalDist.from_samples(KURS)
    print("from_samples         :", dist)
    print("mean                 :", dist.mean)
    print("stdev                :", round(dist.stdev, 3))
    for x in (18380, 18402, 18431, 18500):
        print(f"zscore({x})       : {dist.zscore(x):7.3f}")
    print("cdf(18431)           :", round(dist.cdf(18431), 4))
    print(
        "batas 95 persen      :",
        round(dist.inv_cdf(0.025), 2),
        round(dist.inv_cdf(0.975), 2),
    )
    print("-- z-score pencilan gaji (rekaan) --")
    dist_gaji = statistics.NormalDist.from_samples(GAJI)
    print("zscore(150)          :", round(dist_gaji.zscore(150), 3))
    print("zscore(8)            :", round(dist_gaji.zscore(8), 3))
    print("-- NormalDist mudah dikalikan --")
    print("dist * 2             :", dist * 2)
    print("dist + 100           :", dist + 100)
    coba("NormalDist(0, -1)", statistics.NormalDist, 0, -1)
    coba("inv_cdf(0)", baku.inv_cdf, 0)
    coba("inv_cdf(1)", baku.inv_cdf, 1)
    coba("from_samples([1])", statistics.NormalDist.from_samples, [1])
    coba("NormalDist(0, 0).zscore(1)", statistics.NormalDist(0, 0).zscore, 1)


def main():
    """Alur utama program."""
    percobaan_variansi()
    percobaan_sebaran()
    percobaan_kuartil()
    percobaan_galat_baku()
    percobaan_normal()


if __name__ == "__main__":
    main()
