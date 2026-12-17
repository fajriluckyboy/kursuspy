#!/usr/bin/env python3
"""Modul operator, bagian B: operator urutan dan operator di tempat.

Tema: pos anggaran APBN (ekonomi), indikator kemiskinan dan korupsi
(sosial), paket tender (pengadaan), dan kurs JISDOR (valuta).

Sumber dan label data (diakses 14-15 Des 2026):
- APBN s.d. 30 Nov 2026 (Kementerian Keuangan lewat CNBC Indonesia,
  Sindonews, Okezone): pendapatan Rp2.919,0 T, belanja Rp3.383,7 T,
  PNBP Rp607,1 T, defisit Rp464,7 T.
- Penduduk miskin Maret 2026 (BPS): 22,93 juta orang, 8,07 persen.
- Indeks Persepsi Korupsi 2025 (Transparency International; dimuat
  Kontan, Tempo, Jawa Pos): skor 34 dari 100, peringkat 109 dari 180
  negara. Ini indeks PERSEPSI, bukan ukuran jumlah uang yang dikorupsi.
- Kerugian negara dari kasus korupsi yang dipantau ICW untuk tahun
  2024: Rp279,9 T (laporan tren korupsi ICW; jumlah kasus turun 54
  persen). Angka ini satu laporan, terpengaruh segelintir kasus besar.
- Kurs JISDOR (Bank Indonesia): 30 Nov - 11 Des 2026, Rp per USD.
- Nilai paket tender (juta rupiah) dan daftar belanja: data contoh
  rekaan, bukan data tender nyata.
"""

import operator

# Kurs JISDOR (Rp per USD), 30 Nov - 11 Des 2026
KURS = [18392, 18392, 18403, 18431, 18417, 18404, 18380, 18391, 18387, 18423]

# Nilai paket tender, juta rupiah: data contoh rekaan
NILAI_PAKET = [450, 1200, 85, 3200, 450, 780, 1200, 95, 450]


def buat_anggaran():
    """Buat dict pos APBN s.d. 30 Nov 2026 (Rp T)."""
    return {"pendapatan": 2919.0, "belanja": 3383.7, "PNBP": 607.1}


def tambah_pos_salah(daftar, pos):
    """Tambah pos ke daftar dengan += (mengubah daftar milik pemanggil)."""
    daftar += [pos]
    return daftar


def tambah_pos_aman(daftar, pos):
    """Tambah pos ke salinan daftar; daftar milik pemanggil utuh."""
    return daftar + [pos]


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, KeyError, IndexError, ZeroDivisionError) as e:
        print(f"{label:32} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:32} -> {hasil!r}")


def percobaan_cari():
    """Percobaan 1: contains, countOf, indexOf."""
    print("== Percobaan 1: contains, countOf, indexOf ==")
    print("contains(KURS, 18423):", operator.contains(KURS, 18423))
    print("18423 in KURS        :", 18423 in KURS)
    print("contains(KURS, 18400):", operator.contains(KURS, 18400))
    print("contains('APBN', 'PB'):", operator.contains("APBN", "PB"))
    anggaran = buat_anggaran()
    print("contains(dict, kunci):", operator.contains(anggaran, "belanja"))
    print("contains(dict, nilai):", operator.contains(anggaran, 3383.7))
    print("contains({1, 2}, 2)  :", operator.contains({1, 2}, 2))
    print("contains(range(5), 4):", operator.contains(range(5), 4))
    print("-- argumen terbalik --")
    print("contains(a, b) berarti b in a")
    print("countOf(KURS, 18392) :", operator.countOf(KURS, 18392))
    print("countOf(KURS, 1)     :", operator.countOf(KURS, 1))
    print("indexOf(KURS, 18392) :", operator.indexOf(KURS, 18392))
    print("indexOf(KURS, 18423) :", operator.indexOf(KURS, 18423))
    print("KURS.index(18423)    :", KURS.index(18423))
    print("countOf('anggaran', 'a'):", operator.countOf("anggaran", "a"))
    print("-- jumlah kemunculan nilai paket tender (rekaan) --")
    for nilai in sorted(set(NILAI_PAKET)):
        banyak = operator.countOf(NILAI_PAKET, nilai)
        awal = operator.indexOf(NILAI_PAKET, nilai)
        print(f"nilai {nilai:5} juta: {banyak} kali, pertama indeks " f"{awal}")
    coba("indexOf(KURS, 1)", operator.indexOf, KURS, 1)
    coba("contains(5, 1)", operator.contains, 5, 1)
    coba("contains(None, 1)", operator.contains, None, 1)
    coba("contains('abc', 1)", operator.contains, "abc", 1)
    coba("countOf(5, 1)", operator.countOf, 5, 1)
    coba("indexOf(5, 1)", operator.indexOf, 5, 1)
    coba("contains(KURS)", operator.contains, KURS)


