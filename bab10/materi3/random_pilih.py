#!/usr/bin/env python3
"""Modul random, bagian B: choice, shuffle, sample, dan choices.

Tema: kartu remi (kombinatorika), genetika Mendel (biologi), pertumbuhan
bakteri (mikrobiologi), gempa bumi BMKG (kebumian), dan kurs JISDOR
(ekonomi).

Sumber dan label data (diakses 14 Des 2026):
- Hasil F2 dan F3 Mendel (1866): tabel Mendel di arXiv 1104.2975, panduan
  Pearson Genetics dan Biology, CK-12, genepi.qimr.edu.au. Warna biji
  6022 (satu situs menulis 6.024; dipilih 6022). Tinggi batang 787:277
  dari satu sumber (Pearson).
- Waktu generasi bakteri: PERKIRAAN, tergantung kondisi. Sumber: JoVE,
  Varsity Tutors, askmicrobiology.com, arXiv 2404.05356.
- Gempa: daftar M 5,0+ BMKG (bmkg.go.id), parameter awal; BMKG dapat
  memperbarui magnitudo dan kedalaman setelah analisis lanjutan.
- Kurs: JISDOR Bank Indonesia (bi.go.id), 30 Nov - 11 Des 2026.
- Kultur 1000 sel dengan 30 sel resistan, dek kartu, dan seed: data
  contoh rekaan.
"""

import random

# Hasil F2 Mendel: (sifat, dominan, jumlah dominan, resesif, jumlah resesif)
DATA_MENDEL = (
    ("bentuk biji", "bulat", 5474, "keriput", 1850),
    ("warna biji", "kuning", 6022, "hijau", 2001),
    ("warna bunga", "ungu", 705, "putih", 224),
    ("bentuk polong", "menggembung", 882, "menyempit", 299),
    ("warna polong", "hijau", 428, "kuning", 152),
    ("posisi bunga", "aksial", 651, "ujung", 207),
    ("tinggi batang", "tinggi", 787, "kerdil", 277),
)

# Waktu generasi dalam menit; perkiraan tengah dari kisaran sumber.
WAKTU_GENERASI_MENIT = {
    "Vibrio natriegens": 10,
    "Escherichia coli": 20,
    "Bacillus subtilis": 30,
    "Mycobacterium tuberculosis": 1080,
}

# Kultur contoh rekaan: 1000 sel, 30 sel pertama dianggap resistan.
POPULASI_KULTUR = 1000
BATAS_RESISTAN = 30
UKURAN_SAMPEL = 100

# Gempa BMKG 8-12 Des 2026: (waktu WIB, wilayah, magnitudo, kedalaman km)
GEMPA = (
    ("8 Des 08.03", "Pulau Panjang, NTB", 5.3, 10),
    ("8 Des 12.56", "Maluku Barat Daya", 5.4, 150),
    ("9 Des 16.54", "Laut Banda, Maluku", 5.2, 111),
    ("10 Des 01.01", "Pacitan, Jatim", 5.3, 10),
    ("12 Des 18.20", "Kep. Talaud, Sulut", 5.4, 10),
)

# JISDOR (Rp per USD)
JISDOR = (
    ("30 Nov", 18392),
    ("1 Des", 18392),
    ("2 Des", 18403),
    ("3 Des", 18431),
    ("4 Des", 18417),
    ("7 Des", 18404),
    ("8 Des", 18380),
    ("9 Des", 18391),
    ("10 Des", 18387),
    ("11 Des", 18423),
)


def hitung_frekuensi(daftar):
    """Hitung kemunculan tiap anggota daftar; kembalikan dict."""
    hasil = {}
    for item in daftar:
        hasil[item] = hasil.get(item, 0) + 1
    return hasil


def rata_rata(data):
    """Rata-rata aritmetika dari deretan bilangan."""
    return sum(data) / len(data)


def buat_dek():
    """Buat dek 52 kartu remi: nilai + jenis (S, H, D, C)."""
    nilai = ["A", "2", "3", "4", "5", "6", "7", "8", "9", "10", "J", "Q", "K"]
    return [n + jenis for jenis in "SHDC" for n in nilai]


def keturunan_f2():
    """Genotip satu keturunan F2 dari Rr x Rr: dua gamet digabung."""
    gamet = [random.choice("Rr"), random.choice("Rr")]
    return "".join(sorted(gamet))


def populasi_bakteri(awal, menit, waktu_generasi):
    """Jumlah sel setelah menit, model ideal (fase eksponensial)."""
    return awal * 2 ** (menit / waktu_generasi)


