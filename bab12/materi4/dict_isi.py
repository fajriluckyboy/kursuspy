#!/usr/bin/env python3
"""Membuat dan mengisi dictionary: fromkeys dan setdefault.

Isi: nilai awal, kunci kembar, jebakan nilai bersama, setdefault,
pengelompokan, penghitungan, evaluasi langsung, dan error.

Tema: daftar hadir, pemungutan suara, dan kelas hewan.

Label data: kelas hewan mengikuti biologi. Data hadir dan suara adalah
data contoh rekaan.
"""

NAMA = ("Ana", "Budi", "Cici")

SUARA = ("B", "A", "C", "B", "B", "A")

HEWAN = (
    ("paus", "mamalia"),
    ("elang", "burung"),
    ("kelelawar", "mamalia"),
    ("katak", "amfibi"),
    ("penguin", "burung"),
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_fromkeys():
    """Percobaan 1: membuat kamus dari deretan kunci."""
    print("== Percobaan 1: fromkeys ==")
    coba("tanpa nilai", dict.fromkeys, NAMA)
    coba("nilai sama", dict.fromkeys, NAMA, "belum hadir")
    coba("dari teks", dict.fromkeys, "aba", 0)
    coba("dari range", dict.fromkeys, range(3), 1)
    lama = {"x": 1}
    coba("dipanggil dari kamus", lama.fromkeys, "ab")
    print("kamus lama :", lama)
    print("tanpa kembar :", list(dict.fromkeys(SUARA)))


def percobaan_bersama():
    """Percobaan 2: nilai list pada fromkeys."""
    print("== Percobaan 2: nilai bersama ==")
    bersama = dict.fromkeys(NAMA, [])
    bersama["Ana"].append("piket")
    print("fromkeys     :", bersama)
    terpisah = {nama: [] for nama in NAMA}
    terpisah["Ana"].append("piket")
    print("komprehensi  :", terpisah)
    ganti = dict.fromkeys(NAMA, [])
    ganti["Ana"] = ["sapu"]
    print("diganti      :", ganti)


def percobaan_setdefault():
    """Percobaan 3: kunci ada lawan tidak ada."""
    print("== Percobaan 3: setdefault ==")
    stok = {"beras": 40, "gula": None}  # unit
    coba("kunci ada", stok.setdefault, "beras", 99)
    coba("ada, nilainya None", stok.setdefault, "gula", 99)
    coba("kunci baru", stok.setdefault, "garam", 30)
    coba("baru tanpa cadangan", stok.setdefault, "minyak")
    print("stok :", stok)


def percobaan_kelompok():
    """Percobaan 4: mengelompokkan hewan menurut kelas."""
    print("== Percobaan 4: pengelompokan ==")
    kelompok = {}
    for hewan, kelas in HEWAN:
        kelompok.setdefault(kelas, []).append(hewan)
    for kelas, anggota in kelompok.items():
        print(f"{kelas:8}: {len(anggota)} jenis {anggota}")


def percobaan_hitung():
    """Percobaan 5: menghitung suara dengan dua cara."""
    print("== Percobaan 5: penghitungan ==")
    lewat_get = {}
    for calon in SUARA:
        lewat_get[calon] = lewat_get.get(calon, 0) + 1
    lewat_fromkeys = dict.fromkeys(("A", "B", "C", "D"), 0)
    for calon in SUARA:
        lewat_fromkeys[calon] += 1
    print("lewat get      :", lewat_get)
    print("lewat fromkeys :", lewat_fromkeys)


def buat_daftar():
    """Beri tahu saat dipanggil, lalu kembalikan list baru."""
    print("  buat_daftar dipanggil")
    return []


def percobaan_eager():
    """Percobaan 6: kapan cadangan dibuat."""
    print("== Percobaan 6: evaluasi cadangan ==")
    kelompok = {"A": ["Ana"]}
    print("kunci A sudah ada")
    kelompok.setdefault("A", buat_daftar()).append("Adi")
    print("kunci B belum ada")
    kelompok.setdefault("B", buat_daftar()).append("Budi")
    print("hasil :", kelompok)


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = {"a": 1}
    coba("fromkeys kosong", dict.fromkeys)
    coba("fromkeys angka", dict.fromkeys, 5)
    coba("fromkeys value=", dict.fromkeys, "ab", value=0)
    coba("fromkeys isi list", dict.fromkeys, [[1], [2]])
    coba("setdefault kosong", data.setdefault)
    coba("setdefault 3 arg", data.setdefault, "b", 1, 2)
    coba("setdefault default=", data.setdefault, "b", default=0)
    coba("setdefault kunci list", data.setdefault, [1], 0)
    print("data sesudah error :", data)


def main():
    """Alur utama program."""
    percobaan_fromkeys()
    percobaan_bersama()
    percobaan_setdefault()
    percobaan_kelompok()
    percobaan_hitung()
    percobaan_eager()
    percobaan_error()


if __name__ == "__main__":
    main()
