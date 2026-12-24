#!/usr/bin/env python3
"""Fungsi len() pada teks: menghitung karakter (code point).

Isi: len pada teks biasa, teks kosong, escape, indeks dan irisan,
huruf non-Latin, emoji, gabungan karakter, serta len pada list, tuple,
dict, set, range, dan kelas buatan sendiri dengan __len__.

Tema: lokasi gempa BMKG (kebumian), naskah Proklamasi (sejarah),
aksara dunia (bahasa).

Sumber dan label data (diakses 17 Des 2026):
- Lokasi gempa: daftar BMKG M 5,0+ 8-10 Des 2026, parameter awal
  (laman BMKG dan Stasiun Klimatologi NTB). Penulisan lokasi apa adanya.
  Jarak dalam kilometer (km).
- Laporan gempa dirasakan 9 Des 2026 (bmkg.go.id): satu kalimat.
- Kalimat pertama naskah Proklamasi 17 Agustus 1945, versi ketikan,
  ejaan lama (detik.com dan jawapos.com).
- Nama Indonesia dalam beberapa aksara dan lima aksara dasar
  Hanacaraka: data contoh rekaan.
- Lebar layar 40 karakter: angka rekaan untuk latihan.
"""

import statistics

LEBAR_LAYAR = 40  # karakter, data rekaan

PROKLAMASI = "Kami bangsa Indonesia dengan ini menjatakan " "Kemerdekaan Indonesia."

LAPORAN_BMKG = "Pusat gempa berada di laut 82 km Selatan Tanggamus."

LOKASI = (
    "31 km BaratLaut PULAUPANJANG-NTB",
    "71 km TimurLaut MALUKUBRTDAYA",
    "138 km BaratDaya MALUKUTENGGARA",
    "270 km BaratLaut TAHUNA-KEP.SANGIHE-SULUT",
    "87 km Tenggara PACITAN-JATIM",
    "35 km TimurLaut MBAY-NAGEKEO-NTT",
)

AKSARA = (
    ("Latin", "Indonesia"),
    ("Katakana (Jepang)", "インドネシア"),
    ("Arab", "إندونيسيا"),
    ("Han (Mandarin)", "印度尼西亚"),
    ("Hanacaraka (Jawa)", "ꦲꦤꦕꦫꦏ"),
    ("Devanagari (Hindi)", "इंडोनेशिया"),
)


class Rak:
    """Rak sederhana: len(rak) mengikuti banyaknya isi."""

    def __init__(self, isi):
        """Simpan salinan isi sebagai list."""
        self._isi = list(isi)

    def __len__(self):
        """Banyak isi rak."""
        return len(self._isi)


class RakRusak:
    """Kelas dengan __len__ yang salah (mengembalikan angka negatif)."""

    def __len__(self):
        """Mengembalikan nilai yang tidak sah."""
        return -1


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, IndexError, OverflowError) as e:
        print(f"{label:34} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:34} -> {hasil!r}")


def lapor(label, teks):
    """Cetak panjang teks (karakter) beserta isinya dalam bentuk repr."""
    print(f"{label:22}: {len(teks):3} karakter | {teks!r}")


def ubah_huruf(teks):
    """Coba mengubah karakter pertama teks (ditolak: teks immutable)."""
    teks[0] = "G"


def percobaan_dasar():
    """Percobaan 1: len() pada teks sederhana."""
    print("== Percobaan 1: len() dasar ==")
    lapor("kata", "halo")
    lapor("teks kosong", "")
    lapor("satu spasi", " ")
    lapor("tiga spasi", "   ")
    lapor("dua huruf, satu spasi", "a b")
    lapor("tab di tengah", "a\tb")
    lapor("baris baru di tengah", "a\nb")
    lapor("garis miring ganda", "a\\b")
    lapor("tanda kutip", 'a"b')
    lapor("angka sebagai teks", "2026")
    lapor("Proklamasi", PROKLAMASI)
    lapor("laporan BMKG", LAPORAN_BMKG)
    print("jenis hasil len      :", type(len("halo")).__name__)
    print("len('halo') + 1       :", len("halo") + 1)
    print("-- len pada angka yang diubah jadi teks --")
    print("len(str(2026))       :", len(str(2026)), "digit")
    print("len(str(-5))         :", len(str(-5)), "karakter")
    print("len(str(3.14))       :", len(str(3.14)), "karakter")
    print("len(str(2 ** 100))   :", len(str(2**100)), "digit")


