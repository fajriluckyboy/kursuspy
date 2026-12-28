#!/usr/bin/env python3
"""Menambah elemen list dengan append, extend, dan insert.

Isi: nilai kembali, beda append dan extend, posisi insert, alias,
penggandaan list, extend yang gagal di tengah, dan error.

Tema: rute kereta, cuaca, dan jadwal piket.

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


def percobaan_hasil():
    """Percobaan 1: apa yang dikembalikan metode."""
    print("== Percobaan 1: nilai kembali ==")
    rute = ["Bandung"]
    hasil = rute.append("Cimahi")
    print("hasil append :", hasil)
    print("isi rute     :", rute)


def percobaan_banding():
    """Percobaan 2: append lawan extend."""
    print("== Percobaan 2: append lawan extend ==")
    tambahan = ["Cimahi", "Padalarang"]
    satu = ["Bandung"]
    satu.append(tambahan)
    dua = ["Bandung"]
    dua.extend(tambahan)
    print("append :", satu, "->", len(satu), "elemen")
    print("extend :", dua, "->", len(dua), "elemen")


def percobaan_iterable():
    """Percobaan 3: extend dengan berbagai iterable."""
    print("== Percobaan 3: extend ==")
    sumber = (
        ("tuple", (1, 2)),
        ("teks", "Solo"),
        ("range", range(3)),
        ("kamus", {"Senin": 1, "Selasa": 2}),
        ("kosong", []),
    )
    for nama, isi in sumber:
        daftar = []
        daftar.extend(isi)
        print(f"{nama:8}: {daftar}")


def percobaan_insert():
    """Percobaan 4: posisi penyisipan."""
    print("== Percobaan 4: insert ==")
    for posisi in (0, 2, -1, 100, -100):
        rute = ["A", "B", "C", "D"]
        rute.insert(posisi, "X")
        print(f"insert({posisi:4}) : {rute}")


def catat_suhu(catatan, suhu):
    """Tambahkan suhu ke catatan milik pemanggil."""
    catatan.append(suhu)


def percobaan_alias():
    """Percobaan 5: satu objek dengan dua nama."""
    print("== Percobaan 5: alias ==")
    suhu = [27.5]  # derajat Celsius
    lain = suhu
    catat_suhu(lain, 29.0)
    print("suhu setelah fungsi (°C) :", suhu)
    suhu += [30.5]
    print("lain setelah += (°C)     :", lain)
    suhu = suhu + [31.0]
    print("suhu setelah + (°C)      :", suhu)
    print("lain setelah + (°C)      :", lain)
    piket = ["Ana"]
    jadwal = []
    jadwal.append(piket)
    piket.append("Budi")
    print("jadwal                   :", jadwal)


def percobaan_ganda():
    """Percobaan 6: list di dalam list."""
    print("== Percobaan 6: penggandaan ==")
    kembar = [[]] * 3
    kembar[0].append("piket")
    terpisah = [[] for _ in range(3)]
    terpisah[0].append("piket")
    print("[[]] * 3     :", kembar)
    print("perulangan   :", terpisah)
    diri = [1]
    diri.append(diri)
    print("append diri  :", diri, "->", len(diri), "elemen")


def percobaan_error():
    """Percobaan 7: pemakaian yang salah."""
    print("== Percobaan 7: error ==")
    data = [1, 2]
    coba("append tanpa argumen", data.append)
    coba("append dua argumen", data.append, 3, 4)
    coba("append bernama", data.append, x=3)
    coba("extend angka", data.extend, 5)
    coba("insert satu argumen", data.insert, 0)
    coba("insert posisi teks", data.insert, "0", 9)
    coba("insert posisi float", data.insert, 1.0, 9)
    coba("tambah + tuple", data.__add__, (3,))
    coba("tuple.append", getattr, (1, 2), "append")
    print("data sesudah error :", data)
    angka = []
    coba("extend gagal", angka.extend, map(int, ["1", "2", "x", "4"]))
    print("angka sesudahnya   :", angka)


def main():
    """Alur utama program."""
    percobaan_hasil()
    percobaan_banding()
    percobaan_iterable()
    percobaan_insert()
    percobaan_alias()
    percobaan_ganda()
    percobaan_error()


if __name__ == "__main__":
    main()