def jumlah_resistan(sampel):
    """Hitung sel resistan dalam sampel (nomor sel di bawah batas)."""
    return sum(1 for nomor in sampel if nomor < BATAS_RESISTAN)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, IndexError, KeyError) as e:
        print(f"{label:36} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:36} -> {hasil!r}")


def percobaan_choice():
    """Percobaan 1: choice pada berbagai urutan."""
    print("== Percobaan 1: choice ==")
    random.seed(21)
    warna = ["merah", "kuning", "hijau"]
    print("list                 :", random.choice(warna))
    print("tuple                :", random.choice(("a", "b", "c")))
    print("str                  :", random.choice("ACGT"))
    print("range                :", random.choice(range(10, 100, 10)))
    print("daftar satu anggota  :", random.choice(["x"]))
    hasil = [random.choice(warna) for _ in range(6000)]
    frekuensi = hitung_frekuensi(hasil)
    for nama in sorted(frekuensi):
        print(f"{nama:7}: {frekuensi[nama]:5} kali")
    random.seed(21)
    pertama = random.choice(warna)
    random.seed(21)
    kedua = random.choice(warna)
    print("seed sama, pilihan sama:", pertama == kedua)
    print("daftar asli tetap    :", warna)
    coba("choice([])", random.choice, [])
    coba("choice('')", random.choice, "")
    coba("choice({1, 2, 3})", random.choice, {1, 2, 3})
    coba("choice({'a': 1})", random.choice, {"a": 1})
    coba("choice(5)", random.choice, 5)
    coba("choice(None)", random.choice, None)
    coba("choice()", random.choice)


def percobaan_shuffle():
    """Percobaan 2: shuffle mengocok list di tempat."""
    print("== Percobaan 2: shuffle ==")
    random.seed(4)
    dek = buat_dek()
    asli = list(dek)
    print("jumlah kartu         :", len(dek))
    print("5 teratas sebelum    :", dek[:5])
    hasil = random.shuffle(dek)
    print("nilai balik shuffle  :", hasil)
    print("5 teratas sesudah    :", dek[:5])
    print("kartu masih lengkap  :", sorted(dek) == sorted(asli))
    print("jumlah kartu unik    :", len(set(dek)))
    print("urutan sama dengan asli:", dek == asli)
    baru = random.sample(asli, len(asli))
    print("sample(asli, len) panjang:", len(baru))
    print("asli tidak berubah   :", asli == buat_dek())
    print("-- keadilan: 3 anggota diacak 60000 kali --")
    hitung = {}
    for _ in range(60000):
        urutan = [1, 2, 3]
        random.shuffle(urutan)
        kunci = tuple(urutan)
        hitung[kunci] = hitung.get(kunci, 0) + 1
    for kunci in sorted(hitung):
        print(kunci, hitung[kunci])
    kosong = []
    random.shuffle(kosong)
    satu = [7]
    random.shuffle(satu)
    print("shuffle list kosong  :", kosong)
    print("shuffle satu anggota :", satu)
    coba("shuffle((1, 2, 3))", random.shuffle, (1, 2, 3))
    coba("shuffle('abc')", random.shuffle, "abc")
    coba("shuffle({1, 2})", random.shuffle, {1, 2})
    coba("shuffle(5)", random.shuffle, 5)
    coba("shuffle(None)", random.shuffle, None)


def percobaan_sample():
    """Percobaan 3: sample tanpa pengulangan."""
    print("== Percobaan 3: sample ==")
    random.seed(9)
    angka = list(range(1, 11))
    print("sample(angka, 4)     :", random.sample(angka, 4))
    print("angka tetap          :", angka)
    print("k = panjang populasi :", random.sample(angka, 10))
    print("k = 0                :", random.sample(angka, 0))
    semua_unik = True
    for _ in range(2000):
        sampel = random.sample(angka, 5)
        if len(set(sampel)) != 5:
            semua_unik = False
    print("2000 sampel semua unik:", semua_unik)
    tiket = sorted(random.sample(range(1, 50), 6))
    print("tiket 6 dari 49      :", tiket)
    print("sample(range(10**12), 3):", random.sample(range(10**12), 3))
    print("sample('ACGT', 2)    :", random.sample("ACGT", 2))
    print(
        "counts               :", random.sample(["merah", "biru"], counts=[3, 1], k=4)
    )
    coba("sample([1, 2, 3], 5)", random.sample, [1, 2, 3], 5)
    coba("sample([1, 2, 3], -1)", random.sample, [1, 2, 3], -1)
    coba("sample([1, 2, 3], 2.5)", random.sample, [1, 2, 3], 2.5)
    coba("sample({1, 2, 3}, 2)", random.sample, {1, 2, 3}, 2)
    coba("sample([1, 2, 3])", random.sample, [1, 2, 3])
    coba("sample(5, 2)", random.sample, 5, 2)


