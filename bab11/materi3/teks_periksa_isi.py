#!/usr/bin/env python3
"""Memeriksa jenis karakter: isalpha, isalnum, isdecimal, isdigit,
isnumeric (ditambah isascii).

Isi: lima predikat pada teks dasar, teks kosong, perbedaan isdecimal,
isdigit, dan isnumeric pada angka dari aksara dan simbol lain (beserta
int()), validasi masukan sebelum int() dan kode pos, isalpha pada nama
dan aksara dunia, isalnum pada kode dan rumus kimia, serta error.

Tema: administrasi (formulir dan kode pos), kimia (rumus), bahasa
(nama dan aksara).

Sumber dan label data: seluruh teks adalah data contoh rekaan. Format
kode pos Indonesia (lima digit) adalah pengetahuan umum.
"""

AKSARA = (
    ("Latin", "Indonesia"),
    ("Katakana (Jepang)", "インドネシア"),
    ("Arab", "إندونيسيا"),
    ("Han (Mandarin)", "印度尼西亚"),
    ("Hanacaraka (Jawa)", "ꦲꦤꦕꦫꦏ"),
    ("Devanagari (Hindi)", "इंडोनेशिया"),
)

ANGKA_ANEKA = (
    ("angka biasa 5", "5"),
    ("Arab-Indik 3", "\u0663"),
    ("Devanagari 3", "\u0969"),
    ("lebar penuh 5", "\uff15"),
    ("pangkat dua", "\u00b2"),
    ("indeks bawah dua", "\u2082"),
    ("lingkaran satu", "\u2460"),
    ("pecahan setengah", "\u00bd"),
    ("Romawi empat", "\u2163"),
    ("Han lima", "\u4e94"),
    ("huruf a", "a"),
)

MASUKAN = (
    "25",
    "25 ",
    " 25",
    "-5",
    "+5",
    "3.5",
    "1_000",
    "00123",
    "\u0663",
    "\u00b2",
    "\uff15",
    "",
    "dua puluh",
)

KODE_POS = (
    "40115",
    "4011",
    "401155",
    "40a15",
    "40 115",
    "\u0664\u0660\u0661\u0661\u0665",
)

NAMA = (
    "Budi",
    "Budi Santoso",
    "Budi-Santoso",
    "O'Brien",
    "Siti2",
    "Zo\u00eb",
    "Zoe\u0308",
    "",
)

