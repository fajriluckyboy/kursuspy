#!/usr/bin/env python3
"""Memecah teks menjadi daftar: split, rsplit, splitlines.

Isi: split tanpa argumen (ruang kosong), split dengan pemisah (potongan
kosong), batas pemecahan pada split dan rsplit, argumen bernama,
mengurai data berpemisah koma, memecah jalur berkas, menghitung kata,
memasangkan nama dan nilai, splitlines (aneka akhir baris dan
keepends), serta error.

Tema: cuaca (suhu Celsius dan Kelvin), sistem berkas, bahasa dan
astronomi (jarak planet), log server.

Sumber dan label data: seluruh teks adalah data contoh rekaan. Jarak
rata-rata planet ke Matahari (juta km) dibulatkan, PERKIRAAN, tidak
dicek ulang lewat web. 1 AU = 149.597.870,7 km (nilai tepat menurut
definisi IAU 2012, pengetahuan umum).
"""

import os

PROKLAMASI = "Kami bangsa Indonesia dengan ini menjatakan " "Kemerdekaan Indonesia."

PLANET = "Merkurius 57.9 Venus 108.2 Bumi 149.6 Mars 227.9"
AU_KM = 149_597_870.7  # kilometer, nilai tepat menurut definisi

STASIUN = (
    "Bandung,25.4,82,Berawan",
    "Jakarta,32.5,78,Cerah",
    "Medan,,90,Hujan",
    "Surabaya,31.0,abc,Cerah",
    "Makassar,29.8,70",
    "Padang,26.1,88,Hujan,Petir",
    "",
)

JALUR = (
    "/data/data/com.termux/files/home/laporan.final.txt",
    "/data/data/com.termux/files/home/catatan",
    "/data/data/com.termux/files/home/.bashrc",
    "laporan.txt",
)

LOG = (
    "08:15:02 | INFO | layanan mulai\n"
    "08:15:09 | WARN | memori 91 persen\n"
    "08:16:44 | ERROR | disk penuh | kode=507\n"
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:30} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:30} -> {ascii(hasil)}")


def tampil(label, nilai):
    """Cetak label dan nilai dalam bentuk ascii (karakter tersembunyi
    terlihat)."""
    print(f"{label:30}: {ascii(nilai)}")


def baca_stasiun(baris):
    """Pecah baris cuaca: kota, suhu (C), kelembapan (persen), kondisi."""
    kota, suhu, lembap, kondisi = baris.split(",")
    return kota, float(suhu), int(lembap), kondisi


def bagi_dua(teks):
    """Bongkar teks menjadi tepat dua kata."""
    kiri, kanan = teks.split()
    return kiri, kanan


def percobaan_tanpa_argumen():
    """Percobaan 1: split() tanpa argumen."""
    print("== Percobaan 1: split() tanpa argumen ==")
    contoh = (
        "gempa kuat di laut",
        "  gempa    kuat  ",
        "a\tb\nc",
        "satu\r\ndua",
        "",
        "   ",
        "a\u00a0b",
        "a\u3000b",
        "a\u200bb",
    )
    for teks in contoh:
        hasil = teks.split()
        print(f"{ascii(teks):26} -> {len(hasil)} potongan {ascii(hasil)}")
    print("-- jenis hasil dan teks asli --")
    teks = "gempa kuat"
    hasil = teks.split()
    print("jenis hasil            :", type(hasil).__name__)
    print("jenis elemen           :", type(hasil[0]).__name__)
    print("teks sesudah           :", repr(teks))


def percobaan_pemisah():
    """Percobaan 2: split dengan pemisah."""
    print("== Percobaan 2: split(pemisah) ==")
    kasus = (
        ("a,b,c", ","),
        ("a,,b", ","),
        (",a,", ","),
        (",", ","),
        ("", ","),
        ("a", ","),
        ("a,b", ";"),
        ("a,B,c", "b"),
        ("tahu | tempe | oncom", " | "),
        ("aaa", "aa"),
        ("a  b", " "),
    )
    for teks, pemisah in kasus:
        hasil = teks.split(pemisah)
        cocok = len(hasil) == teks.count(pemisah) + 1
        print(
            f"{ascii(teks):24} sep {ascii(pemisah):7} -> "
            f"{len(hasil)} {ascii(hasil)}"
        )
        print(f"{'':24} jumlah = count + 1: {cocok}")
    print("-- pemisah kosong dan None --")
    coba("'a,b'.split('')", "a,b".split, "")
    coba("'a b'.split(None)", "a b".split, None)
    print("-- split(' ') lawan split() --")
    kata = "gempa  kuat"
    tampil("'gempa  kuat'.split(' ')", kata.split(" "))
    tampil("'gempa  kuat'.split()", kata.split())


