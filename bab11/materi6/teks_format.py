#!/usr/bin/env python3
"""Mengisi templat teks dengan str.format.

Isi: penomoran otomatis dan manual, argumen bernama, kamus, indeks dan
atribut, spesifikasi format, konversi, kurung kurawal ganda, templat
yang dipakai ulang, perbandingan dengan f-string, serta error.

Tema: cuaca (suhu Celsius dan Kelvin) dan astronomi (jarak planet).

Sumber dan label data: data cuaca adalah data contoh rekaan. Jarak
planet dibulatkan, PERKIRAAN, tidak dicek ulang lewat web. Kecepatan
cahaya 299.792.458 m/s adalah nilai tepat.
"""

C_CAHAYA = 299_792_458  # meter per detik
AU_M = 149_597_870_700  # meter

TEMPLAT_CUACA = "{kota:<10}|{suhu:6.1f} °C|{kelvin:7.2f} K|{lembap:3d} %"

TEMPLAT_PLANET = "{nama:<8}|{juta_km:7.1f} juta km|{au:6.3f} AU|{menit:6.2f} menit"

CUACA = (
    {"kota": "Bandung", "suhu": 25.4, "lembap": 82},
    {"kota": "Jakarta", "suhu": 32.5, "lembap": 78},
    {"kota": "Medan", "suhu": 31.2, "lembap": 90},
)

