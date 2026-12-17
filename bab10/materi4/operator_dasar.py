#!/usr/bin/env python3
"""Modul operator, bagian A: fungsi aritmetika, perbandingan, logika,
map, dan reduce.

Tema: anggaran negara APBN (ekonomi), pertumbuhan PDB (ekonomi makro),
kurs JISDOR (valuta), dan pertumbuhan majemuk (matematika keuangan).

Sumber dan label data (diakses 14-15 Des 2026):
- APBN s.d. 30 Nov 2026 (konferensi pers APBN KiTa, 14 Des 2026; dimuat
  CNBC Indonesia, Sindonews, Okezone, Wartaekonomi): pendapatan
  Rp2.919 T, belanja Rp3.383,7 T, pagu belanja Rp3.842,7 T, PNBP
  Rp607,1 T dari target Rp459,2 T. Target pendapatan Rp3.153,6 T (satu
  sumber); sumber lain memakai outlook Lapsem Rp3.208,1 T. Satuan:
  triliun rupiah (Rp T).
- PDB atas dasar harga konstan (BPS, rilis 5 Nov 2026): kuartal III
  2025 Rp3.444,8 T; kuartal III 2026 Rp3.633,2 T.
- Kurs JISDOR (Bank Indonesia): 30 Nov - 11 Des 2026, Rp per USD.
- Pertumbuhan majemuk 5,47 persen per tahun selama 10 tahun: hitungan
  contoh (bukan ramalan).
"""

import operator
from functools import reduce

# Realisasi dan target APBN, urutan: pendapatan, belanja, PNBP (Rp T)
POS = ["pendapatan", "belanja", "PNBP"]
REALISASI = [2919.0, 3383.7, 607.1]
TARGET = [3153.6, 3842.7, 459.2]

# PDB harga konstan, Rp T
PDB_K3_2025 = 3444.8
PDB_K3_2026 = 3633.2

# JISDOR (Rp per USD), 30 Nov - 11 Des 2026
KURS = [18392, 18392, 18403, 18431, 18417, 18404, 18380, 18391, 18387, 18423]


class Dana:
    """Jumlah dana dalam triliun rupiah, dengan operator sendiri."""

    def __init__(self, nilai):
        """Simpan nilai dana (Rp T)."""
        self.nilai = nilai

    def __add__(self, lain):
        """Penjumlahan dua dana."""
        return Dana(self.nilai + lain.nilai)

    def __sub__(self, lain):
        """Selisih dua dana."""
        return Dana(self.nilai - lain.nilai)

    def __lt__(self, lain):
        """Lebih kecil daripada dana lain."""
        return self.nilai < lain.nilai

    def __repr__(self):
        """Tampilan untuk pengembang."""
        return f"Dana({self.nilai})"


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, ZeroDivisionError) as e:
        print(f"{label:30} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:30} -> {hasil!r}")


