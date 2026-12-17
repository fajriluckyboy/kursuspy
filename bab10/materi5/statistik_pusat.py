#!/usr/bin/env python3
"""Modul statistics, bagian A: ukuran pemusatan data.

Isi: mean, fmean, median (low dan high), mode, multimode, rata-rata
tertimbang, geometric_mean, dan harmonic_mean.

Tema: kedalaman dan magnitudo gempa BMKG (kebumian), kurs JISDOR
(valuta), indeks saham (pasar modal), gaji dan paket tender (ekonomi).

Sumber dan label data (diakses 14-15 Des 2026):
- Gempa: daftar M 5,0+ BMKG 8-12 Des 2026 (bmkg.go.id), parameter awal.
  Kedalaman dalam kilometer (km).
- Kurs JISDOR (Bank Indonesia): 30 Nov - 11 Des 2026, Rp per USD.
- IHSG: 17 Sep 2026 6.462,43; sekitar 14 Okt 2026 5.943 (PERKIRAAN);
  6 Nov 2026 5.050,42; 11 Des 2026 5.194,49 (penutupan, dimuat Bisnis,
  Okezone, CNBC Indonesia). Selang waktu antar titik TIDAK sama; dipakai
  hanya sebagai latihan hitungan.
- Gaji pegawai (juta rupiah per bulan), nilai paket tender (juta
  rupiah), harga beras dan volume di tiga pasar, dan kecepatan
  perjalanan: data contoh rekaan.
"""

import math
import statistics
from decimal import Decimal
from fractions import Fraction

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

# IHSG pada empat tanggal (selang tidak sama; sebagian perkiraan)
IHSG = [6462.43, 5943.0, 5050.42, 5194.49]

# Gaji sebulan di satu kantor (juta rupiah), data rekaan
GAJI = [6, 7, 7, 8, 8, 9, 9, 10, 12, 150]

# Nilai paket tender (juta rupiah), data rekaan
NILAI_PAKET = [450, 1200, 85, 3200, 450, 780, 1200, 95, 450]


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (
        statistics.StatisticsError,
        TypeError,
        ValueError,
        OverflowError,
        ZeroDivisionError,
    ) as e:
        print(f"{label:34} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:34} -> {hasil!r}")


def percobaan_mean():
    """Percobaan 1: mean dan fmean."""
    print("== Percobaan 1: mean dan fmean ==")
    print("mean([1, 2, 3, 4])   :", statistics.mean([1, 2, 3, 4]))
    print("mean([1, 2, 3])      :", statistics.mean([1, 2, 3]))
    print("jenis mean([1,2,3])  :", type(statistics.mean([1, 2, 3])).__name__)
    print("mean([1, 2, 4])      :", statistics.mean([1, 2, 4]))
    print("mean([1.5, 2.5])     :", statistics.mean([1.5, 2.5]))
    print("mean(Fraction)       :", statistics.mean([Fraction(1, 3), Fraction(2, 3)]))
    print("mean(Decimal)        :", statistics.mean([Decimal("0.1"), Decimal("0.2")]))
    print("fmean([1, 2, 3])     :", statistics.fmean([1, 2, 3]))
    print("jenis fmean          :", type(statistics.fmean([1, 2, 3])).__name__)
    print("sum / len            :", sum([1, 2, 3, 4]) / 4)
    print("-- tuple, range, dan generator --")
    print("mean(tuple)          :", statistics.mean((4, 8, 12)))
    print("mean(range(1, 11))   :", statistics.mean(range(1, 11)))
    print("fmean(generator)     :", statistics.fmean(x * 2 for x in range(1, 4)))
    print("-- angka sangat besar --")
    besar = [1e308, 1e308]
    print("sum / len            :", sum(besar) / len(besar))
    print("mean                 :", statistics.mean(besar))
    print("-- data kurs JISDOR (Rp per USD) --")
    print("mean(KURS)           :", statistics.mean(KURS))
    print("fmean(KURS)          :", statistics.fmean(KURS))
    print("sum / len            :", sum(KURS) / len(KURS))
    print("-- nan dan inf --")
    print("mean dengan nan      :", statistics.mean([1.0, math.nan]))
    print("mean dengan inf      :", statistics.mean([1.0, math.inf]))
    print("mean inf dan -inf    :", statistics.mean([math.inf, -math.inf]))
    coba("mean([])", statistics.mean, [])
    coba("fmean([])", statistics.fmean, [])
    coba("mean(5)", statistics.mean, 5)
    coba("mean(['a', 'b'])", statistics.mean, ["a", "b"])
    coba("fmean(['a'])", statistics.fmean, ["a"])
    coba("mean([1, 'a'])", statistics.mean, [1, "a"])
    coba("mean([1, 2], [3])", statistics.mean, [1, 2], [3])
    coba("mean()", statistics.mean)
    print(
        "StatisticsError turunan ValueError:",
        issubclass(statistics.StatisticsError, ValueError),
    )


