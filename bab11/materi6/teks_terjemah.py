#!/usr/bin/env python3
"""Menukar dan membuang karakter dengan maketrans dan translate.

Isi: bentuk tabel, penukaran serentak, karakter siluman, karakter
kendali, penyeragaman tanda baca, sandi geser, jebakan, dan error.

Tema: biologi molekuler, telekomunikasi, log, dan persandian.

Label data: seluruh data adalah data contoh rekaan.
"""

HURUF = "abcdefghijklmnopqrstuvwxyz"

TABEL_DNA = str.maketrans("ATGC", "TACG")

TABEL_SILUMAN = str.maketrans("", "", "\u200b\u200c\u200d\u00ad\ufeff")

TABEL_TELEPON = str.maketrans("", "", " -().")

TABEL_TANDA = str.maketrans(
    {
        "\u201c": '"',
        "\u201d": '"',
        "\u2018": "'",
        "\u2019": "'",
        "\u2013": "-",
        "\u2014": "-",
        "\u2026": "...",
        "\u00bd": "1/2",
    }
)


def coba(label, fungsi, *argumen):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def buat_sandi(geser):
    """Buat tabel sandi geser untuk huruf a-z dan A-Z."""
    langkah = geser % len(HURUF)
    tujuan = HURUF[langkah:] + HURUF[:langkah]
    return str.maketrans(
        HURUF + HURUF.upper(),
        tujuan + tujuan.upper(),
    )


def buat_tabel_kendali():
    """Buat tabel pembuang karakter kendali selain tab dan baris baru."""
    tabel = {}
    for kode in range(32):
        tabel[kode] = None
    tabel[127] = None
    del tabel[ord("\t")]
    del tabel[ord("\n")]
    return tabel


def percobaan_tabel():
    """Percobaan 1: tiga bentuk maketrans dan isi tabelnya."""
    print("== Percobaan 1: bentuk tabel ==")
    coba("satu argumen", str.maketrans, {"a": "1", "b": None})
    coba("dua argumen", str.maketrans, "abc", "xyz")
    coba("tiga argumen", str.maketrans, "ab", "xy", "!?")
    coba("ord('a')", ord, "a")
    coba("chr(120)", chr, 120)


def percobaan_tukar():
    """Percobaan 2: replace berantai lawan translate."""
    print("== Percobaan 2: menukar ==")
    teks = "AB BA"
    berantai = teks.replace("A", "B").replace("B", "A")
    serentak = teks.translate(str.maketrans("AB", "BA"))
    print("teks asli       :", teks)
    print("replace berantai:", berantai)
    print("translate       :", serentak)
    untai = "ATGCGTAC"
    pasangan = untai.translate(TABEL_DNA)
    print("untai DNA       :", untai)
    print("komplemen       :", pasangan)
    print("komplemen balik :", pasangan[::-1])
    print("panjang         :", len(untai), "basa")


def percobaan_siluman():
    """Percobaan 3: membuang karakter yang tidak tampak."""
    print("== Percobaan 3: karakter siluman ==")
    kotor = "Ban\u200bdung\u00ad\ufeff"
    bersih = kotor.translate(TABEL_SILUMAN)
    print("tampilan kotor  :", kotor)
    print("isi kotor       :", ascii(kotor))
    print("isi bersih      :", ascii(bersih))
    print("panjang         :", len(kotor), "->", len(bersih), "code point")
    print("sama 'Bandung'  :", kotor == "Bandung", "->", bersih == "Bandung")
    keluarga = "\U0001f468\u200d\U0001f469\u200d\U0001f467"
    pecah = keluarga.translate(TABEL_SILUMAN)
    print("emoji sebelum   :", keluarga, len(keluarga), "code point")
    print("emoji sesudah   :", pecah, len(pecah), "code point")


def percobaan_kendali():
    """Percobaan 4: membersihkan baris log dari karakter kendali."""
    print("== Percobaan 4: karakter kendali ==")
    log = "login\x1b[31m gagal\x00\x07\tkode 401\n"
    bersih = log.translate(buat_tabel_kendali())
    print("sebelum :", ascii(log))
    print("sesudah :", ascii(bersih))


def percobaan_seragam():
    """Percobaan 5: menyeragamkan tanda baca dan nomor telepon."""
    print("== Percobaan 5: penyeragaman ==")
    kutipan = "\u201cSuhu\u201d naik \u00bd derajat\u2026 \u2014 catat"
    print("sebelum :", kutipan)
    print("sesudah :", kutipan.translate(TABEL_TANDA))
    nomor = "+62 (812) 0000-1234"
    print("telepon :", nomor, "->", nomor.translate(TABEL_TELEPON))


def percobaan_sandi():
    """Percobaan 6: sandi geser dan ROT13."""
    print("== Percobaan 6: sandi geser ==")
    pesan = "Rapat Jam 9, Ruang B!"
    sandi = pesan.translate(buat_sandi(3))
    print("asli          :", pesan)
    print("geser 3       :", sandi)
    print("geser -3      :", sandi.translate(buat_sandi(-3)))
    rot13 = buat_sandi(13)
    sekali = pesan.translate(rot13)
    print("ROT13 sekali  :", sekali)
    print("ROT13 dua kali:", sekali.translate(rot13))


def percobaan_jebakan():
    """Percobaan 7: perilaku yang mudah mengecoh."""
    print("== Percobaan 7: jebakan ==")
    coba("kamus tanpa maketrans", "banana".translate, {"a": "o"})
    coba("kamus lewat maketrans", "banana".translate, str.maketrans({"a": "o"}))
    coba("kunci asal kembar", "aaa".translate, str.maketrans("aa", "bc"))
    coba("tukar sekaligus buang", "abc".translate, str.maketrans("a", "x", "a"))
    coba("teks kosong", "".translate, TABEL_DNA)
    coba("DNA huruf kecil", "atgc".translate, TABEL_DNA)


def percobaan_error():
    """Percobaan 8: tabel atau argumen yang salah."""
    print("== Percobaan 8: error ==")
    coba("panjang tak sama", str.maketrans, "abc", "de")
    coba("kunci dua huruf", str.maketrans, {"ab": "x"})
    coba("satu teks saja", str.maketrans, "abc")
    coba("kunci float", str.maketrans, {1.5: "x"})
    coba("tujuan None", str.maketrans, "a", None)
    coba("translate kosong", "a".translate)
    coba("tabel angka", "a".translate, 5)
    coba("nilai float", "a".translate, {97: 1.5})
    coba("nomor terlalu besar", "a".translate, {97: 0x110000})


def main():
    """Alur utama program."""
    percobaan_tabel()
    percobaan_tukar()
    percobaan_siluman()
    percobaan_kendali()
    percobaan_seragam()
    percobaan_sandi()
    percobaan_jebakan()
    percobaan_error()


if __name__ == "__main__":
    main()