def percobaan_setara():
    """Percobaan 1: fungsi operator setara dengan tanda operator."""
    print("== Percobaan 1: fungsi setara operator ==")
    print("7 + 3  =", 7 + 3, "| operator.add(7, 3)      =", operator.add(7, 3))
    print("7 - 3  =", 7 - 3, "| operator.sub(7, 3)      =", operator.sub(7, 3))
    print("7 * 3  =", 7 * 3, "| operator.mul(7, 3)      =", operator.mul(7, 3))
    print("7 / 2  =", 7 / 2, "| operator.truediv(7, 2)  =", operator.truediv(7, 2))
    print("7 // 2 =", 7 // 2, "| operator.floordiv(7, 2) =", operator.floordiv(7, 2))
    print("7 % 3  =", 7 % 3, "| operator.mod(7, 3)      =", operator.mod(7, 3))
    print("2 ** 10 =", 2**10, "| operator.pow(2, 10)    =", operator.pow(2, 10))
    print("-5     =", -5, "| operator.neg(5)         =", operator.neg(5))
    print("+5     =", +5, "| operator.pos(-5)        =", operator.pos(-5))
    print("abs(-5) =", abs(-5), "| operator.abs(-5)       =", operator.abs(-5))
    print("-- nama dan jenis --")
    print("nama operator.add    :", operator.add.__name__)
    print("jenis operator.add   :", type(operator.add).__name__)
    print("add is __add__       :", operator.add is operator.__add__)
    print("-- tanda negatif dan pembagian --")
    print("floordiv(-7, 2)      :", operator.floordiv(-7, 2))
    print("mod(-7, 3)           :", operator.mod(-7, 3))
    print("truediv(6, 3)        :", operator.truediv(6, 3))
    print("pow(2, -1)           :", operator.pow(2, -1))
    print("pow(2, 0.5)          :", operator.pow(2, 0.5))
    print("-- jenis selain angka --")
    print("add('Rp', '18.000')  :", operator.add("Rp", "18.000"))
    print("add([1, 2], [3])     :", operator.add([1, 2], [3]))
    print("mul('ab', 3)         :", operator.mul("ab", 3))
    print("mul([0], 4)          :", operator.mul([0], 4))
    print("add(Dana, Dana)      :", operator.add(Dana(2919.0), Dana(607.1)))
    coba("add(1, 'a')", operator.add, 1, "a")
    coba("truediv(1, 0)", operator.truediv, 1, 0)
    coba("floordiv(1, 0)", operator.floordiv, 1, 0)
    coba("mod(1, 0)", operator.mod, 1, 0)
    coba("pow(0, -1)", operator.pow, 0, -1)
    coba("neg('a')", operator.neg, "a")
    coba("sub('a', 'b')", operator.sub, "a", "b")
    coba("add(1)", operator.add, 1)
    coba("add(1, 2, 3)", operator.add, 1, 2, 3)


def percobaan_banding():
    """Percobaan 2: perbandingan dan logika."""
    print("== Percobaan 2: perbandingan dan logika ==")
    print("lt(3, 5), le(5, 5)   :", operator.lt(3, 5), operator.le(5, 5))
    print("eq(3, 3.0)           :", operator.eq(3, 3.0))
    print("ne('a', 'b')         :", operator.ne("a", "b"))
    print("ge(2, 3), gt(3, 2)   :", operator.ge(2, 3), operator.gt(3, 2))
    print("eq(0.1 + 0.2, 0.3)   :", operator.eq(0.1 + 0.2, 0.3))
    print("lt('apel', 'jeruk')  :", operator.lt("apel", "jeruk"))
    print("lt((1, 2), (1, 3))   :", operator.lt((1, 2), (1, 3)))
    print("lt([1, 2], [1, 2, 0]):", operator.lt([1, 2], [1, 2, 0]))
    print("lt(Dana, Dana)       :", operator.lt(Dana(2919.0), Dana(3383.7)))
    print("-- sama nilai lawan sama objek --")
    a = int("257")
    b = int("257")
    print("eq(a, b), is_(a, b)  :", operator.eq(a, b), operator.is_(a, b))
    print("is_(256, 256)        :", operator.is_(256, 256))
    print("is_(None, None)      :", operator.is_(None, None))
    print("is_not(a, None)      :", operator.is_not(a, None))
    print("-- logika --")
    for nilai in (0, 1, "", "Rp", [], [0], None):
        print(
            f"{nilai!r:6} -> not_ {operator.not_(nilai)!s:5} | "
            f"truth {operator.truth(nilai)}"
        )
    coba("lt(1, 'a')", operator.lt, 1, "a")
    coba("lt(None, 1)", operator.lt, None, 1)
    coba("eq(1, 'a')", operator.eq, 1, "a")
    coba("lt([1], (1,))", operator.lt, [1], (1,))
    coba("not_()", operator.not_)
    coba("truth(1, 2)", operator.truth, 1, 2)


def percobaan_map():
    """Percobaan 3: map dengan fungsi operator pada data APBN dan kurs."""
    print("== Percobaan 3: map ==")
    print("pos        :", POS)
    print("realisasi  :", REALISASI)
    print("target     :", TARGET)
    objek = map(operator.truediv, REALISASI, TARGET)
    print("jenis map(...)       :", type(objek).__name__)
    capaian = list(map(operator.truediv, REALISASI, TARGET))
    for pos, nilai in zip(POS, capaian):
        print(f"capaian {pos:10}: {nilai * 100:6.1f} persen")
    belanja = REALISASI[1]
    pendapatan = REALISASI[0]
    defisit = operator.sub(belanja, pendapatan)
    print(f"defisit (belanja - pendapatan): Rp{defisit:.1f} T")
    sisa = list(map(operator.sub, TARGET, REALISASI))
    for pos, nilai in zip(POS, sisa):
        print(f"sisa {pos:10} dari target: Rp{nilai:8.1f} T")
    print("-- pertumbuhan PDB harga konstan --")
    rasio = operator.truediv(PDB_K3_2026, PDB_K3_2025)
    tumbuh = operator.sub(rasio, 1) * 100
    print(f"rasio                : {rasio:.6f}")
    print(f"pertumbuhan          : {tumbuh:.2f} persen")
    print("-- selisih kurs harian --")
    selisih = list(map(operator.sub, KURS[1:], KURS[:-1]))
    print("selisih harian (Rp)  :", selisih)
    print("jumlah selisih       :", sum(selisih))
    print("kurs akhir - awal    :", operator.sub(KURS[-1], KURS[0]))
    naik = list(map(operator.gt, KURS[1:], KURS[:-1]))
    print("hari naik (True)     :", naik)
    print("banyak hari naik     :", sum(naik))
    print("-- panjang berbeda --")
    print("map dua daftar       :", list(map(operator.add, [1, 2, 3], [10, 20])))
    print("kosong               :", list(map(operator.add, [], [])))
    coba("list(map(add, [1], ['a']))", lambda: list(map(operator.add, [1], ["a"])))
    coba("list(map(add, 5, 5))", lambda: list(map(operator.add, 5, 5)))


def percobaan_reduce():
    """Percobaan 4: reduce dengan fungsi operator."""
    print("== Percobaan 4: reduce ==")
    pecahan = [0.1] * 10
    print("reduce(add, 1..5)    :", reduce(operator.add, [1, 2, 3, 4, 5]))
    print("reduce(mul, 1..5)    :", reduce(operator.mul, [1, 2, 3, 4, 5]))
    print("reduce(add, 10 x 0,1):", reduce(operator.add, pecahan))
    print("sum(10 x 0,1)        :", sum(pecahan))
    print("reduce(add, teks)    :", reduce(operator.add, ["Rp", "18", ".", "403"]))
    print("reduce(add, list)    :", reduce(operator.add, [[1], [2, 3], [4]]))
    print("reduce(add, Dana)    :", reduce(operator.add, [Dana(1), Dana(2), Dana(3)]))
    print("-- nilai awal --")
    print("reduce(add, [], 0)   :", reduce(operator.add, [], 0))
    print("reduce(mul, [], 1)   :", reduce(operator.mul, [], 1))
    print("reduce(add, [5], 100):", reduce(operator.add, [5], 100))
    print("reduce(add, [5])     :", reduce(operator.add, [5]))
    print("-- faktorial --")
    for n in (0, 1, 5, 10):
        lewat_reduce = reduce(operator.mul, range(1, n + 1), 1)
        print(f"{n}! reduce = {lewat_reduce}")
    print("-- pertumbuhan majemuk 5,47 persen per tahun --")
    faktor = [1.0547] * 10
    lipat = reduce(operator.mul, faktor)
    print(f"PDB setelah 10 tahun : {lipat:.4f} kali awal")
    print(f"lewat 1.0547 ** 10   : {1.0547 ** 10:.4f}")
    print("-- sama dengan lambda --")
    data = [3, 1, 4, 1, 5, 9, 2, 6]
    print("reduce(lambda a, b: a + b):", reduce(lambda a, b: a + b, data))
    print("reduce(operator.add)      :", reduce(operator.add, data))
    print("terbesar lewat reduce(max):", reduce(max, data))
    coba("reduce(add, [])", reduce, operator.add, [])
    coba("reduce(add, 5)", reduce, operator.add, 5)
    coba("reduce(add, [1, 'a'])", reduce, operator.add, [1, "a"])
    coba("reduce(add)", reduce, operator.add)
    coba("reduce(5, [1, 2])", reduce, 5, [1, 2])


def main():
    """Alur utama program."""
    percobaan_setara()
    percobaan_banding()
    percobaan_map()
    percobaan_reduce()


if __name__ == "__main__":
    main()