PLANET = (
    ("Merkurius", 57.9),
    ("Bumi", 149.6),
    ("Jupiter", 778.5),
    ("Neptunus", 4495.1),
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (
        TypeError,
        ValueError,
        AttributeError,
        KeyError,
        IndexError,
    ) as e:
        print(f"{label:30} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:30} -> {ascii(hasil)}")


def percobaan_posisi():
    """Percobaan 1: penomoran otomatis dan manual."""
    print("== Percobaan 1: posisi ==")
    coba("'{} dan {}'", "{} dan {}".format, "air", "api")
    coba("'{1} dan {0}'", "{1} dan {0}".format, "air", "api")
    coba("'{0}, {0}, {1}'", "{0}, {0}, {1}".format, "hai", "Fajri")
    coba("argumen berlebih", "{}".format, "a", "b", "c")
    pasangan = ("kiri", "kanan")
    coba("dibongkar dengan *", "{} | {}".format, *pasangan)
    templat = "Halo, {}"
    hasil = templat.format("Fajri")
    print("templat sesudah        :", repr(templat))
    print("hasil                  :", repr(hasil))


def percobaan_nama():
    """Percobaan 2: argumen bernama, kamus, indeks, dan atribut."""
    print("== Percobaan 2: nama, kamus, indeks, atribut ==")
    data = {"kota": "Bandung", "suhu": 25.4}
    templat = "{kota} bersuhu {suhu} °C"
    print(templat.format(kota="Medan", suhu=31.2))
    print(templat.format(**data))
    print(templat.format_map(data))
    print("elemen ke-1            : {0[1]}".format(["a", "b", "c"]))
    print("isi kamus              : {d[kota]}".format(d=data))
    print("real {0.real}, imag {0.imag}".format(3 + 4j))
    coba("nilai berisi kurawal", "{a}".format, a="{b}")


def percobaan_spesifikasi():
    """Percobaan 3: rata, lebar, tanda, ribuan, desimal, dan basis."""
    print("== Percobaan 3: spesifikasi ==")
    kasus = (
        ("{:<10}", "gempa"),
        ("{:>10}", "gempa"),
        ("{:^10}", "gempa"),
        ("{:*^11}", "gempa"),
        ("{:.3}", "gempa"),
        ("{:0>5}", "42"),
        ("{:05}", -42),
        ("{:=+8}", 42),
        ("{:+d}", 42),
        ("{: d}", 42),
        ("{:,}", C_CAHAYA),
        ("{:_}", C_CAHAYA),
        ("{:.2f}", 3.14159),
        ("{:10.3f}", 3.14159),
        ("{:010.3f}", -3.14159),
        ("{:.1%}", 0.8765),
        ("{:.3e}", AU_M),
        ("{:g}", 0.0000123),
        ("{:b}", 10),
        ("{:#010b}", 10),
        ("{:o}", 493),
        ("{:#x}", 255),
        ("{:X}", 255),
    )
    for templat, nilai in kasus:
        label = f"{templat} <- {nilai!r}"
        coba(label, templat.format, nilai)
    print("-- fungsi bawaan format() --")
    coba("format(C_CAHAYA, ',')", format, C_CAHAYA, ",")
    coba("format(0.5, '.0%')", format, 0.5, ".0%")


def percobaan_konversi():
    """Percobaan 4: konversi, kurawal ganda, dan lebar bertingkat."""
    print("== Percobaan 4: konversi dan kurawal ==")
    siluman = "a\u200bb"
    print("{!s}".format(siluman))
    print("{!r}".format(siluman))
    print("{!a}".format(siluman))
    coba("kurawal ganda", "{{}}".format)
    coba("kurawal di sekitar nilai", "{{{}}}".format, 7)
    coba("bentuk mirip JSON", '{{"id": {}}}'.format, 5)
    for lebar in (6, 12):
        coba(f"lebar {lebar}", "{:>{w}}|".format, "api", w=lebar)


def percobaan_cuaca():
    """Percobaan 5: satu templat untuk banyak data."""
    print("== Percobaan 5: templat cuaca ==")
    for data in CUACA:
        kelvin = data["suhu"] + 273.15
        print(TEMPLAT_CUACA.format(kelvin=kelvin, **data))


def percobaan_planet():
    """Percobaan 6: jarak planet dan waktu tempuh cahaya."""
    print("== Percobaan 6: templat planet ==")
    for nama, juta_km in PLANET:
        meter = juta_km * 1_000_000 * 1000
        baris = TEMPLAT_PLANET.format(
            nama=nama,
            juta_km=juta_km,
            au=meter / AU_M,
            menit=meter / C_CAHAYA / 60,
        )
        print(baris)


def percobaan_banding():
    """Percobaan 7: waktu pengisian f-string dan format."""
    print("== Percobaan 7: f-string lawan format ==")
    kota = "Bandung"
    templat = "Kota: {kota}"
    hasil_f = f"Kota: {kota}"
    kota = "Medan"
    print("f-string               :", hasil_f)
    print("format                 :", templat.format(kota=kota))
    print("templat                :", templat)


def percobaan_error():
    """Percobaan 8: templat dan data yang tidak cocok."""
    print("== Percobaan 8: error ==")
    coba("kurang argumen", "{} {}".format, "a")
    coba("nama tidak diberi", "{nama}".format)
    coba("nama diberi posisional", "{nama}".format, "x")
    coba("campur {} {0}", "{} {0}".format, "a")
    coba("campur {0} {}", "{0} {}".format, "a", "b")
    coba("{:d} untuk teks", "{:d}".format, "5")
    coba("{:d} untuk float", "{:d}".format, 2.5)
    coba("{:.2d}", "{:.2d}".format, 5)
    coba("{:,} untuk teks", "{:,}".format, "abc")
    coba("{:,b}", "{:,b}".format, 10)
    coba("{:>5} untuk None", "{:>5}".format, None)
    coba("kurawal buka sendirian", "{".format)
    coba("kurawal tutup sendirian", "}".format)
    coba("konversi !x", "{!x}".format, 1)
    coba("atribut tidak ada", "{0.hilang}".format, 1)
    coba("indeks negatif {0[-1]}", "{0[-1]}".format, [1, 2])
    coba("kunci pakai kutip", "{d['k']}".format, d={"k": 1})
    coba("lebar tidak diberi", "{:>{}}".format, "a")


def main():
    """Alur utama program."""
    percobaan_posisi()
    percobaan_nama()
    percobaan_spesifikasi()
    percobaan_konversi()
    percobaan_cuaca()
    percobaan_planet()
    percobaan_banding()
    percobaan_error()


if __name__ == "__main__":
    main()
