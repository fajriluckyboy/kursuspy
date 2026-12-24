#!/usr/bin/env python3
"""Menata lebar teks: ljust, rjust, center, zfill.

Isi: ljust, rjust, center (pengisi, lebar lebih kecil dari teks, teks
kosong), sisa ganjil pada center lawan f-string, zfill (tanda, teks
bukan angka), tabel unsur kimia berkolom (metode lawan f-string),
penerapan zfill (waktu, nomor tiket, biner, warna), batas lebar
tampilan (huruf Han dan karakter siluman), dan error.

Tema: kimia (tabel unsur), waktu, komputer (biner dan warna).

Sumber dan label data: nama, simbol, dan nomor atom unsur adalah
pengetahuan umum. Massa molar (g/mol) dibulatkan, PERKIRAAN, tidak
dicek ulang lewat web. Data lain adalah data contoh rekaan.
"""

# (nomor atom, simbol, nama, massa molar dalam g/mol)
UNSUR = (
    (1, "H", "Hidrogen", 1.008),
    (2, "He", "Helium", 4.0026),
    (3, "Li", "Litium", 6.94),
    (6, "C", "Karbon", 12.011),
    (8, "O", "Oksigen", 15.999),
    (11, "Na", "Natrium", 22.99),
    (26, "Fe", "Besi", 55.845),
    (79, "Au", "Emas", 196.97),
)

WAKTU = ((8, 5, 9), (0, 0, 0), (23, 59, 59), (12, 30, 7))

WARNA = ((255, 128, 0), (0, 0, 0), (10, 200, 5))


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:30} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:30} -> {hasil!r}")


def batas(teks):
    """Apit teks dengan tanda | agar pengisi terlihat."""
    return f"|{teks}|"


def lebar_kolom(judul, isi):
    """Lebar kolom: yang terpanjang antara judul dan semua isinya."""
    terpanjang = len(judul)
    for teks in isi:
        if len(teks) > terpanjang:
            terpanjang = len(teks)
    return terpanjang


def baris_metode(kolom, lebar):
    """Satu baris tabel, disusun dengan metode rjust, center, ljust."""
    nomor, simbol, nama, massa = kolom
    return (
        nomor.rjust(lebar[0])
        + " | "
        + simbol.center(lebar[1])
        + " | "
        + nama.ljust(lebar[2])
        + " | "
        + massa.rjust(lebar[3])
    )


def baris_fstring(kolom, lebar):
    """Satu baris tabel, disusun dengan f-string."""
    nomor, simbol, nama, massa = kolom
    return (
        f"{nomor:>{lebar[0]}} | {simbol:^{lebar[1]}} | "
        f"{nama:<{lebar[2]}} | {massa:>{lebar[3]}}"
    )


def waktu(jam, menit, detik):
    """Format hh:mm:ss lewat zfill."""
    j = str(jam).zfill(2)
    m = str(menit).zfill(2)
    d = str(detik).zfill(2)
    return f"{j}:{m}:{d}"


def warna(merah, hijau, biru):
    """Kode warna #RRGGBB dari tiga komponen 0-255 (lewat zfill)."""
    komponen = ""
    for nilai in (merah, hijau, biru):
        komponen += hex(nilai)[2:].zfill(2).upper()
    return "#" + komponen


