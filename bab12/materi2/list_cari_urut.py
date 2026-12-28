#!/usr/bin/env python3
"""Mencari dan mengurutkan list: index, count, sort, dan reverse.

Isi: posisi, hitungan, sort lawan sorted, fungsi kunci, kestabilan,
reverse, jebakan pengurutan, dan error.

Tema: pemungutan suara, nilai siswa, dan gempa.

Label data: seluruh data adalah data contoh rekaan.
"""

from operator import itemgetter

SUARA = ("B", "A", "C", "B", "B", "A")

NILAI = (
    ("Dewi", 85),
    ("Agus", 92),
    ("Citra", 85),
    ("Bayu", 78),
)

MAGNITUDO = (5.3, 4.7, 6.4, 5.2, 4.0)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_index():
    """Percobaan 1: mencari posisi."""
    print("== Percobaan 1: index ==")
    suara = list(SUARA)
    coba("B pertama", suara.index, "B")
    coba("B sejak indeks 1", suara.index, "B", 1)
    coba("A di indeks 2 s.d. 4", suara.index, "A", 2, 5)
    semua = [i for i in range(len(suara)) if suara[i] == "B"]
    print("semua posisi B :", semua)


def percobaan_count():
    """Percobaan 2: menghitung kemunculan."""
    print("== Percobaan 2: count ==")
    suara = list(SUARA)
    for calon in ("A", "B", "C", "D"):
        print(f"calon {calon} : {suara.count(calon)} suara")
    coba("count 1", [1, True, 1.0, "1"].count, 1)
    coba("list bersarang", [[1, 2], 1, 2].count, 1)


def percobaan_sort():
    """Percobaan 3: sort lawan sorted."""
    print("== Percobaan 3: sort dan sorted ==")
    data = list(MAGNITUDO)
    baru = sorted(data)
    print("sorted     :", baru)
    print("asli       :", data)
    hasil = data.sort()
    print("hasil sort :", hasil)
    print("asli       :", data)
    data.sort(reverse=True)
    print("turun      :", data)
    print("tiga besar :", data[:3])


def percobaan_kunci():
    """Percobaan 4: fungsi kunci dan kestabilan."""
    print("== Percobaan 4: key ==")
    coba("menurut nama", sorted, NILAI)
    coba("menurut nilai", sorted, NILAI, key=itemgetter(1))
    coba("turun", sorted, NILAI, key=itemgetter(1), reverse=True)
    bertingkat = sorted(NILAI, key=lambda s: (-s[1], s[0]))
    print("nilai turun, nama naik :")
    for nama, nilai in bertingkat:
        print(f"  {nama:6}: {nilai} poin")


def percobaan_reverse():
    """Percobaan 5: membalik urutan."""
    print("== Percobaan 5: reverse ==")
    data = list(MAGNITUDO)
    print("salinan balik :", data[::-1])
    print("asli          :", data)
    hasil = data.reverse()
    print("hasil reverse :", hasil)
    print("asli          :", data)


def percobaan_jebakan():
    """Percobaan 6: hasil urut yang mengecoh."""
    print("== Percobaan 6: jebakan ==")
    coba("angka berupa teks", sorted, ["10", "9", "100"])
    coba("teks, key=int", sorted, ["10", "9", "100"], key=int)
    coba("besar kecil", sorted, ["rabu", "Senin", "ahad"])
    coba("key=str.lower", sorted, ["rabu", "Senin", "ahad"], key=str.lower)
    coba("ada nan", sorted, [3.0, float("nan"), 1.0, 2.0])
    coba("sorted teks", sorted, "data")
    coba("sorted kamus", sorted, {"b": 1, "a": 2})


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = [3, 1, 2]
    coba("index tidak ada", data.index, 9)
    coba("index argumen bernama", data.index, 3, start=0)
    coba("count tanpa argumen", data.count)
    coba("sort posisional", data.sort, len)
    coba("key bukan fungsi", data.sort, key=5)
    coba("reverse berargumen", data.reverse, 1)
    coba("sort tuple", getattr, (2, 1), "sort")
    print("data sesudah error :", data)
    campur = [3, 1, "2", 0]
    coba("sort campur", campur.sort)
    print("campur sesudahnya  :", campur)


def main():
    """Alur utama program."""
    percobaan_index()
    percobaan_count()
    percobaan_sort()
    percobaan_kunci()
    percobaan_reverse()
    percobaan_jebakan()
    percobaan_error()


if __name__ == "__main__":
    main()
