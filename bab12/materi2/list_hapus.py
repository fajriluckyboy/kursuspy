#!/usr/bin/env python3
"""Menghapus elemen list dengan pop, remove, clear, dan del.

Isi: nilai kembali, tumpukan dan antrean, kesamaan nilai, clear lawan
list baru, menghapus saat perulangan, del, dan error.

Tema: antrean pasien, riwayat ketikan, dan sensor suhu.

Label data: seluruh data adalah data contoh rekaan. Nilai -999.0
berarti sensor gagal.
"""

from operator import delitem

GAGAL = -999.0

SENSOR = (27.5, GAGAL, GAGAL, 28.1, GAGAL, 29.0)  # derajat Celsius


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_pop():
    """Percobaan 1: pop dan nilai yang diserahkan."""
    print("== Percobaan 1: pop ==")
    data = ["A", "B", "C", "D", "E"]
    for posisi in (-1, 0, 1):
        nilai = data.pop(posisi)
        print(f"pop({posisi:2}) : {nilai} | sisa {data}")
    nilai = data.pop()
    print(f"pop()   : {nilai} | sisa {data}")


def percobaan_tumpukan():
    """Percobaan 2: tumpukan lawan antrean."""
    print("== Percobaan 2: tumpukan dan antrean ==")
    riwayat = []
    for kata in ("saya", "belajar", "Python"):
        riwayat.append(kata)
    print("dibatalkan :", riwayat.pop())
    print("riwayat    :", riwayat)
    antrean = ["Ana", "Budi", "Cici"]
    while antrean:
        pasien = antrean.pop(0)
        print(f"dilayani {pasien:5}| menunggu {len(antrean)} orang")


def percobaan_remove():
    """Percobaan 3: remove mencari berdasarkan nilai."""
    print("== Percobaan 3: remove ==")
    hadir = ["Ana", "Budi", "Cici", "Budi"]
    hasil = hadir.remove("Budi")
    print("hasil      :", hasil)
    print("sisa       :", hadir)
    campur = [True, 1, 1.0]
    campur.remove(1)
    print("remove(1)  :", campur)
    bersarang = [[1, 2], [3, 4]]
    bersarang.remove([1, 2])
    print("bersarang  :", bersarang)


def percobaan_kosongkan():
    """Percobaan 4: clear lawan list baru."""
    print("== Percobaan 4: clear ==")
    pertama = [1, 2, 3]
    alias = pertama
    pertama.clear()
    print("clear      :", pertama, "| alias", alias)
    kedua = [1, 2, 3]
    alias = kedua
    kedua = []
    print("list baru  :", kedua, "| alias", alias)


def percobaan_loop():
    """Percobaan 5: menghapus saat sedang dilalui."""
    print("== Percobaan 5: perulangan ==")
    langsung = list(SENSOR)
    for suhu in langsung:
        if suhu == GAGAL:
            langsung.remove(suhu)
    print("langsung (°C) :", langsung)
    lewat_salinan = list(SENSOR)
    for suhu in lewat_salinan[:]:
        if suhu == GAGAL:
            lewat_salinan.remove(suhu)
    print("salinan (°C)  :", lewat_salinan)
    saring = [suhu for suhu in SENSOR if suhu != GAGAL]
    print("saring (°C)   :", saring)


def percobaan_del():
    """Percobaan 6: pernyataan del."""
    print("== Percobaan 6: del ==")
    data = list(range(10))
    del data[0]
    print("del data[0]   :", data)
    del data[1:4]
    print("del data[1:4] :", data)
    del data[::2]
    print("del data[::2] :", data)


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = [1, 2]
    coba("pop list kosong", [].pop)
    coba("pop indeks jauh", data.pop, 5)
    coba("pop teks", data.pop, "0")
    coba("pop dua argumen", data.pop, 0, 1)
    coba("remove tidak ada", data.remove, 9)
    coba("remove tanpa argumen", data.remove)
    coba("clear berargumen", data.clear, 1)
    coba("del indeks jauh", delitem, data, 5)
    coba("del irisan jauh", delitem, data, slice(5, 9))
    print("data sesudah error :", data)


def main():
    """Alur utama program."""
    percobaan_pop()
    percobaan_tumpukan()
    percobaan_remove()
    percobaan_kosongkan()
    percobaan_loop()
    percobaan_del()
    percobaan_error()


if __name__ == "__main__":
    main()
