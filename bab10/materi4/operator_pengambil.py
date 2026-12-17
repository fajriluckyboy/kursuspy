#!/usr/bin/env python3
"""Modul operator, bagian C: itemgetter, attrgetter, dan methodcaller.

Tema: gempa bumi BMKG (kebumian), realisasi APBN (ekonomi), dan paket
tender (pengadaan).

Sumber dan label data (diakses 14-15 Des 2026):
- Gempa: daftar M 5,0+ BMKG 8-12 Des 2026 (bmkg.go.id), parameter awal;
  BMKG dapat memperbarui magnitudo dan kedalaman setelah analisis.
  Waktu dalam WIB; kedalaman dalam kilometer (km).
- APBN s.d. 30 Nov 2026 (Kementerian Keuangan lewat CNBC Indonesia,
  Sindonews, Okezone), triliun rupiah (Rp T). Target pendapatan Rp3.153,6
  T dari satu sumber; sumber lain memakai outlook Rp3.208,1 T.
- Paket tender, instansi, dan penyedia: data contoh rekaan, bukan data
  tender nyata. Nama sengaja generik.
"""

import operator
from operator import attrgetter, itemgetter, methodcaller

# (waktu, wilayah, magnitudo, kedalaman km)
GEMPA = (
    ("8 Des 08.03", "Pulau Panjang, NTB", 5.3, 10),
    ("8 Des 12.56", "Maluku Barat Daya", 5.4, 150),
    ("9 Des 16.54", "Laut Banda, Maluku", 5.2, 111),
    ("10 Des 01.01", "Pacitan, Jatim", 5.3, 10),
    ("12 Des 18.20", "Kep. Talaud, Sulut", 5.4, 10),
)

# Realisasi dan target APBN (Rp T)
POS_APBN = [
    {"pos": "pendapatan", "target": 3153.6, "realisasi": 2919.0},
    {"pos": "belanja", "target": 3842.7, "realisasi": 3383.7},
    {"pos": "PNBP", "target": 459.2, "realisasi": 607.1},
]


class Penyedia:
    """Penyedia barang atau jasa (data rekaan)."""

    def __init__(self, nama, kota):
        """Simpan nama dan kota penyedia."""
        self.nama = nama
        self.kota = kota


class Paket:
    """Satu paket tender (data rekaan)."""

    def __init__(self, nama, instansi, nilai, peserta, penyedia):
        """Simpan data paket; nilai dalam juta rupiah."""
        self.nama = nama
        self.instansi = instansi
        self.nilai = nilai
        self.peserta = peserta
        self.penyedia = penyedia

    def ringkas(self):
        """Ringkasan satu baris."""
        return f"{self.nama} ({self.instansi})"

    def setelah_diskon(self, persen):
        """Nilai paket sesudah diskon persen tertentu (juta rupiah)."""
        return self.nilai * (1 - persen / 100)

    def __repr__(self):
        """Tampilan untuk pengembang."""
        return f"Paket({self.nama!r}, {self.nilai})"


def buat_paket():
    """Buat daftar paket tender rekaan."""
    return [
        Paket("Jalan A", "Dinas X", 3200, 1, Penyedia("Penyedia 1", "Kota M")),
        Paket("Gedung B", "Dinas Y", 1200, 4, Penyedia("Penyedia 2", "Kota N")),
        Paket("Alat C", "Dinas X", 450, 3, Penyedia("Penyedia 3", "Kota M")),
        Paket("Jembatan D", "Dinas Z", 1200, 1, Penyedia("Penyedia 1", "Kota M")),
        Paket("Jasa E", "Dinas Y", 85, 6, Penyedia("Penyedia 4", "Kota P")),
    ]


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, KeyError, IndexError, AttributeError) as e:
        print(f"{label:34} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:34} -> {hasil!r}")


