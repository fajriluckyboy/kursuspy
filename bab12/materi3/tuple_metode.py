#!/usr/bin/env python3
"""Metode tuple: count dan index, beserta sifat tuple.

Isi: hitungan, posisi, bentuk penulisan, pembongkaran, isi yang bisa
diubah, tuple sebagai kunci kamus, dan error.

Tema: hari pasaran, dadu, dan titik peta.

Label data: urutan pasaran mengikuti tradisi Jawa. Data dadu dan titik
peta adalah data contoh rekaan.
"""

from operator import delitem, setitem

PASARAN = ("Legi", "Pahing", "Pon", "Wage", "Kliwon")

DADU = (4, 6, 2, 6, 1, 6, 3)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_count():
    """Percobaan 1: menghitung kemunculan."""
    print("== Percobaan 1: count ==")
    for mata in range(1, 7):
        print(f"mata {mata} : muncul {DADU.count(mata)} kali")
    coba("count 1 campur", (1, True, 1.0, "1").count, 1)


def percobaan_index():
    """Percobaan 2: posisi dan putaran pasaran."""
    print("== Percobaan 2: index ==")
    coba("Pon", PASARAN.index, "Pon")
    coba("6 pertama", DADU.index, 6)
    coba("6 sejak indeks 2", DADU.index, 6, 2)
    coba("6 di indeks 4 s.d. 4", DADU.index, 6, 4, 5)
    awal = PASARAN.index("Wage")
    for selang in (1, 2, 10):
        nama = PASARAN[(awal + selang) % len(PASARAN)]
        print(f"{selang:2} hari sesudah Wage : {nama}")


def percobaan_bentuk():
    """Percobaan 3: cara menulis tuple."""
    print("== Percobaan 3: bentuk ==")
    coba("type (5)", type, (5))
    coba("type (5,)", type, (5,))
    coba("type ()", type, ())
    titik = 3, 4
    coba("tanpa kurung", type, titik)
    coba("tuple dari teks", tuple, "Pon")
    coba("tuple dari list", tuple, [1, 2])


def bongkar_salah():
    """Bongkar tiga nilai ke dua nama."""
    x, y = (1, 2, 3)
    return x, y


def percobaan_bongkar():
    """Percobaan 4: pembongkaran dan tuple titik."""
    print("== Percobaan 4: bongkar ==")
    x, y = (3, 4)  # kilometer
    print(f"x = {x} km, y = {y} km")
    print(f"jarak dari pusat : {(x ** 2 + y ** 2) ** 0.5} km")
    x, y = y, x
    print(f"ditukar          : x = {x} km, y = {y} km")
    pertama, *sisa = PASARAN
    print("pertama :", pertama)
    print("sisa    :", sisa)


def percobaan_isi():
    """Percobaan 5: list di dalam tuple."""
    print("== Percobaan 5: isi yang bisa diubah ==")
    paket = (["sendok"], "dapur")
    paket[0].append("garpu")
    print("sesudah append :", paket)
    try:
        paket[0] += ["pisau"]
    except TypeError as e:
        print("error          :", e)
    print("sesudah +=     :", paket)


def percobaan_kunci():
    """Percobaan 6: tuple sebagai kunci kamus."""
    print("== Percobaan 6: kunci kamus ==")
    peta = {(0, 0): "balai desa", (3, 4): "mata air"}
    print("titik (3, 4) :", peta[(3, 4)])
    coba("hash tuple berisi list", hash, ([1], 2))
    coba("list sebagai kunci", dict, [([3, 4], "x")])


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = (1, 2)
    coba("index tidak ada", data.index, 9)
    coba("index argumen bernama", data.index, 2, start=0)
    coba("count tanpa argumen", data.count)
    coba("ubah elemen", setitem, data, 0, 9)
    coba("hapus elemen", delitem, data, 0)
    coba("append", getattr, data, "append")
    coba("sort", getattr, data, "sort")
    coba("bongkar 3 ke 2", bongkar_salah)
    print("data sesudah error :", data)


def main():
    """Alur utama program."""
    percobaan_count()
    percobaan_index()
    percobaan_bentuk()
    percobaan_bongkar()
    percobaan_isi()
    percobaan_kunci()
    percobaan_error()


if __name__ == "__main__":
    main()