def percobaan_median():
    """Percobaan 2: median, median_low, median_high."""
    print("== Percobaan 2: median ==")
    print("median([3, 1, 2])    :", statistics.median([3, 1, 2]))
    print("median([4, 1, 3, 2]) :", statistics.median([4, 1, 3, 2]))
    print("median([1, 3, 5, 7]) :", statistics.median([1, 3, 5, 7]))
    print("median_low           :", statistics.median_low([1, 3, 5, 7]))
    print("median_high          :", statistics.median_high([1, 3, 5, 7]))
    print("median ganjil, low   :", statistics.median_low([5, 1, 3]))
    print("median ganjil, high  :", statistics.median_high([5, 1, 3]))
    print("median([1, 2])       :", statistics.median([1, 2]))
    print("median([5])          :", statistics.median([5]))
    print("jenis median([1, 3]) :", type(statistics.median([1, 3])).__name__)
    print("jenis median([1,2,3]):", type(statistics.median([1, 2, 3])).__name__)
    data = [9, 1, 7, 3, 5]
    print("data asli sebelum    :", data)
    print("median(data)         :", statistics.median(data))
    print("data asli sesudah    :", data)
    print("sorted(data)         :", sorted(data))
    print("-- teks: urut abjad --")
    kata = ["jeruk", "apel", "mangga", "anggur", "pisang", "nanas"]
    print("median_low(teks)     :", statistics.median_low(kata))
    print("median_high(teks)    :", statistics.median_high(kata))
    coba("median(teks genap)", statistics.median, kata)
    coba("median(teks ganjil)", statistics.median, kata[:5])
    coba("median([])", statistics.median, [])
    coba("median_low([])", statistics.median_low, [])
    coba("median([1, 'a', 3])", statistics.median, [1, "a", 3])
    coba("median(5)", statistics.median, 5)
    coba("median([nan, 1, 2])", statistics.median, [math.nan, 1.0, 2.0])


def percobaan_mode():
    """Percobaan 3: mode dan multimode."""
    print("== Percobaan 3: mode dan multimode ==")
    print("mode([1, 2, 2, 3])   :", statistics.mode([1, 2, 2, 3]))
    print(
        "mode teks            :", statistics.mode(["merah", "biru", "merah", "hijau"])
    )
    print("mode seri            :", statistics.mode([1, 1, 2, 2, 3]))
    print("mode seri (urutan)   :", statistics.mode([2, 2, 1, 1, 3]))
    print("multimode seri       :", statistics.multimode([1, 1, 2, 2, 3]))
    print("multimode satu       :", statistics.multimode([1, 2, 2, 3]))
    print("multimode semua beda :", statistics.multimode([1, 2, 3]))
    print("multimode teks       :", statistics.multimode("anggaran"))
    print("multimode([])        :", statistics.multimode([]))
    print("mode float           :", statistics.mode([5.3, 5.4, 5.3]))
    print("-- mode pada data gempa --")
    magnitudo = [g[2] for g in GEMPA]
    kedalaman = [g[3] for g in GEMPA]
    print("magnitudo            :", magnitudo)
    print("mode magnitudo       :", statistics.mode(magnitudo))
    print("multimode magnitudo  :", statistics.multimode(magnitudo))
    print("kedalaman            :", kedalaman)
    print("mode kedalaman       :", statistics.mode(kedalaman))
    print("-- mode pada kurs --")
    print("mode(KURS)           :", statistics.mode(KURS))
    print("multimode(KURS)      :", statistics.multimode(KURS))
    print("-- mode pada nilai paket tender (rekaan) --")
    print("mode                 :", statistics.mode(NILAI_PAKET))
    print("multimode            :", statistics.multimode(NILAI_PAKET))
    coba("mode([])", statistics.mode, [])
    coba("mode(5)", statistics.mode, 5)
    coba("mode([[1], [1]])", statistics.mode, [[1], [1]])
    coba("multimode([[1], [1]])", statistics.multimode, [[1], [1]])


def percobaan_pencilan():
    """Percobaan 4: rata-rata, median, dan mode pada data pencilan."""
    print("== Percobaan 4: pencilan ==")
    kumpulan = (
        ("kedalaman gempa (km)", [g[3] for g in GEMPA]),
        ("gaji sebulan (juta Rp, rekaan)", GAJI),
        ("nilai paket (juta Rp, rekaan)", NILAI_PAKET),
        ("kurs JISDOR (Rp per USD)", KURS),
    )
    for nama, data in kumpulan:
        print(f"-- {nama} --")
        print("data terurut         :", sorted(data))
        print("mean                 :", round(statistics.mean(data), 2))
        print("median               :", statistics.median(data))
        print("mode                 :", statistics.mode(data))
        print("terkecil, terbesar   :", min(data), max(data))
    print("-- gaji tanpa gaji terbesar --")
    tanpa = sorted(GAJI)[:-1]
    print("mean                 :", round(statistics.mean(tanpa), 2))
    print("median               :", statistics.median(tanpa))
    print("-- gaji dengan satu pencilan, hanya mean berubah? --")
    for terbesar in (12, 150, 1500):
        data = GAJI[:-1] + [terbesar]
        print(
            f"gaji terbesar {terbesar:5}: "
            f"mean {statistics.mean(data):8.2f} | "
            f"median {statistics.median(data)}"
        )