def percobaan_dasar():
    """Percobaan 1: ljust, rjust, center."""
    print("== Percobaan 1: ljust, rjust, center ==")
    teks = "gempa"
    print("teks                   :", repr(teks))
    print("len                    :", len(teks), "karakter")
    print("ljust(10)              :", batas(teks.ljust(10)))
    print("rjust(10)              :", batas(teks.rjust(10)))
    print("center(10)             :", batas(teks.center(10)))
    print("ljust(10, '.')         :", batas(teks.ljust(10, ".")))
    print("rjust(10, '*')         :", batas(teks.rjust(10, "*")))
    print("center(10, '=')        :", batas(teks.center(10, "=")))
    print("-- lebar sama atau lebih kecil dari panjang --")
    print("ljust(5)               :", batas(teks.ljust(5)))
    print("ljust(3)               :", batas(teks.ljust(3)))
    print("ljust(0)               :", batas(teks.ljust(0)))
    print("ljust(-4)              :", batas(teks.ljust(-4)))
    print("-- teks kosong --")
    print("''.ljust(4, '-')       :", batas("".ljust(4, "-")))
    print("''.center(4, '-')      :", batas("".center(4, "-")))
    print("-- panjang hasil lawan max(lebar, panjang) --")
    for lebar in (0, 3, 5, 6, 12):
        hasil = teks.ljust(lebar)
        cocok = len(hasil) == max(len(teks), lebar)
        print(f"lebar {lebar:2} -> {len(hasil):2} karakter | cocok: {cocok}")
    print("teks sesudah semua     :", repr(teks))


def percobaan_tengah():
    """Percobaan 2: sisa ganjil pada center lawan f-string."""
    print("== Percobaan 2: sisa ganjil pada center ==")
    for teks in ("ab", "abc"):
        print(f"teks {teks!r} ({len(teks)} karakter)")
        for lebar in range(len(teks), len(teks) + 6):
            metode = teks.center(lebar, ".")
            fstring = f"{teks:.^{lebar}}"
            sama = metode == fstring
            print(f"  lebar {lebar}: {batas(metode)} {batas(fstring)}" f" sama: {sama}")


def percobaan_zfill():
    """Percobaan 3: zfill dan perlakuan tanda."""
    print("== Percobaan 3: zfill ==")
    contoh = ("7", "42", "12345", "-5", "+5", "-", "", "abc", "3.5", "\u0663")
    for teks in contoh:
        print(f"{ascii(teks):10} zfill(5): {ascii(teks.zfill(5))}")
    print("-- lebar tidak lebih besar dari panjang --")
    print("'12345'.zfill(3)       :", "12345".zfill(3))
    print("'12345'.zfill(0)       :", "12345".zfill(0))
    print("'12345'.zfill(-2)      :", "12345".zfill(-2))
    print("-- zfill lawan f-string --")
    for angka in (7, 42, -5):
        a = str(angka).zfill(5)
        b = f"{angka:05d}"
        print(f"{angka:3} zfill: {a} | 05d: {b} | sama: {a == b}")
    print("-- rjust dengan pengisi nol --")
    print("'42'.ljust(5, '0')     :", "42".ljust(5, "0"))
    print("'42'.rjust(5, '0')     :", "42".rjust(5, "0"))
    print("'-5'.rjust(5, '0')     :", "-5".rjust(5, "0"))
    print("'-5'.zfill(5)          :", "-5".zfill(5))
    print("-- urutan abjad --")
    print("sorted angka biasa     :", sorted(["9", "10", "100", "2"]))
    print(
        "sorted dengan zfill(3) :",
        sorted(["9".zfill(3), "10".zfill(3), "100".zfill(3), "2".zfill(3)]),
    )


def percobaan_tabel():
    """Percobaan 4: tabel unsur berkolom."""
    print("== Percobaan 4: tabel unsur ==")
    judul = ("No", "Simbol", "Nama", "Massa (g/mol)")
    data = []
    for nomor, simbol, nama, massa in UNSUR:
        data.append((str(nomor), simbol, nama, str(massa)))
    lebar = []
    for indeks in range(4):
        isi = []
        for baris in data:
            isi.append(baris[indeks])
        lebar.append(lebar_kolom(judul[indeks], isi))
    total = sum(lebar) + 3 * 3
    print("lebar kolom            :", lebar, "karakter")
    print("lebar total            :", total, "karakter")
    print(batas("TABEL UNSUR".center(total, "=")))
    print(baris_metode(judul, lebar))
    print("-" * total)
    for baris in data:
        print(baris_metode(baris, lebar))
    print("-" * total)
    print("-- metode lawan f-string --")
    semua_sama = True
    for baris in data:
        if baris_metode(baris, lebar) != baris_fstring(baris, lebar):
            semua_sama = False
    print("semua baris sama       :", semua_sama)
    print("-- kolom nama dengan titik pengisi --")
    for baris in data:
        print(baris[2].ljust(lebar[2] + 2, ".") + baris[3].rjust(lebar[3]))


