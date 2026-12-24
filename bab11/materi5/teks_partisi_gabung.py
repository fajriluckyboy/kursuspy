#!/usr/bin/env python3
"""Memecah tiga bagian dan menggabung: partition, rpartition, join.

Isi: partition dan rpartition (pemisah pertama dan terakhir, pemisah
tidak ada, pemisah panjang), pasangan kunci=nilai lawan split(sep, 1),
alamat surel dan ekstensi berkas, urai alamat web (beserta batasnya),
join (daftar, tuple, kamus, teks, daftar kosong), pulang-pergi dengan
split, merapikan spasi (split lalu join), menyusun baris CSV, baris
tabel, dan jalur berkas, serta error.

Tema: konfigurasi, web dan surel, cuaca (suhu Celsius dan Kelvin),
sistem berkas.

Sumber dan label data: seluruh teks adalah data contoh rekaan (domain
cadangan example.com). Konversi suhu: K = C + 273,15 (pengetahuan
umum).
"""

import os

KASUS_PARTISI = (
    ("a=b", "="),
    ("a=b=c", "="),
    ("a=", "="),
    ("=b", "="),
    ("ab", "="),
    ("", "="),
    ("=", "="),
    ("a--b--c", "--"),
    ("aaa", "aa"),
    ("Gempa", "g"),
)

BARIS_KONFIG = (
    "lebar=80",
    "judul=a=b",
    "kosong=",
    "tanpa tanda",
    "=nilai",
    "  warna = biru  ",
    "",
)

SUREL = (
    "budi@example.com",
    "siti.n@mail.example.com",
    "a@b@example.com",
    "tanpa-at",
    "@example.com",
    "budi@",
)

NAMA_BERKAS = (
    "laporan.final.txt",
    "arsip.tar.gz",
    "catatan",
    ".bashrc",
    "foto.",
    "a.b",
)

ALAMAT = (
    "https://example.com/halaman?id=5&lang=id",
    "http://example.com",
    "https://example.com/",
    "example.com/halaman",
    "https://example.com?x=1",
    "ftp://example.com/berkas",
)

STASIUN = (
    ("Bandung", 25.4, 82, "Berawan"),
    ("Jakarta", 32.5, 78, "Cerah"),
    ("Medan", 31.2, 90, "Hujan"),
)

KALIMAT = (
    "gempa    kuat   di   laut",
    "  awal dan akhir  ",
    "a     b",
    "a\u00a0\u00a0b",
    "a\u200b  b",
    "a\tb\nc",
    "",
)