def percobaan_indeks():
    """Percobaan 2: len() bersama indeks dan irisan."""
    print("== Percobaan 2: len(), indeks, dan irisan ==")
    teks = "gempa"
    print("teks                 :", teks)
    print("len(teks)            :", len(teks), "karakter")
    print("indeks terakhir      :", len(teks) - 1)
    print("teks[len(teks) - 1]  :", teks[len(teks) - 1])
    print("teks[-1]             :", teks[-1])
    print("teks[:len(teks)]     :", teks[: len(teks)])
    print("teks[len(teks):]     :", repr(teks[len(teks) :]))
    print("teks[2:100]          :", teks[2:100])
    print("len(teks[1:4])       :", len(teks[1:4]), "karakter")
    print("len(teks[::2])       :", len(teks[::2]), "karakter")
    print("len(teks[::-1])      :", len(teks[::-1]), "karakter")
    print("len(teks * 3)        :", len(teks * 3), "karakter")
    print("len(teks + teks)     :", len(teks + teks), "karakter")
    a, b = "gempa", "bumi"
    print("len(a + b)           :", len(a + b), "karakter")
    print("len(a) + len(b)      :", len(a) + len(b), "karakter")
    print("sama?                :", len(a + b) == len(a) + len(b))
    coba("teks[len(teks)]", lambda: teks[len(teks)])
    coba("teks[-6]", lambda: teks[-6])
    coba("ubah teks[0]", ubah_huruf, teks)
    print("teks sesudah         :", teks)


def percobaan_gempa():
    """Percobaan 3: panjang lokasi gempa BMKG."""
    print("== Percobaan 3: lokasi gempa ==")
    print("batas layar          :", LEBAR_LAYAR, "karakter")
    for lokasi in LOKASI:
        muat = len(lokasi) <= LEBAR_LAYAR
        print(f"{len(lokasi):3} karakter | muat: {muat!s:5} | {lokasi}")
    terpanjang = max(LOKASI, key=len)
    terpendek = min(LOKASI, key=len)
    print("terpanjang           :", len(terpanjang), "karakter")
    print("                      ", terpanjang)
    print("terpendek            :", len(terpendek), "karakter")
    print("                      ", terpendek)
    print("banyak lokasi        :", len(LOKASI), "lokasi")
    print("total karakter       :", sum(map(len, LOKASI)), "karakter")
    rata = statistics.fmean(map(len, LOKASI))
    print("rata-rata panjang    :", round(rata, 2), "karakter")
    print("median panjang       :", statistics.median(map(len, LOKASI)))
    print("laporan BMKG         :", len(LAPORAN_BMKG), "karakter")


def percobaan_aksara():
    """Percobaan 4: nama Indonesia dalam aksara dunia."""
    print("== Percobaan 4: aksara dunia ==")
    for nama, teks in AKSARA:
        print(f"{nama:20}: {len(teks):2} karakter | {teks}")