def percobaan_choices():
    """Percobaan 4: choices dengan pengulangan dan bobot."""
    print("== Percobaan 4: choices ==")
    random.seed(12)
    huruf = ["A", "B", "C"]
    print("choices(huruf, k=8)  :", random.choices(huruf, k=8))
    print("k bawaan (1)         :", random.choices(huruf))
    print("jenis hasil          :", type(random.choices(huruf)).__name__)
    print("k=10 dari 3 anggota  :", random.choices(huruf, k=10))
    koin = hitung_frekuensi(random.choices(["kepala", "ekor"], weights=[7, 3], k=10000))
    print("weights [7, 3]       :", sorted(koin.items()))
    kumulatif = hitung_frekuensi(
        random.choices(["a", "b", "c"], cum_weights=[1, 3, 10], k=10000)
    )
    print("cum_weights [1,3,10] :", sorted(kumulatif.items()))
    nol = hitung_frekuensi(random.choices(["x", "y"], weights=[1, 0], k=1000))
    print("bobot 0 tidak terpilih:", sorted(nol.items()))
    print("choices('abc', k=3)  :", random.choices("abc", k=3))
    coba("choices([])", random.choices, [])
    coba("choices(huruf, k=-1)", random.choices, huruf, k=-1)
    coba("choices(huruf, k=2.5)", random.choices, huruf, k=2.5)
    coba("weights terlalu banyak", random.choices, ["a", "b"], weights=[1, 2, 3])
    coba(
        "weights dan cum_weights",
        random.choices,
        ["a", "b"],
        weights=[1, 2],
        cum_weights=[1, 3],
    )
    coba("semua bobot nol", random.choices, ["a", "b"], weights=[0, 0])
    coba("bobot negatif", random.choices, ["a", "b"], weights=[-1, 5])
    coba("weights berupa teks", random.choices, ["a", "b"], weights=["1", "2"])
    coba("choices(5)", random.choices, 5)


def percobaan_mendel():
    """Percobaan 5: simulasi persilangan Mendel."""
    print("== Percobaan 5: Mendel ==")
    random.seed(1866)
    total = 7324
    genotip = [keturunan_f2() for _ in range(total)]
    print("contoh 8 genotip     :", genotip[:8])
    frekuensi = hitung_frekuensi(genotip)
    teori = {"RR": 25.0, "Rr": 50.0, "rr": 25.0}
    for g in ("RR", "Rr", "rr"):
        banyak = frekuensi.get(g, 0)
        print(
            f"genotip {g}: {banyak:5} | "
            f"{banyak / total * 100:5.2f} persen | "
            f"teori {teori[g]:.1f} persen"
        )
    dominan = frekuensi.get("RR", 0) + frekuensi.get("Rr", 0)
    resesif = frekuensi.get("rr", 0)
    print(f"simulasi bulat:keriput {dominan}:{resesif} " f"= {dominan / resesif:.3f}")
    print(f"Mendel   bulat:keriput 5474:1850 = {5474 / 1850:.3f}")
    print("-- tujuh sifat: Mendel lawan simulasi bobot 3 : 1 --")
    for sifat, dom, n_dom, res, n_res in DATA_MENDEL:
        jumlah = n_dom + n_res
        hasil = hitung_frekuensi(random.choices([dom, res], weights=[3, 1], k=jumlah))
        sim_dom = hasil.get(dom, 0)
        sim_res = hasil.get(res, 0)
        print(
            f"{sifat:14} Mendel {n_dom:4}:{n_res:4} "
            f"({n_dom / jumlah * 100:5.2f} persen) | "
            f"simulasi {sim_dom:4}:{sim_res:4} "
            f"({sim_dom / jumlah * 100:5.2f} persen)"
        )
    print("-- F3: 565 tanaman bulat dari F2, bobot 1 : 2 --")
    f3 = hitung_frekuensi(
        random.choices(["murni RR", "campuran Rr"], weights=[1, 2], k=565)
    )
    print("simulasi             :", sorted(f3.items()))
    print("Mendel               : murni 193, campuran 372")