def percobaan_batas():
    """Percobaan 3: maxsplit, rsplit, dan argumen bernama."""
    print("== Percobaan 3: maxsplit dan rsplit ==")
    teks = "a,b,c,d"
    print("teks                   :", teks)
    print("-- split --")
    for n in (-1, 0, 1, 2, 3, 10):
        hasil = teks.split(",", n)
        print(f"maxsplit {n:3} -> {len(hasil)} potongan {hasil}")
    print("-- rsplit --")
    for n in (-1, 0, 1, 2):
        hasil = teks.rsplit(",", n)
        print(f"maxsplit {n:3} -> {len(hasil)} potongan {hasil}")
    print("split == rsplit tanpa batas:", teks.split(",") == teks.rsplit(","))
    print("-- tanpa pemisah (None) dengan batas --")
    kotor = "  gempa   kuat   di   laut  "
    tampil("kotor", kotor)
    tampil("split(None, 1)", kotor.split(None, 1))
    tampil("rsplit(None, 1)", kotor.rsplit(None, 1))
    tampil("split(maxsplit=1)", kotor.split(maxsplit=1))
    print("-- argumen bernama --")
    tampil("split(sep=',', maxsplit=1)", teks.split(sep=",", maxsplit=1))
    tampil("rsplit(sep=',', maxsplit=1)", teks.rsplit(sep=",", maxsplit=1))
    print("-- baris log dengan sekat --")
    baris = "08:16:44 | ERROR | disk penuh | kode=507"
    tampil("split(' | ', 2)", baris.split(" | ", 2))
    tampil("rsplit(' | ', 1)", baris.rsplit(" | ", 1))


def percobaan_stasiun():
    """Percobaan 4: data berpemisah koma."""
    print("== Percobaan 4: data cuaca berpemisah koma ==")
    for baris in STASIUN:
        potongan = baris.split(",")
        print(f"{baris!r:30} -> {len(potongan)} potongan")
        coba("   baca_stasiun", baca_stasiun, baris)
    print("-- hasil yang berhasil, dengan satuan --")
    for baris in STASIUN[:2]:
        kota, celsius, lembap, kondisi = baca_stasiun(baris)
        kelvin = celsius + 273.15
        print(f"{kota:10} {celsius:5.1f} °C = {kelvin:6.2f} K")
        print(f"{'':10} kelembapan {lembap} persen, {kondisi}")
    print("-- kunci=nilai: pecah di tanda sama dengan --")
    for baris in ("lebar=80", "judul=a=b", "kosong=", "tanpa tanda", "=nilai"):
        print(f"{baris!r:14} split('=')   : {ascii(baris.split('='))}")
        print(f"{'':14} split('=', 1): {ascii(baris.split('=', 1))}")


def percobaan_jalur():
    """Percobaan 5: memecah jalur berkas."""
    print("== Percobaan 5: jalur berkas ==")
    for jalur in JALUR:
        print(jalur)
        tampil("   split('/')", jalur.split("/"))
        bagian = jalur.rsplit("/", 1)
        tampil("   rsplit('/', 1)", bagian)
        nama = bagian[-1]
        tampil("   nama berkas", nama)
        tampil("   nama.rsplit('.', 1)", nama.rsplit(".", 1))
        tampil("   os.path.splitext(nama)", os.path.splitext(nama))
        print("   jumlah '/' + 1       :", jalur.count("/") + 1)


