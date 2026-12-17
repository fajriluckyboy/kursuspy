#!/usr/bin/env python3
"""int(), float(), complex(): mengubah dan mengurai bilangan.

Tema: hasil panen (ton), data suhu, jarak, dan massa dari Amerika
Serikat (satuan imperial), sensor yang gagal membaca, dan impedansi
rangkaian listrik bolak-balik.
"""

# Satuan imperial ke metrik; nilainya pasti menurut definisi.
KM_PER_MIL = 1.609344  # 1 mil (mile) = 1,609344 kilometer (km)
KG_PER_PON = 0.45359237  # 1 pon (pound, lb) = 0,45359237 kg
KELVIN_NOL_CELSIUS = 273.15  # 0 derajat Celsius (°C) = 273,15 K


def fahrenheit_ke_celsius(fahrenheit):
    """Ubah derajat Fahrenheit (°F) menjadi derajat Celsius (°C)."""
    return (fahrenheit - 32) * 5 / 9


def celsius_ke_kelvin(celsius):
    """Ubah derajat Celsius (°C) menjadi kelvin (K)."""
    return celsius + KELVIN_NOL_CELSIUS


def celsius_ke_reaumur(celsius):
    """Ubah derajat Celsius (°C) menjadi derajat Reaumur (°Re)."""
    return celsius * 4 / 5


def baca_desimal_id(teks):
    """Baca teks berformat Indonesia dengan koma desimal, contoh '3,5'."""
    return float(teks.replace(",", "."))


