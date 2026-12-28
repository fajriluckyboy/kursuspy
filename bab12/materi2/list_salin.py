#!/usr/bin/env python3
"""Menyalin list: copy, irisan, list(), dan batas salinan dangkal.

Isi: alias lawan salinan, beberapa cara menyalin, list bersarang,
salinan dua lapis, melindungi data dari fungsi, dan error.

Tema: stok laboratorium dan suhu ruangan.

Label data: seluruh data adalah data contoh rekaan.
"""


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def percobaan_alias():
    """Percobaan 1: alias lawan salinan."""
    print("== Percobaan 1: alias lawan salinan ==")
    asli = [24.5, 25.0]  # derajat Celsius
    alias = asli
    salinan = asli.copy()
    asli.append(26.5)
    print("asli (°C)    :", asli)
    print("alias (°C)   :", alias)
    print("salinan (°C) :", salinan)
    print("alias is asli   :", alias is asli)
    print("salinan is asli :", salinan is asli)


def percobaan_cara():
    """Percobaan 2: beberapa cara menyalin."""
    print("== Percobaan 2: cara menyalin ==")
    asli = [1, 2, 3]
    cara = (
        ("copy()", asli.copy()),
        ("irisan [:]", asli[:]),
        ("list()", list(asli)),
        ("comprehension", [x for x in asli]),
    )
    for nama, baru in cara:
        print(f"{nama:14}: == {baru == asli} | is {baru is asli}")


def percobaan_dangkal():
    """Percobaan 3: salinan dangkal pada list bersarang."""
    print("== Percobaan 3: salinan dangkal ==")
    stok = [["tabung", 40], ["pipet", 25]]  # jumlah dalam unit
    salinan = stok.copy()
    salinan.append(["gelas", 10])
    print("setelah append")
    print("  stok    :", stok)
    print("  salinan :", salinan)
    salinan[0][1] = 5
    print("setelah ubah isi dalam")
    print("  stok    :", stok)
    print("  salinan :", salinan)
    salinan[1] = ["corong", 7]
    print("setelah ganti elemen")
    print("  stok    :", stok)
    print("  salinan :", salinan)


def percobaan_dua_lapis():
    """Percobaan 4: menyalin dua lapis."""
    print("== Percobaan 4: dua lapis ==")
    stok = [["tabung", 40], ["pipet", 25]]
    terpisah = [baris.copy() for baris in stok]
    terpisah[0][1] = 5
    print("stok     :", stok)
    print("terpisah :", terpisah)
    print("baris pertama satu objek :", terpisah[0] is stok[0])


def percobaan_tiga_lapis():
    """Percobaan 5: batas cara dua lapis."""
    print("== Percobaan 5: tiga lapis ==")
    rak = [["rak A", ["tabung", "pipet"]]]
    salinan = [baris.copy() for baris in rak]
    salinan[0][1].append("corong")
    print("rak     :", rak)
    print("salinan :", salinan)


def urut_merusak(data):
    """Urutkan data milik pemanggil lalu kembalikan."""
    data.sort()
    return data


def urut_aman(data):
    """Kembalikan salinan terurut tanpa mengubah data."""
    baru = data.copy()
    baru.sort()
    return baru


def percobaan_fungsi():
    """Percobaan 6: melindungi data dari fungsi."""
    print("== Percobaan 6: fungsi ==")
    for fungsi in (urut_aman, urut_merusak):
        suhu = [27.5, 24.0, 26.0]
        hasil = fungsi(suhu)
        print(fungsi.__name__)
        print("  hasil (°C) :", hasil)
        print("  asli (°C)  :", suhu)


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = [1, 2]
    coba("copy berargumen", data.copy, 1)
    coba("copy deep=True", data.copy, deep=True)
    coba("tuple.copy", getattr, (1, 2), "copy")
    coba("str.copy", getattr, "teks", "copy")
    coba("range.copy", getattr, range(3), "copy")
    coba("list(angka)", list, 5)
    coba("list kosong disalin", [].copy)


def main():
    """Alur utama program."""
    percobaan_alias()
    percobaan_cara()
    percobaan_dangkal()
    percobaan_dua_lapis()
    percobaan_tiga_lapis()
    percobaan_fungsi()
    percobaan_error()


if __name__ == "__main__":
    main()