def percobaan_bakteri():
    """Percobaan 6: spesies bakteri, pertumbuhan, dan sampel kultur."""
    print("== Percobaan 6: bakteri ==")
    random.seed(37)
    print("-- waktu generasi (perkiraan) --")
    for nama, menit in WAKTU_GENERASI_MENIT.items():
        print(f"{nama:27}: {menit:5} menit = {menit / 60:5.2f} jam")
    spesies = list(WAKTU_GENERASI_MENIT)
    print("spesies terpilih (choice):", random.choice(spesies))
    print("tiga spesies uji (sample):", random.sample(spesies, 3))
    urutan = list(spesies)
    random.shuffle(urutan)
    print("urutan uji (shuffle) :", urutan)
    print("-- 1 sel awal, 6 jam (360 menit), model ideal --")
    for nama, menit in WAKTU_GENERASI_MENIT.items():
        generasi = 360 / menit
        sel = populasi_bakteri(1, 360, menit)
        print(f"{nama:27}: {generasi:7.2f} generasi -> " f"{sel:>18,.1f} sel")
    print("-- sampel kultur: 1000 sel, 30 resistan, ambil 100 --")
    ulangan = 2000
    tanpa = []
    dengan = []
    for _ in range(ulangan):
        tanpa.append(
            jumlah_resistan(random.sample(range(POPULASI_KULTUR), UKURAN_SAMPEL))
        )
        dengan.append(
            jumlah_resistan(random.choices(range(POPULASI_KULTUR), k=UKURAN_SAMPEL))
        )
    harapan = UKURAN_SAMPEL * BATAS_RESISTAN / POPULASI_KULTUR
    print("harapan rata-rata    :", harapan)
    print(
        f"tanpa pengulangan    : rata-rata {rata_rata(tanpa):.3f} | "
        f"terkecil {min(tanpa)} | terbesar {max(tanpa)}"
    )
    print(
        f"dengan pengulangan   : rata-rata {rata_rata(dengan):.3f} | "
        f"terkecil {min(dengan)} | terbesar {max(dengan)}"
    )


def percobaan_gempa():
    """Percobaan 7: memilih gempa dari daftar BMKG."""
    print("== Percobaan 7: gempa BMKG ==")
    random.seed(2026)
    for waktu, wilayah, magnitudo, kedalaman in GEMPA:
        print(f"{waktu:12} | {wilayah:20} | M {magnitudo} | " f"{kedalaman:3} km")
    print("choice               :", random.choice(GEMPA))
    print("-- sample 3 gempa, tanpa pengulangan --")
    for gempa in random.sample(GEMPA, 3):
        print(gempa)
    urutan = list(GEMPA)
    random.shuffle(urutan)
    print("urutan kocokan       :", [g[1] for g in urutan])
    print("-- choices berbobot energi relatif, 20000 pilihan --")
    bobot = [10 ** (1.5 * g[2]) for g in GEMPA]
    terkecil = min(bobot)
    pilihan = random.choices(GEMPA, weights=bobot, k=20000)
    frekuensi = hitung_frekuensi([g[1] for g in pilihan])
    for gempa, b in zip(GEMPA, bobot):
        banyak = frekuensi.get(gempa[1], 0)
        print(
            f"{gempa[1]:20} M {gempa[2]} | "
            f"bobot relatif {b / terkecil:5.2f} | "
            f"terpilih {banyak / 20000 * 100:5.2f} persen"
        )


def percobaan_kurs():
    """Percobaan 8: sampel dan bootstrap kurs JISDOR."""
    print("== Percobaan 8: kurs JISDOR ==")
    random.seed(11)
    kurs = [nilai for _, nilai in JISDOR]
    asli = rata_rata(kurs)
    print("jumlah hari          :", len(kurs))
    print("rata-rata asli (Rp/USD):", asli)
    lima = random.sample(JISDOR, 5)
    print("5 hari acak          :", lima)
    print("rata-rata 5 hari     :", rata_rata([n for _, n in lima]))
    semua = random.sample(kurs, len(kurs))
    print(
        "sample semua hari    :",
        rata_rata(semua),
        "| sama dengan asli:",
        rata_rata(semua) == asli,
    )
    ulangan = 5000
    rata = sorted(rata_rata(random.choices(kurs, k=len(kurs))) for _ in range(ulangan))
    bawah = rata[int(ulangan * 0.025)]
    atas = rata[int(ulangan * 0.975)]
    print("-- bootstrap 5000 kali (dengan pengulangan) --")
    print(f"rata-rata terkecil   : {rata[0]:.2f}")
    print(f"rata-rata terbesar   : {rata[-1]:.2f}")
    print(f"rata-rata bootstrap  : {rata_rata(rata):.2f}")
    print(f"selang 95 persen (perkiraan): {bawah:.2f} sampai {atas:.2f}")


def main():
    """Alur utama program."""
    percobaan_choice()
    percobaan_shuffle()
    percobaan_sample()
    percobaan_choices()
    percobaan_mendel()
    percobaan_bakteri()
    percobaan_gempa()
    percobaan_kurs()


if __name__ == "__main__":
    main()
