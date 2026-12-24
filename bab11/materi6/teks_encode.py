#!/usr/bin/env python3
"""Mengubah teks menjadi byte dengan str.encode.

Isi: jumlah karakter lawan jumlah byte, perbandingan pengodean, BOM,
parameter errors, decode, sifat bytes, ukuran berkas, dan error.

Tema: simbol sains, mata uang, aksara, dan gunung api.

Label data: seluruh teks adalah data contoh rekaan.
"""

import os

SAMPEL = (
    ("huruf A", "A"),
    ("e beraksen utuh", "\u00e9"),
    ("e + aksen terpisah", "e\u0301"),
    ("tanda euro", "\u20ac"),
    ("Han lima", "\u4e94"),
    ("gunung api", "\U0001f30b"),
)

LAPORAN = "25 \u00b0C \u2192 298 K \U0001f30b"


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_ukuran():
    """Percobaan 1: jumlah karakter lawan jumlah byte."""
    print("== Percobaan 1: karakter lawan byte ==")
    for nama, teks in SAMPEL:
        data = teks.encode("utf-8")
        print(f"{nama}")
        print(f"  karakter : {len(teks)} code point")
        print(f"  ukuran   : {len(data)} B")
        print(f"  heksa    : {data.hex(' ')}")


def percobaan_pengodean():
    """Percobaan 2: satu teks, beberapa pengodean."""
    print("== Percobaan 2: perbandingan pengodean ==")
    teks = "A\u00e9\u20ac"
    daftar = (
        "ascii",
        "latin-1",
        "utf-8",
        "utf-16",
        "utf-16-le",
        "utf-16-be",
        "utf-32",
    )
    for nama in daftar:
        coba(nama, teks.encode, nama)


def percobaan_bom():
    """Percobaan 3: penanda di awal data."""
    print("== Percobaan 3: BOM ==")
    coba("utf-8", "A".encode, "utf-8")
    coba("utf-8-sig", "A".encode, "utf-8-sig")
    data = "A".encode("utf-8-sig")
    coba("dibaca utf-8", data.decode, "utf-8")
    coba("dibaca utf-8-sig", data.decode, "utf-8-sig")


def percobaan_errors():
    """Percobaan 4: enam cara menangani karakter tak didukung."""
    print("== Percobaan 4: parameter errors ==")
    print("teks asli :", LAPORAN)
    daftar = (
        "strict",
        "ignore",
        "replace",
        "backslashreplace",
        "xmlcharrefreplace",
        "namereplace",
    )
    for cara in daftar:
        coba(cara, LAPORAN.encode, "ascii", cara)


def percobaan_decode():
    """Percobaan 5: membaca kembali byte menjadi teks."""
    print("== Percobaan 5: decode ==")
    asli = "Caf\u00e9 25 \u00b0C"
    data = asli.encode("utf-8")
    kembali = data.decode("utf-8")
    print("asli              :", asli)
    print("kembali sama      :", kembali == asli)
    print("dibaca latin-1    :", data.decode("latin-1"))
    coba("latin-1 dibaca utf-8", asli.encode("latin-1").decode)


def percobaan_bytes():
    """Percobaan 6: sifat tipe bytes."""
    print("== Percobaan 6: sifat bytes ==")
    data = "Aki".encode()
    coba("tipe", type, data)
    coba("data[0]", data.__getitem__, 0)
    coba("data[0:2]", data.__getitem__, slice(0, 2))
    coba("list(data)", list, data)
    coba("data == 'Aki'", data.__eq__, "Aki")
    print("data != teks Aki         ->", data != "Aki")
    coba("ubah elemen", bytearray.__setitem__, data, 0, 66)
    coba("bytes + str", data.__add__, "x")
    salinan = bytearray(data)
    salinan[0] = 66
    print("bytearray diubah         ->", salinan)
    print("bytes asli               ->", data)


def percobaan_berkas():
    """Percobaan 7: ukuran berkas di penyimpanan."""
    print("== Percobaan 7: ukuran berkas ==")
    nama = "ukuran_sementara.txt"
    with open(nama, "x", encoding="utf-8") as berkas:
        jumlah = berkas.write(LAPORAN)
    ukuran = os.path.getsize(nama)
    os.remove(nama)
    print(f"ditulis   : {jumlah} karakter")
    print(f"di berkas : {ukuran} B")


def percobaan_error():
    """Percobaan 8: berbagai kegagalan encode."""
    print("== Percobaan 8: error ==")
    coba("aksen ke ascii", "\u00e9".encode, "ascii")
    coba("euro ke latin-1", "\u20ac".encode, "latin-1")
    coba("nama salah", "A".encode, "utf-9")
    coba("errors salah, aman", "A".encode, "ascii", "abaikan")
    coba("errors salah, gagal", "\u00e9".encode, "ascii", "abaikan")
    coba("surrogate", "\ud800".encode, "utf-8")
    coba("encoding angka", "A".encode, 8)
    coba("argumen bernama", "A".encode, encoding="ascii")


def main():
    """Alur utama program."""
    percobaan_ukuran()
    percobaan_pengodean()
    percobaan_bom()
    percobaan_errors()
    percobaan_decode()
    percobaan_bytes()
    percobaan_berkas()
    percobaan_error()


if __name__ == "__main__":
    main()