def percobaan_akses():
    """Percobaan 2: getitem, setitem, delitem."""
    print("== Percobaan 2: getitem, setitem, delitem ==")
    print("getitem(KURS, 0)     :", operator.getitem(KURS, 0))
    print("getitem(KURS, -1)    :", operator.getitem(KURS, -1))
    print("KURS[-1]             :", KURS[-1])
    print("getitem('APBN', 1)   :", operator.getitem("APBN", 1))
    print("getitem((7, 8, 9), 2):", operator.getitem((7, 8, 9), 2))
    anggaran = buat_anggaran()
    print("getitem(dict, 'PNBP'):", operator.getitem(anggaran, "PNBP"))
    print("-- irisan --")
    irisan = slice(1, 4)
    print("slice(1, 4)          :", irisan)
    print("jenis slice(1, 4)    :", type(irisan).__name__)
    print("getitem(KURS, slice) :", operator.getitem(KURS, irisan))
    print("KURS[1:4]            :", KURS[1:4])
    print("slice(None, None, 2) :", operator.getitem(KURS, slice(None, None, 2)))
    print("slice(None, None, -1):", operator.getitem("APBN", slice(None, None, -1)))
    print("slice(2, None)       :", operator.getitem(NILAI_PAKET, slice(2, None)))
    print("-- mengubah list --")
    data = [10, 20, 30, 40]
    hasil = operator.setitem(data, 1, 99)
    print("nilai balik setitem  :", hasil)
    print("data sesudah setitem :", data)
    hasil = operator.delitem(data, 0)
    print("nilai balik delitem  :", hasil)
    print("data sesudah delitem :", data)
    operator.setitem(data, slice(0, 2), [1, 2, 3])
    print("setitem dengan irisan:", data)
    operator.delitem(data, slice(1, 3))
    print("delitem dengan irisan:", data)
    print("-- mengubah dict (anggaran APBN, Rp T) --")
    operator.setitem(anggaran, "defisit", 464.7)
    print("setelah setitem      :", anggaran)
    operator.delitem(anggaran, "PNBP")
    print("setelah delitem      :", anggaran)
    selisih = operator.sub(anggaran["belanja"], anggaran["pendapatan"])
    print("belanja - pendapatan :", round(selisih, 1))
    print("sama dengan defisit  :", round(selisih, 1) == anggaran["defisit"])
    coba("getitem(KURS, 10)", operator.getitem, KURS, 10)
    coba("getitem(KURS, 'a')", operator.getitem, KURS, "a")
    coba("getitem(KURS, 1.0)", operator.getitem, KURS, 1.0)
    coba("getitem(dict, 'ZAKAT')", operator.getitem, anggaran, "ZAKAT")
    coba("getitem({1, 2}, 0)", operator.getitem, {1, 2}, 0)
    coba("getitem(5, 0)", operator.getitem, 5, 0)
    coba("setitem((1, 2), 0, 9)", operator.setitem, (1, 2), 0, 9)
    coba("setitem('abc', 0, 'x')", operator.setitem, "abc", 0, "x")
    coba("setitem([1], 5, 9)", operator.setitem, [1], 5, 9)
    coba("delitem((1, 2), 0)", operator.delitem, (1, 2), 0)
    coba("delitem({}, 'x')", operator.delitem, {}, "x")
    coba("getitem(KURS)", operator.getitem, KURS)


def percobaan_concat():
    """Percobaan 3: concat lawan add."""
    print("== Percobaan 3: concat ==")
    print("concat([1, 2], [3])  :", operator.concat([1, 2], [3]))
    print("concat((1, 2), (3,)) :", operator.concat((1, 2), (3,)))
    print("concat('Rp', '18')   :", operator.concat("Rp", "18"))
    print(
        "add(...) sama        :",
        operator.add([1, 2], [3]) == operator.concat([1, 2], [3]),
    )
    kiri = [1, 2]
    gabung = operator.concat(kiri, [3])
    print("list asal tetap      :", kiri)
    print("hasil list baru      :", gabung, "| objek sama:", gabung is kiri)
    print("concat(a, a) panjang :", len(operator.concat(KURS, KURS)))
    print("add(1, 2)            :", operator.add(1, 2))
    coba("concat(1, 2)", operator.concat, 1, 2)
    coba("concat([1], (2,))", operator.concat, [1], (2,))
    coba("concat('a', 1)", operator.concat, "a", 1)
    coba("concat([1], 'ab')", operator.concat, [1], "ab")
    coba("concat({1}, {2})", operator.concat, {1}, {2})
    coba("add({1}, {2})", operator.add, {1}, {2})
    coba("concat([1])", operator.concat, [1])


