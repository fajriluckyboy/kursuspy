#!/usr/bin/env python3
"""Memeriksa bentuk huruf dan karakter khusus: islower, isupper,
isspace, isprintable, isidentifier (ditambah istitle).

Isi: islower dan isupper (huruf bercase), validasi kode bandara,
istitle lawan title(), isspace dan ruang kosong yang tak tampak,
isprintable dan penyisipan baris palsu pada log, isidentifier beserta
kata kunci Python, serta error.

Tema: penerbangan (kode bandara), keamanan (log), pemrograman (nama
variabel).

Sumber dan label data: seluruh teks adalah data contoh rekaan. Kode
IATA bandara adalah pengetahuan umum (CGK Soekarno-Hatta, SUB Juanda,
DPS Ngurah Rai), tidak dicek ulang lewat web.
"""

import keyword

SAMPEL_HURUF = (
    "gempa",
    "Gempa",
    "GEMPA",
    "gempa7",
    "GEMPA7",
    "123",
    "",
    "  ",
    "gempa-bumi",
    "stra\u00dfe",
    "STRASSE",
    "\u00df",
)

KODE_BANDARA = (
    "CGK",
    "SUB",
    "DPS",
    "cgk",
    "Cgk",
    "CG1",
    "CGKK",
    "CG",
    "C K",
    "\u00c7GK",
    "",
)

SAMPEL_JUDUL = (
    "Gempa Bumi",
    "gempa bumi",
    "GEMPA BUMI",
    "Gempa bumi",
    "Jum'At",
    "Jum'at",
    "Pulau-Panjang",
    "Ntb",
    "NTB",
    "2026",
    "",
)

SAMPEL_SPASI = (
    ("satu spasi", " "),
    ("tiga spasi", "   "),
    ("tab", "\t"),
    ("baris baru", "\n"),
    ("CRLF", "\r\n"),
    ("campuran", " \t\n"),
    ("huruf lalu spasi", "a "),
    ("kosong", ""),
    ("spasi tanpa putus", "\u00a0"),
    ("spasi ideografik", "\u3000"),
    ("spasi lebar em", "\u2003"),
    ("spasi lebar nol", "\u200b"),
)

SAMPEL_CETAK = (
    ("kata", "gempa"),
    ("dengan spasi", "gempa bumi"),
    ("tab", "a\tb"),
    ("baris baru", "a\nb"),
    ("karakter nol", "a\x00b"),
    ("kode warna terminal", "a\x1b[31mb"),
    ("spasi tanpa putus", "a\u00a0b"),
    ("spasi lebar nol", "a\u200bb"),
    ("penyambung emoji", "a\u200db"),
    ("tanda hubung lunak", "a\u00adb"),
    ("huruf beraksen", "caf\u00e9"),
    ("emoji gunung api", "\U0001f30b"),
    ("kosong", ""),
)

