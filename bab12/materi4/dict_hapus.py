#!/usr/bin/env python3
"""Menghapus dan menyalin dictionary: pop, popitem, clear, dan copy.

Isi: pop, popitem, clear lawan kamus baru, salinan dangkal,
penggabungan, menghapus saat perulangan, dan error.

Tema: antrean tugas, pengaturan aplikasi, dan stok rak.

Label data: seluruh data adalah data contoh rekaan.
"""

from operator import delitem

BAWAAN = {"tema": "terang", "huruf": 14, "bahasa": "id"}


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (
        TypeError,
        ValueError,
        AttributeError,
        LookupError,
        RuntimeError,
    ) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_pop():
    """Percobaan 1: pop lewat kunci."""
    print("== Percobaan 1: pop ==")
    atur = BAWAAN.copy()
    coba("pop huruf", atur.pop, "huruf")
    coba("pop huruf lagi", atur.pop, "huruf")
    coba("pop huruf, 12", atur.pop, "huruf", 12)
    coba("pop warna, None", atur.pop, "warna", None)
    print("sisa :", atur)


def percobaan_popitem():
    """Percobaan 2: popitem mengambil yang terakhir."""
    print("== Percobaan 2: popitem ==")
    tugas = {"cuci": 1, "masak": 2, "belajar": 3}
    tugas["cuci"] = 9
    while tugas:
        nama, nomor = tugas.popitem()
        print(f"{nama:8}: {nomor} | sisa {len(tugas)} tugas")


def percobaan_clear():
    """Percobaan 3: clear lawan kamus baru."""
    print("== Percobaan 3: clear ==")
    pertama = {"a": 1}
    alias = pertama
    pertama.clear()
    print("clear      :", pertama, "| alias", alias)
    kedua = {"a": 1}
    alias = kedua
    kedua = {}
    print("kamus baru :", kedua, "| alias", alias)


def percobaan_copy():
    """Percobaan 4: salinan dangkal."""
    print("== Percobaan 4: copy ==")
    rak = {"A": ["buku", "pena"], "B": 5}  # B dalam unit
    salinan = rak.copy()
    salinan["B"] = 9
    salinan["C"] = 1
    salinan["A"].append("map")
    print("rak     :", rak)
    print("salinan :", salinan)


def percobaan_gabung():
    """Percobaan 5: menggabung pengaturan."""
    print("== Percobaan 5: gabung ==")
    pilihan = {"huruf": 18, "suara": False}
    print("bawaan | pilihan :", BAWAAN | pilihan)
    print("pilihan | bawaan :", pilihan | BAWAAN)
    print("bongkar          :", {**BAWAAN, **pilihan})
    print("bawaan tetap     :", BAWAAN)


def hapus_langsung():
    """Hapus stok nol ketika kamus sedang dilalui."""
    stok = {"gula": 0, "beras": 4}
    for barang in stok:
        if stok[barang] == 0:
            stok.pop(barang)
    return stok


def hapus_salinan():
    """Lalui salinan kunci, lalu hapus dari kamus asli."""
    stok = {"gula": 0, "beras": 4}
    for barang in list(stok):
        if stok[barang] == 0:
            stok.pop(barang)
    return stok


def percobaan_loop():
    """Percobaan 6: menghapus saat perulangan."""
    print("== Percobaan 6: perulangan ==")
    coba("langsung", hapus_langsung)
    coba("salinan", hapus_salinan)
    stok = {"gula": 0, "beras": 4, "garam": 0}
    saring = {k: v for k, v in stok.items() if v > 0}
    print("saring :", saring)
    print("asli   :", stok)


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = {"a": 1}
    coba("popitem kosong", {}.popitem)
    coba("popitem berargumen", data.popitem, "a")
    coba("pop tanpa argumen", data.pop)
    coba("pop default=", data.pop, "z", default=0)
    coba("clear berargumen", data.clear, 1)
    coba("copy berargumen", data.copy, 1)
    coba("del tidak ada", delitem, data, "z")
    coba("kamus | list", data.__or__, [1])
    print("data sesudah error :", data)


def main():
    """Alur utama program."""
    percobaan_pop()
    percobaan_popitem()
    percobaan_clear()
    percobaan_copy()
    percobaan_gabung()
    percobaan_loop()
    percobaan_error()


if __name__ == "__main__":
    main()