def percobaan_itemgetter():
    """Percobaan 1: itemgetter dasar."""
    print("== Percobaan 1: itemgetter ==")
    baris = ("8 Des 08.03", "Pulau Panjang, NTB", 5.3, 10)
    ambil2 = itemgetter(2)
    print("jenis itemgetter(2)  :", type(ambil2).__name__)
    print("itemgetter(2)        :", ambil2)
    print("ambil2(baris)        :", ambil2(baris))
    print("baris[2]             :", baris[2])
    print("itemgetter(2, 3)     :", itemgetter(2, 3)(baris))
    print("itemgetter(3, 1, 3)  :", itemgetter(3, 1, 3)(baris))
    print("itemgetter(-1)       :", itemgetter(-1)(baris))
    print("itemgetter(slice)    :", itemgetter(slice(1, 3))(baris))
    print("pada list            :", itemgetter(1)([10, 20, 30]))
    print("pada str             :", itemgetter(0)("APBN"))
    pos = {"pos": "belanja", "target": 3842.7, "realisasi": 3383.7}
    print("pada dict            :", itemgetter("realisasi")(pos))
    print("dict dua kunci       :", itemgetter("pos", "realisasi")(pos))
    print("satu kunci -> nilai  :", itemgetter("pos")(pos))
    print("dua kunci -> tuple   :", type(itemgetter("pos", "target")(pos)).__name__)
    print("-- sama dengan lambda --")
    print("lambda r: r[2]       :", (lambda r: r[2])(baris))
    print("sama                 :", ambil2(baris) == (lambda r: r[2])(baris))
    print("-- pada tiap baris --")
    for baris in GEMPA:
        print(itemgetter(1, 2)(baris))
    print("map(itemgetter(2))   :", list(map(itemgetter(2), GEMPA)))
    coba("itemgetter(5)(baris)", itemgetter(5), baris)
    coba("itemgetter('a')(baris)", itemgetter("a"), baris)
    coba("itemgetter('zakat')(pos)", itemgetter("zakat"), pos)
    coba("itemgetter(0)(5)", itemgetter(0), 5)
    coba("itemgetter(0)({1, 2})", itemgetter(0), {1, 2})
    coba("itemgetter()", itemgetter)
    coba("itemgetter(1)(baris, baris)", itemgetter(1), baris, baris)
    coba("itemgetter(1)()", itemgetter(1))


def percobaan_urut():
    """Percobaan 2: sorted, max, min dengan itemgetter pada gempa."""
    print("== Percobaan 2: sorted, max, min ==")
    print("-- sorted(GEMPA) tanpa key --")
    for baris in sorted(GEMPA):
        print(baris)
    print("-- urut magnitudo naik --")
    for baris in sorted(GEMPA, key=itemgetter(2)):
        print(baris)
    print("-- urut magnitudo turun --")
    for baris in sorted(GEMPA, key=itemgetter(2), reverse=True):
        print(baris)
    print("-- magnitudo, lalu kedalaman (dua kunci) --")
    for baris in sorted(GEMPA, key=itemgetter(2, 3)):
        print(baris)
    print("-- magnitudo turun, kedalaman naik (dua langkah) --")
    langkah1 = sorted(GEMPA, key=itemgetter(3))
    langkah2 = sorted(langkah1, key=itemgetter(2), reverse=True)
    for baris in langkah2:
        print(baris)
    print("-- lambda dengan minus memberi hasil sama --")
    cara_lain = sorted(GEMPA, key=lambda r: (-r[2], r[3]))
    print("sama                 :", cara_lain == langkah2)
    print("-- terdalam dan terdangkal --")
    print("max kedalaman        :", max(GEMPA, key=itemgetter(3)))
    print("min kedalaman        :", min(GEMPA, key=itemgetter(3)))
    print("max magnitudo        :", max(GEMPA, key=itemgetter(2)))
    print("min magnitudo        :", min(GEMPA, key=itemgetter(2)))
    print("-- hanya nilainya --")
    kedalaman = list(map(itemgetter(3), GEMPA))
    print("kedalaman (km)       :", kedalaman)
    print("rata-rata (km)       :", sum(kedalaman) / len(kedalaman))
    print("-- jebakan: nilai tak sejenis --")
    campur = [("a", 1), ("b", None), ("c", 3)]
    try:
        sorted(campur, key=itemgetter(1))
    except TypeError as e:
        print("sorted(campur) error :", type(e).__name__)
        print("pesan                :", e)
    coba("max([], key=itemgetter(0))", lambda: max([], key=itemgetter(0)))