def percobaan_kata():
    """Percobaan 6: menghitung kata dan memasangkan nama dengan nilai."""
    print("== Percobaan 6: kata dan pasangan ==")
    kata = PROKLAMASI.split()
    print("kalimat                :", PROKLAMASI)
    print("jumlah karakter        :", len(PROKLAMASI), "karakter")
    print("jumlah kata            :", len(kata), "kata")
    print("daftar kata            :", kata)
    print("kata terpanjang        :", max(kata, key=len))
    jumlah = 0
    for k in kata:
        if k == "Indonesia":
            jumlah += 1
    print("'Indonesia' di daftar  :", jumlah, "kali")
    print("count('Indonesia')     :", PROKLAMASI.count("Indonesia"), "kali")
    print("-- spasi berlebih --")
    kotor = "gempa    kuat   di   laut"
    print("kotor                  :", repr(kotor))
    print("split()                :", kotor.split())
    print("jumlah kata            :", len(kotor.split()), "kata")
    print("-- memasangkan nama dan jarak planet --")
    potongan = PLANET.split()
    nama = potongan[0::2]
    jarak = potongan[1::2]
    print("potongan               :", potongan)
    print("nama                   :", nama)
    print("jarak (teks)           :", jarak)
    for indeks in range(len(nama)):
        juta_km = float(jarak[indeks])
        au = juta_km * 1_000_000 / AU_KM
        print(f"{nama[indeks]:10} {juta_km:6.1f} juta km = {au:.3f} AU")


def percobaan_baris():
    """Percobaan 7: splitlines lawan split('\\n')."""
    print("== Percobaan 7: splitlines ==")
    kasus = (
        "a\nb\nc",
        "a\nb\nc\n",
        "a\n\nb",
        "\n",
        "",
        "a\r\nb",
        "a\rb",
        "a\x0bb",
        "a\u2028b",
        "a\u0085b",
    )
    for teks in kasus:
        a = teks.splitlines()
        b = teks.split("\n")
        print(ascii(teks))
        print(f"   splitlines : {len(a)} {ascii(a)}")
        print(f"   split('\\n') : {len(b)} {ascii(b)}")
    print("-- keepends --")
    teks = "a\nb\r\nc"
    tampil("splitlines()", teks.splitlines())
    tampil("splitlines(True)", teks.splitlines(True))
    tampil("splitlines(keepends=True)", teks.splitlines(keepends=True))
    print("-- mengurai log server --")
    print("jumlah baris           :", len(LOG.splitlines()), "baris")
    print("split('\\n')            :", len(LOG.split("\n")), "potongan")
    for baris in LOG.splitlines():
        waktu, level, pesan = baris.split(" | ", 2)
        print(f"{waktu} WIB | {level:5} | {pesan}")


def percobaan_error():
    """Percobaan 8: salah argumen dan salah pembongkaran."""
    print("== Percobaan 8: error ==")
    teks = "a,b"
    coba("split(5)", teks.split, 5)
    coba("split(b',')", teks.split, b",")
    coba("split((',',))", teks.split, (",",))
    coba("split(sep=5)", teks.split, sep=5)
    coba("split(',', 1.5)", teks.split, ",", 1.5)
    coba("split(',', 'x')", teks.split, ",", "x")
    coba("split(',', maxsplit='1')", teks.split, ",", maxsplit="1")
    coba("split(',', 1, 2)", teks.split, ",", 1, 2)
    coba("rsplit('')", teks.rsplit, "")
    coba("rsplit(5)", teks.rsplit, 5)
    coba("splitlines(1, 2)", teks.splitlines, 1, 2)
    coba("splitlines('x')", teks.splitlines, "x")
    coba("splitlines(2)", teks.splitlines, 2)
    coba("b'a b'.split()", b"a b".split)
    coba("(5).split()", lambda: (5).split())
    print("-- membongkar dengan jumlah salah --")
    coba("bagi_dua('a b')", bagi_dua, "a b")
    coba("bagi_dua('a')", bagi_dua, "a")
    coba("bagi_dua('a b c')", bagi_dua, "a b c")
    coba("bagi_dua('')", bagi_dua, "")


def main():
    """Alur utama program."""
    percobaan_tanpa_argumen()
    percobaan_pemisah()
    percobaan_batas()
    percobaan_stasiun()
    percobaan_jalur()
    percobaan_kata()
    percobaan_baris()
    percobaan_error()


if __name__ == "__main__":
    main()