def percobaan_unicode():
    """Percobaan 5: emoji dan gabungan karakter."""
    print("== Percobaan 5: emoji dan gabungan karakter ==")
    gunung = "\U0001f30b"
    bendera = "\U0001f1ee\U0001f1e9"
    keluarga = "\U0001f468\u200d\U0001f469\u200d\U0001f467"
    e_utuh = "\u00e9"
    e_pisah = "e\u0301"
    print("gunung api           :", gunung, "->", len(gunung), "karakter")
    print("bendera              :", bendera, "->", len(bendera), "karakter")
    print("keluarga             :", keluarga, "->", len(keluarga), "karakter")
    print("e utuh               :", e_utuh, "->", len(e_utuh), "karakter")
    print("e + aksen terpisah   :", e_pisah, "->", len(e_pisah), "karakter")
    print("e_utuh == e_pisah    :", e_utuh == e_pisah)
    kata_utuh = "caf\u00e9"
    kata_pisah = "cafe\u0301"
    print("kata utuh            :", kata_utuh, "->", len(kata_utuh), "karakter")
    print("kata terpisah        :", kata_pisah, "->", len(kata_pisah), "karakter")
    print("-- repr menampakkan yang tersembunyi --")
    print("repr(keluarga)       :", repr(keluarga))
    print("repr(e_pisah)        :", repr(e_pisah))
    print("repr(bendera)        :", repr(bendera))


def percobaan_kosong():
    """Percobaan 6: teks kosong, spasi saja, dan pemeriksaan kosong."""
    print("== Percobaan 6: teks kosong ==")
    contoh = ("", " ", "   ", "\n", "0", "None", "a")
    for teks in contoh:
        print(f"{teks!r:8} | panjang {len(teks)} | bool {bool(teks)}")
    print("-- dua cara memeriksa kosong --")
    for teks in ("", "gempa"):
        cara1 = not teks
        cara2 = len(teks) == 0
        print(f"{teks!r:8} | not teks: {cara1} | len == 0: {cara2}")
    isian = "   "
    print("-- isian berisi spasi saja --")
    print("isian                :", repr(isian))
    print("not isian            :", not isian)
    print("len(isian)           :", len(isian), "karakter")


def percobaan_wadah():
    """Percobaan 7: len() pada selain teks, dan error-nya."""
    print("== Percobaan 7: len() pada wadah lain ==")
    gempa = {
        "magnitudo": 5.3,
        "kedalaman_km": 10,
        "wilayah": "Pulau Panjang",
    }
    print("list lokasi          :", len(list(LOKASI)), "elemen")
    print("tuple lokasi         :", len(LOKASI), "elemen")
    print("dict gempa           :", len(gempa), "pasangan")
    print("kunci kembar         :", len({"a": 1, "a": 2}), "pasangan")
    print("set {1, 1, 2}        :", len({1, 1, 2}), "elemen")
    print("set('anggaran')      :", len(set("anggaran")), "elemen")
    print("range(1, 11)         :", len(range(1, 11)), "angka")
    print("range(10, 0, -3)     :", len(range(10, 0, -3)), "angka")
    print("range(5, 5)          :", len(range(5, 5)), "angka")
    print("range(10 ** 12)      :", len(range(10**12)), "angka")
    print("tuple dan list kosong:", len(()), len([]))
    print("Rak buatan sendiri   :", len(Rak(LOKASI)), "isi")
    kata = ["gempa", "bumi"]
    print("list dua kata        :", len(kata), "elemen")
    print("len tiap kata        :", [len(k) for k in kata])
    coba("len(2026)", len, 2026)
    coba("len(3.14)", len, 3.14)
    coba("len(True)", len, True)
    coba("len(None)", len, None)
    coba("len(generator)", len, (x for x in "ab"))
    coba("len(map(...))", len, map(str, [1, 2]))
    coba("len()", len)
    coba("len('a', 'b')", len, "a", "b")
    coba("len(obj='abc')", len, obj="abc")
    coba("len(range(10 ** 20))", lambda: len(range(10**20)))
    coba("len(RakRusak())", len, RakRusak())


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_indeks()
    percobaan_gempa()
    percobaan_aksara()
    percobaan_unicode()
    percobaan_kosong()
    percobaan_wadah()


if __name__ == "__main__":
    main()