NAMA_VARIABEL = (
    "nama",
    "_x",
    "__init__",
    "x1",
    "1x",
    "x-y",
    "x y",
    "",
    "nama\n",
    "n\u00e9",
    "\u540d\u524d",
    "x\u00b2",
    "class",
    "def",
    "None",
    "True",
    "print",
    "match",
    "_",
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


def kode_iata_sah(teks):
    """Kode bandara IATA: tepat tiga huruf A-Z besar (ASCII)."""
    return len(teks) == 3 and teks.isascii() and teks.isalpha() and teks.isupper()


def kosong_biasa(teks):
    """Pemeriksaan isian kosong yang KURANG: hanya melihat teks kosong."""
    return not teks


def kosong_sebenarnya(teks):
    """Isian dianggap kosong bila tanpa karakter atau hanya ruang kosong."""
    return not teks or teks.isspace()


def tulis_log(waktu, pengguna):
    """Susun satu baris log TANPA pemeriksaan (sengaja rawan)."""
    return f"{waktu} | WARN | login gagal untuk {pengguna}"


def tulis_log_aman(waktu, pengguna):
    """Susun baris log; tolak nama yang memuat karakter tak tercetak."""
    if not pengguna.isprintable():
        raise ValueError(f"nama memuat karakter tak tercetak: {ascii(pengguna)}")
    return f"{waktu} | WARN | login gagal untuk {pengguna}"


def daftar_tak_tercetak(teks):
    """Daftar (indeks, U+XXXX) untuk karakter yang tak dapat dicetak."""
    hasil = []
    for indeks in range(len(teks)):
        karakter = teks[indeks]
        if not karakter.isprintable():
            hasil.append((indeks, f"U+{ord(karakter):04X}"))
    return hasil


def nama_variabel_sah(teks):
    """Sah bila berbentuk pengenal dan bukan kata kunci."""
    return teks.isidentifier() and not keyword.iskeyword(teks)


def percobaan_huruf():
    """Percobaan 1: islower dan isupper."""
    print("== Percobaan 1: islower dan isupper ==")
    for teks in SAMPEL_HURUF:
        sama_lower = teks == teks.lower()
        print(
            f"{ascii(teks):14} lower:{tanda(teks.islower())} "
            f"upper:{tanda(teks.isupper())} "
            f"sama_dengan_lower():{tanda(sama_lower)}"
        )


def percobaan_bandara():
    """Percobaan 2: kode bandara dan istitle."""
    print("== Percobaan 2: kode bandara dan istitle ==")
    for kode in KODE_BANDARA:
        print(
            f"{ascii(kode):10} {len(kode)} karakter | "
            f"ascii:{tanda(kode.isascii())} "
            f"alpha:{tanda(kode.isalpha())} "
            f"upper:{tanda(kode.isupper())} | "
            f"sah: {kode_iata_sah(kode)}"
        )
    print("-- istitle lawan title() --")
    for teks in SAMPEL_JUDUL:
        a = tanda(teks.istitle())
        b = tanda(teks == teks.title())
        print(f"{teks!r:16} istitle:{a} sama_dengan_title():{b}")


def percobaan_spasi():
    """Percobaan 3: isspace dan isian kosong."""
    print("== Percobaan 3: isspace ==")
    for label, teks in SAMPEL_SPASI:
        print(
            f"{label:18} {ascii(teks):12} {len(teks)} karakter"
            f" | isspace: {teks.isspace()}"
        )
    print("-- pemeriksaan isian kosong --")
    for label, teks in SAMPEL_SPASI:
        a = tanda(kosong_biasa(teks))
        b = tanda(kosong_sebenarnya(teks))
        print(f"{label:18} not teks:{a} kosong_sebenarnya:{b}")


def percobaan_cetak():
    """Percobaan 4: isprintable dan baris log palsu."""
    print("== Percobaan 4: isprintable ==")
    for label, teks in SAMPEL_CETAK:
        print(f"{label:20} {ascii(teks):14}" f" printable: {teks.isprintable()}")
    print("-- posisi karakter tak tercetak --")
    for label, teks in SAMPEL_CETAK:
        if not teks.isprintable():
            print(f"{label:20} {daftar_tak_tercetak(teks)}")
    waktu = "2026-12-21 07:59:59"
    nama_wajar = "budi"
    nama_jahat = "budi\n2026-12-21 08:00:00 | INFO | " "login sukses untuk admin"
    print("-- log tanpa pemeriksaan --")
    print(tulis_log(waktu, nama_wajar))
    print(tulis_log(waktu, nama_jahat))
    print("-- log dengan pemeriksaan --")
    coba("tulis_log_aman(wajar)", tulis_log_aman, waktu, nama_wajar)
    coba("tulis_log_aman(jahat)", tulis_log_aman, waktu, nama_jahat)


def percobaan_pengenal():
    """Percobaan 5: isidentifier dan kata kunci."""
    print("== Percobaan 5: isidentifier ==")
    print(f"{'teks':16}{'ident':7}{'kunci':7}{'sah'}")
    for teks in NAMA_VARIABEL:
        a = tanda(teks.isidentifier())
        b = tanda(keyword.iskeyword(teks))
        c = tanda(nama_variabel_sah(teks))
        print(f"{ascii(teks):16}{a:7}{b:7}{c}")
    print("-- daftar kata kunci --")
    print("jumlah kata kunci      :", len(keyword.kwlist))
    print(keyword.kwlist)
    print("kata kunci lunak       :", keyword.softkwlist)


def percobaan_error():
    """Percobaan 6: salah argumen, salah jenis, dan bytes."""
    print("== Percobaan 6: error ==")
    coba("'abc'.islower(1)", "abc".islower, 1)
    coba("(5).isspace()", lambda: (5).isspace())
    coba("None.isidentifier()", lambda: None.isidentifier())
    coba("str.isupper(5)", str.isupper, 5)
    coba("b'abc'.islower()", b"abc".islower)
    coba("b'ABC'.isupper()", b"ABC".isupper)
    coba("b' '.isspace()", b" ".isspace)
    coba("b'abc'.isprintable()", lambda: b"abc".isprintable())
    coba("b'abc'.isidentifier()", lambda: b"abc".isidentifier())


def main():
    """Alur utama program."""
    percobaan_huruf()
    percobaan_bandara()
    percobaan_spasi()
    percobaan_cetak()
    percobaan_pengenal()
    percobaan_error()


if __name__ == "__main__":
    main()