def percobaan_dict():
    """Percobaan 3: itemgetter pada daftar dict (APBN)."""
    print("== Percobaan 3: daftar dict ==")
    for baris in sorted(POS_APBN, key=itemgetter("realisasi")):
        print(baris)
    print("-- tiga kolom --")
    nama = list(map(itemgetter("pos"), POS_APBN))
    target = list(map(itemgetter("target"), POS_APBN))
    realisasi = list(map(itemgetter("realisasi"), POS_APBN))
    print("pos                  :", nama)
    print("target               :", target)
    print("realisasi            :", realisasi)
    capaian = list(map(operator.truediv, realisasi, target))
    for n, c in zip(nama, capaian):
        print(f"capaian {n:10}: {c * 100:6.1f} persen")
    print("-- terbesar dan terkecil --")
    print("realisasi terbesar   :", max(POS_APBN, key=itemgetter("realisasi"))["pos"])
    print("realisasi terkecil   :", min(POS_APBN, key=itemgetter("realisasi"))["pos"])
    print("-- diurutkan menurut capaian: itemgetter tidak cukup --")
    urut = sorted(POS_APBN, key=lambda d: d["realisasi"] / d["target"])
    print("urut capaian         :", [d["pos"] for d in urut])
    print("-- dict items --")
    anggaran = {"pendapatan": 2919.0, "belanja": 3383.7, "PNBP": 607.1}
    pasangan = list(anggaran.items())
    print("anggaran.items()     :", pasangan)
    print("urut menurut nilai   :", sorted(anggaran.items(), key=itemgetter(1)))
    print("urut menurut kunci   :", sorted(anggaran.items(), key=itemgetter(0)))
    print("max menurut nilai    :", max(anggaran.items(), key=itemgetter(1)))
    print("sorted(anggaran)     :", sorted(anggaran))
    print("jebakan: max(anggaran):", max(anggaran))
    print("benar: max(anggaran, key=anggaran.get):", max(anggaran, key=anggaran.get))


def percobaan_attrgetter():
    """Percobaan 4: attrgetter pada objek."""
    print("== Percobaan 4: attrgetter ==")
    paket = buat_paket()
    p = paket[0]
    print("jenis attrgetter     :", type(attrgetter("nilai")).__name__)
    print("attrgetter('nilai')  :", attrgetter("nilai")(p))
    print("p.nilai              :", p.nilai)
    print("dua atribut          :", attrgetter("nama", "nilai")(p))
    print("atribut bersarang    :", attrgetter("penyedia.kota")(p))
    print("p.penyedia.kota      :", p.penyedia.kota)
    print("dua bersarang        :", attrgetter("penyedia.nama", "penyedia.kota")(p))
    print("-- urut dan terbesar --")
    for x in sorted(paket, key=attrgetter("nilai"), reverse=True):
        print(x)
    print("-- instansi, lalu nilai turun (dua langkah) --")
    langkah1 = sorted(paket, key=attrgetter("nilai"), reverse=True)
    langkah2 = sorted(langkah1, key=attrgetter("instansi"))
    for x in langkah2:
        print(f"{x.instansi:8} {x.nilai:5} {x.nama}")
    print("-- peserta paling sedikit --")
    print("min peserta          :", min(paket, key=attrgetter("peserta")))
    print("max nilai            :", max(paket, key=attrgetter("nilai")))
    print("-- kota penyedia --")
    kota = list(map(attrgetter("penyedia.kota"), paket))
    print("kota                 :", kota)
    print("sama dengan lambda   :", kota == [x.penyedia.kota for x in paket])
    coba("attrgetter('harga')(p)", attrgetter("harga"), p)
    coba("attrgetter('penyedia.alamat')(p)", attrgetter("penyedia.alamat"), p)
    coba("attrgetter('nilai')(5)", attrgetter("nilai"), 5)
    coba("attrgetter(5)", attrgetter, 5)
    coba("attrgetter()", attrgetter)
    coba("attrgetter('')(p)", attrgetter(""), p)