KODE = (
    "NaCl",
    "H2O",
    "CO2",
    "H\u2082O",
    "Ca(OH)2",
    "ID7788",
    "ID-7788",
    "ID 7788",
    "pengguna_01",
    "7788",
    "",
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def tanda(nilai):
    """Y bila nilai benar, tanda - bila salah (agar kolom ringkas)."""
    return "Y" if nilai else "-"


def ringkas(teks):
    """Ringkasan lima pemeriksaan pada teks."""
    return (
        f"alpha:{tanda(teks.isalpha())} "
        f"alnum:{tanda(teks.isalnum())} "
        f"dec:{tanda(teks.isdecimal())} "
        f"dig:{tanda(teks.isdigit())} "
        f"num:{tanda(teks.isnumeric())}"
    )


def angka_biasa(teks):
    """True bila teks hanya berisi digit 0-9 (minimal satu)."""
    return teks.isascii() and teks.isdecimal()


def bisa_int(teks):
    """True bila int(teks) berhasil (gaya EAFP)."""
    try:
        int(teks)
    except ValueError:
        return False
    return True


def kode_pos_sah(teks):
    """Kode pos Indonesia: tepat lima digit 0-9."""
    return len(teks) == 5 and angka_biasa(teks)


def percobaan_dasar():
    """Percobaan 1: lima predikat pada teks dasar."""
    print("== Percobaan 1: lima predikat ==")
    contoh = (
        "gempa",
        "Gempa7",
        "2026",
        "12.5",
        "-5",
        "gempa bumi",
        "H2O",
        "",
        "  ",
    )
    for teks in contoh:
        print(f"{teks!r:14} {ringkas(teks)}")
    print("-- isascii --")
    for teks in ("abc", "5", "\u00e9", "\u0663", "", " "):
        print(f"{ascii(teks):10} isascii: {teks.isascii()}")
    print("len('')                 :", len(""), "karakter")


def percobaan_angka():
    """Percobaan 2: isdecimal, isdigit, isnumeric pada angka aneka rupa."""
    print("== Percobaan 2: angka aneka rupa ==")
    for label, teks in ANGKA_ANEKA:
        print(f"{label:17} {ascii(teks):10} {ringkas(teks)}")
    print("-- int() pada karakter yang sama --")
    for label, teks in ANGKA_ANEKA:
        coba(f"int({label})", int, teks)


def percobaan_validasi():
    """Percobaan 3: validasi masukan, kode pos, dan nol di depan."""
    print("== Percobaan 3: validasi masukan ==")
    print(
        f"{'masukan':14} {'isdigit':8}{'isdecimal':10}"
        f"{'angka_biasa':12}{'bisa_int'}"
    )
    for teks in MASUKAN:
        a = tanda(teks.isdigit())
        b = tanda(teks.isdecimal())
        c = tanda(angka_biasa(teks))
        d = tanda(bisa_int(teks))
        print(f"{ascii(teks):14} {a:8}{b:10}{c:12}{d}")
    print("-- nol di depan --")
    mentah = "00123"
    print("teks                   :", mentah, "|", len(mentah), "karakter")
    print("int(teks)              :", int(mentah))
    kembali = str(int(mentah))
    print("str(int(teks))         :", kembali, "|", len(kembali), "karakter")
    print("sama dengan asli?      :", kembali == mentah)
    print("-- kode pos (lima digit 0-9) --")
    for kode in KODE_POS:
        sah = kode_pos_sah(kode)
        tanpa_ascii = len(kode) == 5 and kode.isdecimal()
        print(
            f"{ascii(kode):26} {len(kode)} karakter | sah: {sah!s:5}"
            f" | tanpa isascii: {tanpa_ascii}"
        )


def percobaan_huruf():
    """Percobaan 4: isalpha pada nama dan aksara dunia."""
    print("== Percobaan 4: isalpha ==")
    for nama in NAMA:
        print(
            f"{ascii(nama):16} {len(nama):2} karakter" f" | isalpha: {nama.isalpha()}"
        )
    print("-- aksara dunia --")
    for label, teks in AKSARA:
        print(f"{label:20}: {len(teks):2} karakter" f" | isalpha: {teks.isalpha()}")


def percobaan_alnum():
    """Percobaan 5: isalnum pada kode dan rumus kimia."""
    print("== Percobaan 5: isalnum ==")
    for kode in KODE:
        print(
            f"{ascii(kode):16} alnum: {tanda(kode.isalnum())}"
            f" | alpha: {tanda(kode.isalpha())}"
            f" | dec: {tanda(kode.isdecimal())}"
        )


def percobaan_error():
    """Percobaan 6: salah argumen dan salah jenis objek."""
    print("== Percobaan 6: error ==")
    coba("'abc'.isalpha(1)", "abc".isalpha, 1)
    coba("(5).isdigit()", lambda: (5).isdigit())
    coba("None.isalpha()", lambda: None.isalpha())
    coba("str.isalpha(5)", str.isalpha, 5)
    coba("b'123'.isdigit()", b"123".isdigit)
    coba("b'abc'.isalpha()", b"abc".isalpha)
    coba("b'123'.isdecimal()", lambda: b"123".isdecimal())
    coba("b'123'.isnumeric()", lambda: b"123".isnumeric())


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_angka()
    percobaan_validasi()
    percobaan_huruf()
    percobaan_alnum()
    percobaan_error()


if __name__ == "__main__":
    main()
