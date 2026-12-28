#!/usr/bin/env python3
"""Fungsi len, max, dan min pada list, tuple, dan dictionary.

Isi: jumlah elemen, koleksi bersarang, perbandingan tuple, fungsi
kunci, kamus, koleksi kosong, jebakan, dan error.

Tema: cuaca dan penanggalan.

Label data: seluruh data adalah data contoh rekaan.
"""

from operator import itemgetter

SUHU = [28.5, 31.2, 29.0, 33.4, 27.8]  # derajat Celsius

HUJAN = {"Bogor": 412, "Kupang": 38, "Padang": 356}  # milimeter

JADWAL = (
    (2026, 12, 10),
    (2026, 12, 8),
    (2027, 1, 3),
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, LookupError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {ascii(hasil)}")


def rata_rata(data):
    """Hitung rata-rata, atau None bila datanya kosong."""
    if not data:
        return None
    return sum(data) / len(data)


def percobaan_jumlah():
    """Percobaan 1: menghitung elemen."""
    print("== Percobaan 1: len ==")
    coba("list suhu", len, SUHU)
    coba("tuple jadwal", len, JADWAL)
    coba("kamus hujan", len, HUJAN)
    coba("set", len, {1, 1, 2})
    coba("range", len, range(2, 20, 3))
    coba("bersarang", len, [[1, 2, 3], [4, 5]])
    coba("elemen pertama", len, [[1, 2, 3], [4, 5]][0])
    coba("list berisi kosong", len, [[]])


def percobaan_suhu():
    """Percobaan 2: tertinggi, terendah, dan rata-rata suhu."""
    print("== Percobaan 2: suhu ==")
    tertinggi = max(SUHU)
    terendah = min(SUHU)
    print(f"tertinggi : {tertinggi} °C = {tertinggi + 273.15:.2f} K")
    print(f"terendah  : {terendah} °C = {terendah + 273.15:.2f} K")
    print(f"rentang   : {tertinggi - terendah:.1f} K")
    print(f"rata-rata : {rata_rata(SUHU):.2f} °C")
    print("data asli :", SUHU)


def percobaan_tuple():
    """Percobaan 3: perbandingan deretan."""
    print("== Percobaan 3: tuple (tahun, bulan, tanggal) ==")
    coba("jadwal terbaru", max, JADWAL)
    coba("jadwal terlama", min, JADWAL)
    coba("list dalam list", max, [[1, 9], [2, 0], [1, 10]])
    coba("awalan sama", max, (1, 2), (1, 2, 0))
    teks = ("2026-12-10", "2026-12-8")
    coba("tanggal berupa teks", max, teks)


def percobaan_kunci():
    """Percobaan 4: fungsi kunci pada deretan."""
    print("== Percobaan 4: key ==")
    kota = ["Ambon", "Yogyakarta", "Solo", "Pekanbaru"]
    coba("max menurut abjad", max, kota)
    coba("nama terpanjang", max, kota, key=len)
    coba("nama terpendek", min, kota, key=len)
    catatan = [("Senin", 12), ("Selasa", 40), ("Rabu", 40)]
    coba("max tanpa key", max, catatan)
    coba("hujan terbanyak (mm)", max, catatan, key=itemgetter(1))


def percobaan_kamus():
    """Percobaan 5: apa yang dibandingkan pada kamus."""
    print("== Percobaan 5: kamus ==")
    coba("max(HUJAN)", max, HUJAN)
    coba("values (mm)", max, HUJAN.values())
    coba("key=HUJAN.get", max, HUJAN, key=HUJAN.get)
    coba("items", max, HUJAN.items())
    coba("items, key nilai", max, HUJAN.items(), key=itemgetter(1))
    coba("terkering", min, HUJAN, key=HUJAN.get)


def percobaan_kosong():
    """Percobaan 6: koleksi kosong."""
    print("== Percobaan 6: kosong ==")
    coba("len list kosong", len, [])
    coba("max list kosong", max, [])
    coba("max default None", max, [], default=None)
    coba("min default 0", min, {}, default=0)
    coba("rata-rata kosong", rata_rata, [])


def percobaan_jebakan():
    """Percobaan 7: perilaku yang mudah mengecoh."""
    print("== Percobaan 7: jebakan ==")
    nan = float("nan")
    coba("nan di depan", max, [nan, 1, 2])
    coba("nan di tengah", max, [1, nan, 2])
    coba("seri int dan float", max, [2, 2.0])
    coba("seri float dan int", max, [2.0, 2])
    coba("bool dan angka", max, [True, 0.5])
    coba("huruf besar kecil", max, ["apel", "Zaitun"])


def percobaan_error():
    """Percobaan 8: pemakaian yang salah."""
    print("== Percobaan 8: error ==")
    coba("len angka", len, 5)
    coba("max angka tunggal", max, 5)
    coba("campur int dan str", max, [1, "2"])
    coba("campur None", min, [3, None])
    coba("list lawan tuple", max, [1], (2,))
    coba("default dua argumen", max, 3, 7, default=0)
    coba("key bukan fungsi", max, [1, 2], key=5)
    coba("tanpa argumen", max)


def main():
    """Alur utama program."""
    percobaan_jumlah()
    percobaan_suhu()
    percobaan_tuple()
    percobaan_kunci()
    percobaan_kamus()
    percobaan_kosong()
    percobaan_jebakan()
    percobaan_error()


if __name__ == "__main__":
    main()
