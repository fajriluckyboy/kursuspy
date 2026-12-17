#!/usr/bin/env python3
"""bin(), oct(), hex(): bilangan yang sama, penulisan berbeda.

Tema: izin file Linux (chmod), pembacaan ADC 10-bit pada sensor
bertegangan acuan 5,0 volt, dan warna layar RGB.
"""

# Tegangan acuan ADC dalam volt (V), besaran turunan listrik.
TEGANGAN_ACUAN_VOLT = 5.0


def izin_teks(mode):
    """Ubah angka izin (contoh 0o755) menjadi teks seperti rwxr-xr-x."""
    teks = ""
    for geser in (6, 3, 0):
        # ambil tiga bit untuk satu kelompok: pemilik, grup, lainnya
        bagian = (mode >> geser) & 0b111
        teks += "r" if bagian & 0b100 else "-"
        teks += "w" if bagian & 0b010 else "-"
        teks += "x" if bagian & 0b001 else "-"
    return teks


def adc_ke_volt(pembacaan, jumlah_bit=10):
    """Ubah pembacaan ADC menjadi tegangan dalam volt (V)."""
    nilai_maks = 2**jumlah_bit - 1
    return pembacaan / nilai_maks * TEGANGAN_ACUAN_VOLT


def hex_warna(merah, hijau, biru):
    """Rangkai kode warna web #RRGGBB dari tiga kanal (0 sampai 255)."""
    return f"#{merah:02X}{hijau:02X}{biru:02X}"


def percobaan_dasar():
    """Percobaan 1: tiga fungsi pada beberapa bilangan."""
    print("== Percobaan 1: bin, oct, hex ==")
    for n in (0, 5, 10, 255, 256, 1024, -5):
        print(f"{n:5} | {bin(n):13} | {oct(n):9} | {hex(n):8}")
    print("tipe hasil bin(5)  :", type(bin(5)).__name__)
    print("0b101 == 5         :", 0b101 == 5)
    print("0o17 == 15         :", 0o17 == 15)
    print("0xff == 255        :", 0xFF == 255)


def percobaan_format():
    """Percobaan 2: f-string untuk basis lain."""
    print("== Percobaan 2: f-string ==")
    n = 5
    print(f"b          : {n:b}")
    print(f"#b         : {n:#b}")
    print(f"08b        : {n:08b}")
    angka = 255
    print(f"x          : {angka:x}")
    print(f"X          : {angka:X}")
    print(f"#x         : {angka:#x}")
    print(f"06X        : {10:06X}")
    print(f"o          : {493:o}")
    print("bin(5)[2:] == f'{5:b}'    :", bin(5)[2:] == f"{5:b}")
    print("bin(-5)[2:]               :", bin(-5)[2:])
    print("f'{-5:b}'                 :", f"{-5:b}")


def percobaan_izin():
    """Percobaan 3: izin file Linux dari angka oktal."""
    print("== Percobaan 3: izin file ==")
    for mode in (0o755, 0o644, 0o600, 0o777, 0o000):
        print(
            f"chmod {mode:03o} -> {izin_teks(mode)}  "
            f"| oct: {oct(mode)} | bin: {mode:09b}"
        )


def percobaan_sensor():
    """Percobaan 4: pembacaan ADC 10-bit dan tegangannya."""
    print("== Percobaan 4: ADC 10-bit ==")
    print("jumlah nilai    :", 2**10, "level")
    print("pembacaan | biner         | bit | tegangan")
    for p in (0, 1, 256, 512, 1023):
        print(f"{p:9} | {bin(p):13} | {p.bit_length():3} | " f"{adc_ke_volt(p):.3f} V")


def percobaan_warna():
    """Percobaan 5: warna layar dalam heksadesimal."""
    print("== Percobaan 5: warna RGB ==")
    daftar = [
        ("merah", 255, 0, 0),
        ("oranye", 255, 136, 0),
        ("putih", 255, 255, 255),
        ("hitam", 0, 0, 0),
    ]
    for nama, r, g, b in daftar:
        print(f"{nama:7}: R={r:3} G={g:3} B={b:3} -> {hex_warna(r, g, b)}")
    warna = 0xFF8800
    merah = (warna >> 16) & 0xFF
    hijau = (warna >> 8) & 0xFF
    biru = warna & 0xFF
    print("dibongkar dari", hex(warna), ":", merah, hijau, biru)
    print("(intensitas tiap kanal 0 sampai 255, tanpa satuan)")


def percobaan_batas():
    """Percobaan 6: masukan yang bukan bilangan bulat."""
    print("== Percobaan 6: batas ==")
    for isi in (3.5, "5", None, True):
        try:
            print(repr(isi), "->", bin(isi))
        except TypeError as e:
            print(repr(isi), "-> TypeError:", e)


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_format()
    percobaan_izin()
    percobaan_sensor()
    percobaan_warna()
    percobaan_batas()


if __name__ == "__main__":
    main()
