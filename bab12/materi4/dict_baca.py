#!/usr/bin/env python3
"""Membaca dictionary dengan get, keys, values, dan items.

Isi: get dan cadangan, tampilan yang dinamis, perulangan, operasi
himpunan pada kunci, urutan, jebakan, dan error.

Tema: kurs mata uang dan stok gudang.

Label data: seluruh data adalah data contoh rekaan.
"""

KURS = {"USD": 18000, "EUR": 21000, "JPY": 120}  # rupiah per satuan

GUDANG_A = {"beras": 40, "gula": 0, "minyak": 12}  # unit
GUDANG_B = {"gula": 5, "minyak": 7, "garam": 30}  # unit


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


def percobaan_get():
    """Percobaan 1: get lawan kurung siku."""
    print("== Percobaan 1: get ==")
    coba("KURS['USD']", KURS.__getitem__, "USD")
    coba("KURS['GBP']", KURS.__getitem__, "GBP")
    coba("get USD", KURS.get, "USD")
    coba("get GBP", KURS.get, "GBP")
    coba("get GBP, 0", KURS.get, "GBP", 0)
    coba("get usd", KURS.get, "usd")
    print("jumlah kunci :", len(KURS))


def percobaan_tampilan():
    """Percobaan 2: tampilan mengikuti isi kamus."""
    print("== Percobaan 2: tampilan ==")
    kurs = dict(KURS)
    kunci = kurs.keys()
    foto = list(kurs.keys())
    print("kunci :", kunci)
    print("nilai :", kurs.values())
    print("pasang:", kurs.items())
    kurs["SGD"] = 13500
    print("sesudah SGD ditambah")
    print("kunci :", kunci)
    print("foto  :", foto)


def percobaan_laporan():
    """Percobaan 3: melalui pasangan kunci dan nilai."""
    print("== Percobaan 3: laporan ==")
    rupiah = 1_000_000
    for kode, nilai in KURS.items():
        print(f"Rp{rupiah:,} = {rupiah / nilai:10.2f} {kode}")
    print("total stok A :", sum(GUDANG_A.values()), "unit")


def percobaan_himpunan():
    """Percobaan 4: membandingkan kunci dua gudang."""
    print("== Percobaan 4: himpunan kunci ==")
    a = GUDANG_A.keys()
    b = GUDANG_B.keys()
    print("di keduanya :", sorted(a & b))
    print("hanya di A  :", sorted(a - b))
    print("gabungan    :", sorted(a | b))
    gabung = {}
    for barang in sorted(a | b):
        jumlah = GUDANG_A.get(barang, 0) + GUDANG_B.get(barang, 0)
        gabung[barang] = jumlah
    print("stok total  :", gabung)


def percobaan_urutan():
    """Percobaan 5: urutan penyisipan dan kunci kembar."""
    print("== Percobaan 5: urutan ==")
    data = {"c": 3, "a": 1, "b": 2}
    print("awal         :", list(data))
    data["c"] = 30
    print("c diubah     :", list(data))
    del data["c"]
    data["c"] = 300
    print("c dihapus, ditambah :", list(data))
    print("menurut abjad:", sorted(data.items()))
    kembar = {1: "satu", True: "benar", 1.0: "koma"}
    print("kunci kembar :", kembar)


def percobaan_jebakan():
    """Percobaan 6: perilaku yang mudah mengecoh."""
    print("== Percobaan 6: jebakan ==")
    print("get gula or 99   :", GUDANG_A.get("gula") or 99)
    print("get gula, 99     :", GUDANG_A.get("gula", 99))
    catatan = {"suhu": None}
    print("get suhu         :", catatan.get("suhu"))
    print("get angin        :", catatan.get("angin"))
    print("'suhu' in        :", "suhu" in catatan)
    print("'angin' in       :", "angin" in catatan)


def ubah_saat_dilalui():
    """Tambah kunci ketika kamus sedang dilalui."""
    data = {"a": 1}
    for kunci in data:
        data[kunci + "x"] = 0
    return data


def ubah_lewat_salinan():
    """Lalui salinan kunci, lalu ubah kamus asli."""
    data = {"a": 1}
    for kunci in list(data):
        data[kunci + "x"] = 0
    return data


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    coba("get tanpa argumen", KURS.get)
    coba("get default=", KURS.get, "GBP", default=0)
    coba("get kunci list", KURS.get, ["USD"])
    coba("keys berargumen", KURS.keys, 1)
    coba("keys indeks 0", getattr, KURS.keys(), "__getitem__")
    coba("values & set", getattr, KURS.values(), "__and__")
    coba("ubah saat dilalui", ubah_saat_dilalui)
    coba("lewat salinan", ubah_lewat_salinan)


def main():
    """Alur utama program."""
    percobaan_get()
    percobaan_tampilan()
    percobaan_laporan()
    percobaan_himpunan()
    percobaan_urutan()
    percobaan_jebakan()
    percobaan_error()


if __name__ == "__main__":
    main()