def percobaan_ditempat():
    """Percobaan 4: operator di tempat (iadd, imul, dst)."""
    print("== Percobaan 4: operator di tempat ==")
    print("-- list (bisa diubah) --")
    a = [1, 2]
    b = a
    hasil = operator.iadd(a, [3])
    print("a, b                 :", a, b)
    print("hasil is a           :", hasil is a)
    print("b is a               :", b is a)
    c = [1, 2]
    d = c
    hasil = operator.add(c, [3])
    print("add: c, d, hasil     :", c, d, hasil)
    print("add: hasil is c      :", hasil is c)
    print("-- tuple (tidak bisa diubah) --")
    t = (1, 2)
    u = t
    hasil = operator.iadd(t, (3,))
    print("t, u, hasil          :", t, u, hasil)
    print("hasil is t           :", hasil is t)
    print("-- angka --")
    x = 5
    operator.iadd(x, 3)
    print("x sesudah iadd saja  :", x)
    x = operator.iadd(x, 3)
    print("x = iadd(x, 3)       :", x)
    x += 3
    print("x += 3               :", x)
    print("itruediv(10, 4)      :", operator.itruediv(10, 4))
    print("ifloordiv(10, 4)     :", operator.ifloordiv(10, 4))
    print("imod(10, 4)          :", operator.imod(10, 4))
    print("ipow(2, 8)           :", operator.ipow(2, 8))
    print("isub(10, 4)          :", operator.isub(10, 4))
    print("imul(6, 7)           :", operator.imul(6, 7))
    print("-- teks (tidak bisa diubah) --")
    s = "Rp"
    s2 = operator.iadd(s, "18")
    print("s, s2                :", s, s2)
    print("-- imul pada list --")
    nol = [0]
    nol_sama = nol
    operator.imul(nol, 3)
    print("nol, nol_sama        :", nol, nol_sama)
    print("-- iadd list dengan teks (jebakan) --")
    huruf = [1]
    operator.iadd(huruf, "ab")
    print("iadd([1], 'ab')      :", huruf)
    coba("add([1], 'ab')", operator.add, [1], "ab")
    print("-- set dan dict --")
    p = {1, 2}
    q = p
    operator.ior(p, {3})
    print("ior set: p, q        :", p, q)
    operator.iand(p, {2, 3, 9})
    print("iand set             :", p)
    k = {"a": 1}
    l_k = k
    operator.ior(k, {"b": 2})
    print("ior dict: k, l_k     :", k, l_k)
    print("-- jebakan: fungsi yang mengubah daftar pemanggil --")
    pos = ["pendapatan", "belanja"]
    hasil = tambah_pos_salah(pos, "PNBP")
    print("pos sesudah salah    :", pos)
    print("hasil is pos         :", hasil is pos)
    pos2 = ["pendapatan", "belanja"]
    hasil2 = tambah_pos_aman(pos2, "PNBP")
    print("pos2 sesudah aman    :", pos2)
    print("hasil2               :", hasil2)
    coba("iadd(1, 'a')", operator.iadd, 1, "a")
    coba("iadd([1], 5)", operator.iadd, [1], 5)
    coba("itruediv(1, 0)", operator.itruediv, 1, 0)
    coba("iadd(1)", operator.iadd, 1)


def percobaan_sosial():
    """Percobaan 5: indikator sosial dan paket tender."""
    print("== Percobaan 5: indikator dan tender ==")
    indikator = {
        "penduduk miskin Mar 2026 (juta orang)": 22.93,
        "penduduk miskin Mar 2026 (persen)": 8.07,
        "IPK 2025 skor (0-100)": 34,
        "IPK 2025 peringkat": 109,
        "IPK 2025 jumlah negara": 180,
        "kerugian negara kasus korupsi 2024 (Rp T)": 279.9,
    }
    for nama in indikator:
        print(f"{nama:44}: {operator.getitem(indikator, nama)}")
    peringkat = indikator["IPK 2025 peringkat"]
    negara = indikator["IPK 2025 jumlah negara"]
    persen = operator.truediv(peringkat, negara) * 100
    print(f"peringkat 109 dari 180: {persen:.1f} persen dari atas")
    print("-- paket tender: nilai berulang (data rekaan) --")
    print("jumlah paket         :", len(NILAI_PAKET))
    ada_450 = operator.contains(NILAI_PAKET, 450)
    print("ada paket 450 juta   :", ada_450)
    berulang = []
    for nilai in sorted(set(NILAI_PAKET)):
        if operator.ge(operator.countOf(NILAI_PAKET, nilai), 2):
            berulang.append(nilai)
    print("nilai berulang       :", berulang)
    for nilai in berulang:
        posisi = [i for i, n in enumerate(NILAI_PAKET) if operator.eq(n, nilai)]
        print(f"nilai {nilai} juta di indeks {posisi}")
    print("-- ringkasan: tiga paket pertama --")
    tiga = operator.getitem(NILAI_PAKET, slice(0, 3))
    print("tiga pertama         :", tiga)
    print("jumlah tiga pertama  :", sum(tiga), "juta rupiah")
    print("Catatan: nilai kembar hanyalah TANDA untuk diperiksa,")
    print("bukan bukti penyimpangan.")


def main():
    """Alur utama program."""
    percobaan_cari()
    percobaan_akses()
    percobaan_concat()
    percobaan_ditempat()
    percobaan_sosial()


if __name__ == "__main__":
    main()