def percobaan_terapan():
    """Percobaan 5: waktu, nomor tiket, biner, warna."""
    print("== Percobaan 5: penerapan zfill ==")
    print("-- waktu hh:mm:ss (WIB) --")
    for jam, menit, detik in WAKTU:
        cara1 = waktu(jam, menit, detik)
        cara2 = f"{jam:02d}:{menit:02d}:{detik:02d}"
        print(
            f"{jam:2} {menit:2} {detik:2} -> {cara1} | {cara2}"
            f" | sama: {cara1 == cara2}"
        )
    print("-- nomor tiket (lebar 5) --")
    for nomor in (1, 42, 12345, 123456):
        tiket = "TKT-" + str(nomor).zfill(5)
        print(f"{nomor:7} -> {tiket} | {len(tiket)} karakter")
    print("-- biner 8 bit --")
    for n in (5, 255, 256, -5):
        biner = bin(n)[2:].zfill(8)
        benar = f"{n:08b}"
        print(f"{n:4} bin()[2:].zfill(8): {biner:12} | f-string: {benar}")
    print("-- warna #RRGGBB (komponen 0-255) --")
    for merah, hijau, biru in WARNA:
        cara1 = warna(merah, hijau, biru)
        cara2 = f"#{merah:02X}{hijau:02X}{biru:02X}"
        print(
            f"({merah:3}, {hijau:3}, {biru:3}) -> {cara1} | {cara2}"
            f" | sama: {cara1 == cara2}"
        )


def percobaan_batas():
    """Percobaan 6: batas lebar tampilan."""
    print("== Percobaan 6: lebar tampilan lawan jumlah karakter ==")
    contoh = (
        ("Latin", "Tokyo"),
        ("Han (Tokyo)", "\u6771\u4eac"),
        ("spasi lebar nol", "To\u200bkyo"),
        ("huruf terpisah", "Zoe\u0308"),
    )
    for label, teks in contoh:
        hasil = teks.ljust(8, ".")
        print(f"|{hasil}| {len(teks)} -> {len(hasil)} karakter | {label}")
        print(f"   {ascii(teks)}")


def percobaan_error():
    """Percobaan 7: error argumen."""
    print("== Percobaan 7: error ==")
    teks = "a"
    coba("ljust(5, 'ab')", teks.ljust, 5, "ab")
    coba("ljust(5, '')", teks.ljust, 5, "")
    coba("ljust(5, 0)", teks.ljust, 5, 0)
    coba("ljust(5, None)", teks.ljust, 5, None)
    coba("ljust('5')", teks.ljust, "5")
    coba("ljust(5.0)", teks.ljust, 5.0)
    coba("ljust(None)", teks.ljust, None)
    coba("ljust()", teks.ljust)
    coba("ljust(5, '*', 1)", teks.ljust, 5, "*", 1)
    coba("ljust(5, fillchar='*')", teks.ljust, 5, fillchar="*")
    coba("ljust(width=5)", teks.ljust, width=5)
    coba("center(5, 'ab')", teks.center, 5, "ab")
    coba("rjust(5.5)", teks.rjust, 5.5)
    coba("zfill('5')", teks.zfill, "5")
    coba("zfill(1.5)", teks.zfill, 1.5)
    coba("zfill()", teks.zfill)
    coba("zfill(5, '0')", teks.zfill, 5, "0")
    coba("zfill(width=5)", teks.zfill, width=5)
    coba("(5).zfill(3)", lambda: (5).zfill(3))
    coba("(5).ljust(3)", lambda: (5).ljust(3))


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_tengah()
    percobaan_zfill()
    percobaan_tabel()
    percobaan_terapan()
    percobaan_batas()
    percobaan_error()


if __name__ == "__main__":
    main()