def tampilkan(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (ValueError, TypeError, OverflowError, ZeroDivisionError) as e:
        print(f"{label:22} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:22} -> {hasil!r} ({type(hasil).__name__})")


def percobaan_potong():
    """Percobaan 1: int() pada bilangan desimal."""
    print("== Percobaan 1: pemotongan ==")
    for nilai in (3.9, 3.1, -3.9, -0.5, 0.999):
        print(f"int({nilai!r:6}) = {int(nilai)}")
    panen_ton = 7.8
    muatan_ton = 2.0
    kebutuhan = panen_ton / muatan_ton
    print(f"panen {panen_ton} ton, muatan {muatan_ton} ton per truk")
    print("kebutuhan truk (float)    :", kebutuhan)
    print("truk penuh yang berangkat :", int(kebutuhan), "truk")
    print("int(True), int(False)     :", int(True), int(False))


def percobaan_int_teks():
    """Percobaan 2: int() pada teks."""
    print("== Percobaan 2: int() dari teks ==")
    tampilkan('int("42")', int, "42")
    tampilkan('int("  -7  ")', int, "  -7  ")
    tampilkan('int("+7")', int, "+7")
    tampilkan('int("1_000")', int, "1_000")
    tampilkan('int("3.5")', int, "3.5")
    tampilkan('int("abc")', int, "abc")
    tampilkan('int("")', int, "")
    tampilkan("int(None)", int, None)
    tampilkan("int([1, 2])", int, [1, 2])
    print('int(float("3.9"))          :', int(float("3.9")))


def percobaan_basis():
    """Percobaan 3: int() dengan basis."""
    print("== Percobaan 3: basis ==")
    tampilkan('int("101", 2)', int, "101", 2)
    tampilkan('int("755", 8)', int, "755", 8)
    tampilkan('int("ff", 16)', int, "ff", 16)
    tampilkan('int("FF", 16)', int, "FF", 16)
    tampilkan('int("0xff", 16)', int, "0xff", 16)
    tampilkan('int("0xff", 0)', int, "0xff", 0)
    tampilkan('int("0o755", 0)', int, "0o755", 0)
    tampilkan('int("0b101", 0)', int, "0b101", 0)
    tampilkan('int("zz", 36)', int, "zz", 36)
    tampilkan('int("9", 8)', int, "9", 8)
    tampilkan('int("ff", 37)', int, "ff", 37)
    tampilkan("int(255, 16)", int, 255, 16)
    izin_teks = "640"
    izin = int(izin_teks, 8)
    print(f"izin '{izin_teks}' oktal = {izin} desimal = {izin:09b} biner")
    print("bolak-balik               :", int(hex(255), 16), int(bin(5), 2))


def percobaan_float_teks():
    """Percobaan 4: float() pada teks dan bilangan."""
    print("== Percobaan 4: float() ==")
    tampilkan('float("36.6")', float, "36.6")
    tampilkan('float("  36.6  ")', float, "  36.6  ")
    tampilkan('float("1e3")', float, "1e3")
    tampilkan('float("1.5E-3")', float, "1.5E-3")
    tampilkan('float("1_000.5")', float, "1_000.5")
    tampilkan("float(7)", float, 7)
    tampilkan("float(True)", float, True)
    tampilkan('float("3,5")', float, "3,5")
    tampilkan('float("36.6 C")', float, "36.6 C")
    tampilkan('float("")', float, "")
    tampilkan('baca_desimal_id("3,5")', baca_desimal_id, "3,5")
    tampilkan('baca_desimal_id("3.5")', baca_desimal_id, "3.5")


def percobaan_khusus():
    """Percobaan 5: inf, nan, dan batas float."""
    print("== Percobaan 5: inf dan nan ==")
    tak_hingga = float("inf")
    bukan_angka = float("nan")
    print("inf dan -inf               :", tak_hingga, float("-inf"))
    print("nan                        :", bukan_angka)
    print("inf > 10 ** 100            :", tak_hingga > 10**100)
    print("inf + 1000                 :", tak_hingga + 1000)
    print("inf - inf                  :", tak_hingga - tak_hingga)
    print("nan == nan                 :", bukan_angka == bukan_angka)
    print("nan != nan                 :", bukan_angka != bukan_angka)
    print("1e308 * 10                 :", 1e308 * 10)
    print("10 ** 400 sebagai int      : ada,", len(str(10**400)), "digit")
    tampilkan("float(10 ** 400)", float, 10**400)
    tampilkan("int(inf)", int, tak_hingga)
    tampilkan("int(nan)", int, bukan_angka)
    tampilkan("1 / 0.0", lambda: 1 / 0.0)
    # Suhu ruang dalam °C; nan menandai sensor yang gagal membaca.
    pembacaan = [21.5, bukan_angka, 22.1, bukan_angka, 21.8]
    sah = []
    for p in pembacaan:
        if p == p:  # hanya nan yang tidak sama dengan dirinya sendiri
            sah.append(p)
    print("pembacaan sah (°C)         :", sah)
    print("jumlah gagal baca          :", len(pembacaan) - len(sah))


def percobaan_kompleks():
    """Percobaan 6: complex() dan impedansi listrik."""
    print("== Percobaan 6: complex() ==")
    tampilkan("complex(3, 4)", complex, 3, 4)
    tampilkan("complex(3)", complex, 3)
    tampilkan("complex()", complex)
    tampilkan("complex(1.5, -2)", complex, 1.5, -2)
    tampilkan('complex("3+4j")', complex, "3+4j")
    tampilkan('complex("3 + 4j")', complex, "3 + 4j")
    tampilkan('complex("5")', complex, "5")
    tampilkan("int(3 + 4j)", int, 3 + 4j)
    tampilkan("float(3 + 4j)", float, 3 + 4j)
    # Rangkaian AC: resistansi R = 30 ohm, reaktansi X = 40 ohm.
    z = complex(30, 40)
    tegangan_volt = 220.0
    arus_ampere = tegangan_volt / abs(z)
    print(f"impedansi Z = {z} ohm")
    print(f"R (real) = {z.real} ohm, X (imajiner) = {z.imag} ohm")
    print(f"|Z| = {abs(z):.1f} ohm")
    print(f"I = {tegangan_volt} V / {abs(z):.1f} ohm = {arus_ampere:.2f} A")


def percobaan_satuan_as():
    """Percobaan 7: data teks dari Amerika Serikat ke satuan metrik."""
    print("== Percobaan 7: data dari Amerika Serikat ==")
    fahrenheit = float("98.6")  # suhu tubuh, derajat Fahrenheit
    celsius = fahrenheit_ke_celsius(fahrenheit)
    print(f"suhu tubuh : {fahrenheit} °F = {celsius:.1f} °C")
    print(f"             = {celsius_ke_reaumur(celsius):.2f} °Re")
    print(f"             = {celsius_ke_kelvin(celsius):.2f} K")
    mil = float("26.2")  # jarak lari, mil (mile)
    print(f"jarak lari : {mil} mil = {mil * KM_PER_MIL:.2f} km")
    pon = int("154")  # massa badan, pon (pound, lb)
    print(f"massa      : {pon} pon = {pon * KG_PER_PON:.1f} kg")


def main():
    """Alur utama program."""
    percobaan_potong()
    percobaan_int_teks()
    percobaan_basis()
    percobaan_float_teks()
    percobaan_khusus()
    percobaan_kompleks()
    percobaan_satuan_as()


if __name__ == "__main__":
    main()