def percobaan_magnitudo():
    """Percobaan 5: rata-rata magnitudo lawan rata-rata energi."""
    print("== Percobaan 5: magnitudo dan energi ==")
    magnitudo = [g[2] for g in GEMPA]
    print("magnitudo            :", magnitudo)
    print("mean magnitudo       :", round(statistics.mean(magnitudo), 3))
    print("median magnitudo     :", statistics.median(magnitudo))
    energi = [10 ** (1.5 * m) for m in magnitudo]
    rata_energi = statistics.fmean(energi)
    m_dari_energi = math.log10(rata_energi) / 1.5
    print("rata-rata energi relatif :", f"{rata_energi:.4e}")
    print("magnitudo dari rata-rata energi :", round(m_dari_energi, 3))
    print(
        "selisih dengan mean magnitudo   :",
        round(m_dari_energi - statistics.mean(magnitudo), 4),
    )
    print("Catatan: magnitudo logaritmik; rata-rata energi dan rata-rata")
    print("magnitudo tidak sama. Energi hanya perkiraan relatif.")


def percobaan_lain():
    """Percobaan 6: tertimbang, geometrik, dan harmonik."""
    print("== Percobaan 6: tertimbang, geometrik, harmonik ==")
    print("-- fmean dengan bobot: harga beras (rekaan) --")
    harga = [13500, 14200, 15000]  # Rp per kg di tiga pasar
    volume = [800, 150, 50]  # kg yang terjual
    print("mean biasa           :", round(statistics.fmean(harga), 2))
    print("tertimbang volume    :", round(statistics.fmean(harga, weights=volume), 2))
    manual = sum(h * v for h, v in zip(harga, volume)) / sum(volume)
    print("hitungan manual      :", round(manual, 2))
    coba("bobot kurang", statistics.fmean, harga, weights=[1, 2])
    coba("bobot nol semua", statistics.fmean, harga, weights=[0, 0, 0])
    coba("bobot negatif", statistics.fmean, harga, weights=[1, -1, 1])
    print("-- geometric_mean: faktor pertumbuhan IHSG --")
    faktor = [IHSG[i + 1] / IHSG[i] for i in range(len(IHSG) - 1)]
    print("IHSG                 :", IHSG)
    print("faktor               :", [round(f, 4) for f in faktor])
    geometrik = statistics.geometric_mean(faktor)
    aritmetik = statistics.fmean(faktor)
    print("geometric_mean       :", round(geometrik, 6))
    print("mean aritmetika      :", round(aritmetik, 6))
    print("geometrik ** 3       :", round(geometrik**3, 6))
    print("aritmetik ** 3       :", round(aritmetik**3, 6))
    print("faktor sebenarnya    :", round(IHSG[-1] / IHSG[0], 6))
    print("-- geometric_mean: kasus khusus --")
    print("geometric_mean([2, 8]):", statistics.geometric_mean([2, 8]))
    print("geometric_mean([4])  :", statistics.geometric_mean([4]))
    coba("geometric_mean([0, 4])", statistics.geometric_mean, [0, 4])
    coba("geometric_mean([-1, 4])", statistics.geometric_mean, [-1, 4])
    coba("geometric_mean([])", statistics.geometric_mean, [])
    print("-- harmonic_mean: kecepatan pulang pergi (rekaan) --")
    print("mean 60 dan 40       :", statistics.mean([60, 40]))
    print("harmonic_mean        :", statistics.harmonic_mean([60, 40]))
    jarak = 120  # km, satu arah
    waktu = jarak / 60 + jarak / 40  # jam
    print("hitungan langsung    :", 2 * jarak / waktu)
    print("-- harmonic_mean: beli dolar dengan rupiah tetap --")
    print("mean(KURS)           :", round(statistics.mean(KURS), 3))
    print("harmonic_mean(KURS)  :", round(statistics.harmonic_mean(KURS), 3))
    rupiah = 1_000_000
    dolar = sum(rupiah / k for k in KURS)
    print("kurs efektif         :", round(rupiah * len(KURS) / dolar, 3))
    print("harmonic dengan nol  :", statistics.harmonic_mean([0, 5]))
    coba("harmonic_mean([-1, 5])", statistics.harmonic_mean, [-1, 5])
    coba("harmonic_mean([])", statistics.harmonic_mean, [])


def main():
    """Alur utama program."""
    percobaan_mean()
    percobaan_median()
    percobaan_mode()
    percobaan_pencilan()
    percobaan_magnitudo()
    percobaan_lain()


if __name__ == "__main__":
    main()