def percobaan_methodcaller():
    """Percobaan 5: methodcaller memanggil metode bernama."""
    print("== Percobaan 5: methodcaller ==")
    atas = methodcaller("upper")
    print("jenis methodcaller   :", type(atas).__name__)
    print("upper                :", atas("apbn"))
    print("strip                :", methodcaller("strip")("  Rp 18.403  "))
    print("count('a')           :", methodcaller("count", "a")("anggaran"))
    print(
        "replace              :",
        methodcaller("replace", "Kab.", "Kabupaten")("Kab. Pacitan"),
    )
    print("split(',')           :", methodcaller("split", ",")("2919,3383,607"))
    print(
        "split dengan nama    :",
        methodcaller("split", ",", maxsplit=1)("2919,3383,607"),
    )
    print("pada list: count     :", methodcaller("count", 450)([450, 1200, 450]))
    print("-- pada deret teks --")
    wilayah = list(map(itemgetter(1), GEMPA))
    print("wilayah              :", wilayah)
    print("huruf besar          :", list(map(methodcaller("upper"), wilayah)))
    print(
        "awalan 'Pa'          :", list(map(methodcaller("startswith", "Pa"), wilayah))
    )
    print(
        "urut huruf kecil     :",
        sorted(["apel", "Jeruk", "anggur", "Banana"], key=methodcaller("lower")),
    )
    print(
        "baku: key=str.lower  :",
        sorted(["apel", "Jeruk", "anggur", "Banana"], key=str.lower),
    )
    print("urut biasa           :", sorted(["apel", "Jeruk", "anggur", "Banana"]))
    print("-- pada objek buatan sendiri --")
    paket = buat_paket()
    print("ringkas              :", list(map(methodcaller("ringkas"), paket)))
    print(
        "diskon 10 persen     :", list(map(methodcaller("setelah_diskon", 10), paket))
    )
    print("diskon 10 (nama)     :", methodcaller("setelah_diskon", persen=10)(paket[0]))
    print(
        "urut menurut diskon  :", sorted(paket, key=methodcaller("setelah_diskon", 50))
    )
    coba("methodcaller('terbang')('a')", methodcaller("terbang"), "a")
    coba("methodcaller('upper')(5)", methodcaller("upper"), 5)
    coba("methodcaller('count')('a')", methodcaller("count"), "a")
    coba("methodcaller(5)", methodcaller, 5)
    coba("methodcaller()", methodcaller)
    coba("methodcaller('upper')()", methodcaller("upper"))


def percobaan_tender():
    """Percobaan 6: ringkasan tender rekaan."""
    print("== Percobaan 6: ringkasan tender (rekaan) ==")
    paket = buat_paket()
    print("-- urut nilai turun --")
    for x in sorted(paket, key=attrgetter("nilai"), reverse=True):
        print(f"{x.nilai:5} juta | {x.peserta} peserta | {x.nama}")
    print("-- paket dengan satu peserta saja (tanda untuk diperiksa) --")
    for x in paket:
        if x.peserta == 1:
            print(x.ringkas(), "| nilai", x.nilai, "juta")
    print("-- total nilai per instansi --")
    total = {}
    for x in paket:
        total[x.instansi] = total.get(x.instansi, 0) + x.nilai
    for instansi, nilai in sorted(total.items(), key=itemgetter(1), reverse=True):
        print(f"{instansi:8}: {nilai} juta")
    print("-- penyedia yang menang lebih dari sekali --")
    menang = {}
    for x in paket:
        kunci = attrgetter("penyedia.nama")(x)
        menang[kunci] = menang.get(kunci, 0) + 1
    for nama, banyak in sorted(menang.items(), key=itemgetter(1), reverse=True):
        print(f"{nama:11}: {banyak} paket")
    print("Catatan: semua data di sini rekaan; pola hanyalah TANDA")
    print("untuk diperiksa, bukan bukti penyimpangan.")


def main():
    """Alur utama program."""
    percobaan_itemgetter()
    percobaan_urut()
    percobaan_dict()
    percobaan_attrgetter()
    percobaan_methodcaller()
    percobaan_tender()


if __name__ == "__main__":
    main()