JALUR = (
    "/data/data/com.termux/files/home/laporan.txt",
    "data/laporan.txt",
    "laporan.txt",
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
    """Cetak label dan nilai dalam bentuk ascii."""
    print(f"{label:30}: {ascii(nilai)}")


def baca_pasangan(baris):
    """Baca kunci=nilai lewat partition; ValueError bila bentuk salah."""
    kunci, tanda, nilai = baris.partition("=")
    if not tanda:
        raise ValueError(f"tidak ada '=': {baris!r}")
    kunci = kunci.strip()
    if not kunci:
        raise ValueError(f"kunci kosong: {baris!r}")
    return kunci, nilai.strip()


def baca_pasangan_split(baris):
    """Baca kunci=nilai lewat split(sep, 1), tanpa pemeriksaan lain."""
    kunci, nilai = baris.split("=", 1)
    return kunci.strip(), nilai.strip()


def pecah_surel(teks):
    """Pecah alamat surel di '@' terakhir; ValueError bila bentuk salah."""
    lokal, tanda, domain = teks.rpartition("@")
    if not tanda:
        raise ValueError(f"tidak ada '@': {teks!r}")
    if not lokal or not domain:
        raise ValueError(f"bagian kosong: {teks!r}")
    return lokal, domain


def ekstensi(nama):
    """Ekstensi di titik terakhir; teks kosong bila tidak ada."""
    depan, titik, belakang = nama.rpartition(".")
    if not titik or not depan or not belakang:
        return ""
    return belakang


def urai_alamat(alamat):
    """Urai alamat web sederhana menjadi (skema, host, jalur, query)."""
    skema, pemisah, sisa = alamat.partition("://")
    if not pemisah:
        raise ValueError(f"tidak ada skema: {alamat!r}")
    host, garis, sisa = sisa.partition("/")
    jalur, tanda, query = sisa.partition("?")
    return skema, host, garis + jalur, query


def rapikan_loop(teks):
    """Rapikan spasi dengan replace berulang (cara Sub-materi 4)."""
    while "  " in teks:
        teks = teks.replace("  ", " ")
    return teks.strip()


def rapikan_join(teks):
    """Rapikan spasi dengan split lalu join."""
    return " ".join(teks.split())


def baris_csv(kota, celsius, lembap, kondisi):
    """Susun satu baris CSV sederhana dari empat nilai."""
    return ",".join([kota, str(celsius), str(lembap), kondisi])


def baris_tabel(kota, celsius, lembap, kondisi):
    """Susun satu baris tabel berpemisah garis tegak (suhu dan Kelvin)."""
    kelvin = celsius + 273.15
    kolom = [
        kota.ljust(8),
        f"{celsius:5.1f} °C",
        f"{kelvin:6.2f} K",
        f"{lembap:3d} %",
        kondisi,
    ]
    return " | ".join(kolom)


def percobaan_partisi():
    """Percobaan 1: partition dan rpartition."""
    print("== Percobaan 1: partition dan rpartition ==")
    for teks, sep in KASUS_PARTISI:
        print(f"{ascii(teks)} dengan {ascii(sep)}")
        print(f"   partition : {ascii(teks.partition(sep))}")
        print(f"   rpartition: {ascii(teks.rpartition(sep))}")
        print(f"   split     : {ascii(teks.split(sep))}")
    print("-- jenis hasil --")
    hasil = "a=b".partition("=")
    print("jenis                  :", type(hasil).__name__)
    print("jumlah elemen          :", len(hasil), "elemen")
    print("-- dibongkar ke tiga variabel --")
    sebelum, pemisah, sesudah = "kunci=nilai".partition("=")
    print("sebelum                :", repr(sebelum))
    print("pemisah                :", repr(pemisah))
    print("sesudah                :", repr(sesudah))
    print("-- bagian tengah menandai ketemu atau tidak --")
    for teks in ("kosong=", "kosong"):
        print(f"{teks!r:10} -> {ascii(teks.partition('='))}")
    print("-- dirakit kembali --")
    for teks, sep in KASUS_PARTISI:
        a = "".join(teks.partition(sep)) == teks
        b = "".join(teks.rpartition(sep)) == teks
        print(f"{ascii(teks):10} partition: {a} | rpartition: {b}")


def percobaan_pasangan():
    """Percobaan 2: kunci=nilai lewat partition lawan split(sep, 1)."""
    print("== Percobaan 2: kunci=nilai ==")
    for baris in BARIS_KONFIG:
        print(ascii(baris))
        coba("   partition", baca_pasangan, baris)
        coba("   split('=', 1)", baca_pasangan_split, baris)


def percobaan_surel_berkas():
    """Percobaan 3: alamat surel dan nama berkas."""
    print("== Percobaan 3: surel dan nama berkas ==")
    print("-- surel --")
    for teks in SUREL:
        print(f"{teks!r:26} partition : {ascii(teks.partition('@'))}")
        print(f"{'':26} rpartition: {ascii(teks.rpartition('@'))}")
        coba("   pecah_surel", pecah_surel, teks)
    print("-- ekstensi berkas --")
    for nama in NAMA_BERKAS:
        sisa = os.path.splitext(nama)
        print(f"{nama!r:20} rpartition('.'): {ascii(nama.rpartition('.'))}")
        print(f"{'':20} ekstensi(): {ekstensi(nama)!r}")
        print(f"{'':20} splitext  : {sisa}")


def percobaan_alamat():
    """Percobaan 4: mengurai alamat web."""
    print("== Percobaan 4: urai alamat web ==")
    for alamat in ALAMAT:
        print(alamat)
        coba("   urai_alamat", urai_alamat, alamat)


def percobaan_join():
    """Percobaan 5: join dasar dan pulang-pergi."""
    print("== Percobaan 5: join ==")
    kata = ["gempa", "kuat", "di", "laut"]
    print("daftar                 :", kata)
    tampil("' '.join(kata)", " ".join(kata))
    tampil("'-'.join(kata)", "-".join(kata))
    tampil("''.join(kata)", "".join(kata))
    tampil("' | '.join(kata)", " | ".join(kata))
    tampil("'\\n'.join(kata)", "\n".join(kata))
    print("-- jenis iterable --")
    tampil("tuple", " ".join(("a", "b")))
    tampil("kamus (kunci)", ",".join({"x": 1, "y": 2}))
    tampil("teks", ",".join("abc"))
    tampil("map(str, range(1, 6))", ",".join(map(str, range(1, 6))))
    print("-- kasus kecil --")
    tampil("daftar kosong", ",".join([]))
    tampil("satu elemen", ",".join(["a"]))
    tampil("elemen kosong", ",".join(["a", "", "b"]))
    tampil("pemisah kosong", "".join(["a", "b"]))
    print("-- jenis hasil dan daftar asal --")
    hasil = ",".join(kata)
    print("jenis                  :", type(hasil).__name__)
    print("daftar sesudah         :", kata)
    print("-- pulang-pergi dengan split --")
    kasus = (
        ("a,b,c", ","),
        ("a,,b", ","),
        (",a,", ","),
        ("", ","),
        ("tahu | tempe", " | "),
    )
    for teks, sep in kasus:
        kembali = sep.join(teks.split(sep))
        print(f"{ascii(teks):16} sama: {kembali == teks}")
    print("-- split() lalu join tidak selalu kembali --")
    for teks in ("a b", "a  b", " a b ", "a\tb"):
        kembali = " ".join(teks.split())
        print(f"{ascii(teks):10} -> {ascii(kembali):8}" f" sama: {kembali == teks}")


def percobaan_rapikan():
    """Percobaan 6: merapikan spasi, loop replace lawan split dan join."""
    print("== Percobaan 6: merapikan spasi ==")
    for teks in KALIMAT:
        a = rapikan_loop(teks)
        b = rapikan_join(teks)
        print(ascii(teks))
        print(f"   loop replace : {ascii(a)}")
        print(f"   split + join : {ascii(b)}")
        print(f"   sama         : {a == b}")


def percobaan_susun():
    """Percobaan 7: menyusun baris data dan jalur."""
    print("== Percobaan 7: menyusun data ==")
    print("-- baris CSV --")
    for stasiun in STASIUN:
        print(baris_csv(*stasiun))
    print("-- dibaca kembali --")
    for stasiun in STASIUN:
        baris = baris_csv(*stasiun)
        kota, suhu, lembap, kondisi = baris.split(",")
        print(ascii((kota, float(suhu), int(lembap), kondisi)))
    print("-- baris tabel (suhu dan Kelvin) --")
    for stasiun in STASIUN:
        print(baris_tabel(*stasiun))
    print("-- nilai yang memuat pemisah --")
    baris = baris_csv("Padang", 26.1, 88, "Hujan, petir")
    print(ascii(baris))
    print("jumlah potongan        :", len(baris.split(",")), "potongan")
    print("-- jalur --")
    for jalur in JALUR:
        bagian = jalur.split("/")
        kembali = "/".join(bagian)
        print(f"{jalur!r}")
        print(f"   split : {bagian}")
        print(f"   join  : {kembali!r} sama: {kembali == jalur}")
    tampil("'/'.join(['', 'data', 'a'])", "/".join(["", "data", "a"]))
    tampil("'/'.join(['a', '/b'])", "/".join(["a", "/b"]))
    tampil("os.path.join('a', '/b')", os.path.join("a", "/b"))
    tampil("os.path.join('data', 'a.txt')", os.path.join("data", "a.txt"))


def percobaan_error():
    """Percobaan 8: error argumen dan isi join."""
    print("== Percobaan 8: error ==")
    teks = "a=b"
    coba("partition('')", teks.partition, "")
    coba("partition(5)", teks.partition, 5)
    coba("partition(None)", teks.partition, None)
    coba("partition(b'=')", teks.partition, b"=")
    coba("partition(('=',))", teks.partition, ("=",))
    coba("partition()", teks.partition)
    coba("partition('=', 1)", teks.partition, "=", 1)
    coba("partition(sep='=')", teks.partition, sep="=")
    coba("rpartition('')", teks.rpartition, "")
    coba("rpartition(5)", teks.rpartition, 5)
    coba("(5).partition('=')", lambda: (5).partition("="))
    print("-- join --")
    coba("join([1, 2])", ",".join, [1, 2])
    coba("join(['a', None])", ",".join, ["a", None])
    coba("join([b'a'])", ",".join, [b"a"])
    coba("join([['a']])", ",".join, [["a"]])
    coba("join(5)", ",".join, 5)
    coba("join(None)", ",".join, None)
    coba("join()", ",".join)
    coba("join('a', 'b')", ",".join, "a", "b")
    coba("join(iterable=['a'])", ",".join, iterable=["a"])
    coba("['a'].join(',')", lambda: ["a"].join(","))
    coba("join(5 elemen angka via map)", ",".join, map(str, [1, 2]))


def main():
    """Alur utama program."""
    percobaan_partisi()
    percobaan_pasangan()
    percobaan_surel_berkas()
    percobaan_alamat()
    percobaan_join()
    percobaan_rapikan()
    percobaan_susun()
    percobaan_error()


if __name__ == "__main__":
    main()
