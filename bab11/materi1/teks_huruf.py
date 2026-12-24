#!/usr/bin/env python3
"""Huruf besar kecil pada str: capitalize, lower, upper, title, swapcase.

Isi: kelima metode pada satu kalimat, kasus tepi capitalize, jebakan
title (tanda hubung, apostrof, singkatan, satuan), merapikan nama
provinsi, simbol kimia yang bermakna menurut huruf besar kecilnya,
perilaku Unicode (panjang bisa berubah), pencocokan tanpa peduli huruf
besar kecil, dan error.

Tema: sejarah (Proklamasi), geografi (provinsi), kimia (simbol unsur),
bahasa (Jerman, Turki, Yunani).

Sumber dan label data (diakses 17 Des 2026):
- Kalimat Proklamasi 17 Agustus 1945, versi ketikan, ejaan lama
  (detik.com dan jawapos.com).
- Nama provinsi: nama resmi. Isian berhuruf acak: data contoh rekaan.
- Simbol unsur: konvensi IUPAC. Massa molar (g/mol): massa atom baku
  dibulatkan, PERKIRAAN. CO = karbon monoksida, Co = kobalt.
- Kasus Unicode: contoh dari aturan huruf besar kecil Unicode.
"""

PROKLAMASI = "Kami bangsa Indonesia dengan ini menjatakan " "Kemerdekaan Indonesia."

PROVINSI_KOTOR = (
    "NUSA TENGGARA BARAT",
    "kepulauan bangka belitung",
    "daerah ISTIMEWA yogyakarta",
    "Sulawesi utara",
    "dki jakarta",
)

# kode: (nama zat, massa molar dalam g/mol)
ZAT = {
    "CO": ("karbon monoksida", 28.010),
    "Co": ("kobalt", 58.933),
    "NaCl": ("natrium klorida", 58.44),
    "Hg": ("raksa", 200.59),
}


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError, KeyError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_dasar():
    """Percobaan 1: kelima metode pada satu kalimat."""
    print("== Percobaan 1: kelima metode ==")
    teks = PROKLAMASI
    print("asli       :", teks)
    print("capitalize :", teks.capitalize())
    print("lower      :", teks.lower())
    print("upper      :", teks.upper())
    print("title      :", teks.title())
    print("swapcase   :", teks.swapcase())
    print("asli lagi  :", teks)
    print("panjang asli     :", len(teks), "karakter")
    print("panjang upper    :", len(teks.upper()), "karakter")
    print("panjang title    :", len(teks.title()), "karakter")
    print("-- hasil harus ditangkap --")
    teks.upper()  # hasilnya dibuang, teks tidak berubah
    print("sesudah teks.upper() saja:", teks)
    besar = teks.upper()
    print("ditangkap ke variabel    :", besar)
    print("jenis hasil              :", type(besar).__name__)
    print("-- rantai dan pengulangan --")
    print("lower().capitalize()     :", teks.lower().capitalize())
    print("upper().upper() sama?    :", besar.upper() == besar)
    print("teks sudah besar semua?  :", teks.upper() == teks)


def percobaan_capitalize():
    """Percobaan 2: capitalize dan kasus tepinya."""
    print("== Percobaan 2: capitalize dan kasus tepi ==")
    kasus = (
        "indonesia",
        "INDONESIA",
        "iNDONESIA",
        "",
        "123abc",
        " halo",
        "\ngempa",
        "ab cd EF",
        "-api",
    )
    for k in kasus:
        print(f"{k!r:14} -> {k.capitalize()!r}")
    print("-- capitalize lawan title --")
    for k in ("gempa bumi", "GEMPA BUMI", "gEmPa bUmI"):
        cap = k.capitalize()
        tit = k.title()
        print(f"{k!r:14} | cap {cap!r:14} | title {tit!r}")


def percobaan_title():
    """Percobaan 3: title() dan jebakannya."""
    print("== Percobaan 3: title() dan jebakannya ==")
    jebakan = (
        ("tanda hubung", "pulau-panjang"),
        ("apostrof (Indonesia)", "jum'at"),
        ("apostrof (Inggris)", "o'clock"),
        ("singkatan", "NTB"),
        ("singkatan bertitik", "d.i. yogyakarta"),
        ("satuan menempel", "kedalaman 10km"),
        ("tanda kurung", "ibu kota nusantara (ikn)"),
        ("angka dan huruf", "ke-5"),
    )
    for label, teks in jebakan:
        print(f"{label:20}: {teks!r:28} -> {teks.title()!r}")
    print("-- capitalize pada teks yang sama --")
    for label, teks in jebakan:
        print(f"{label:20}: {teks.capitalize()!r}")


def percobaan_provinsi():
    """Percobaan 4: merapikan dan mengurutkan nama provinsi."""
    print("== Percobaan 4: nama provinsi ==")
    for kotor in PROVINSI_KOTOR:
        print(f"{kotor!r:30} -> {kotor.title()!r}")
    print("-- urutan biasa (menurut kode karakter) --")
    for nama in sorted(PROVINSI_KOTOR):
        print("  ", nama)
    print("-- urutan dengan key=str.lower --")
    for nama in sorted(PROVINSI_KOTOR, key=str.lower):
        print("  ", nama)


def percobaan_kimia():
    """Percobaan 5: simbol kimia yang bermakna menurut huruf."""
    print("== Percobaan 5: simbol kimia ==")
    kode_uji = ("CO", "Co", "cO", "co", "NaCl", "NACL", "nacl", "Hg")
    for kode in kode_uji:
        data = ZAT.get(kode)
        if data is None:
            print(f"{kode!r:8} -> tidak ada di daftar")
        else:
            nama, massa = data
            print(f"{kode!r:8} -> {nama}, {massa} g/mol")
    print("-- kode diolah metode huruf --")
    for kode in ("CO", "Co"):
        print(f"{kode!r:6} lower      : {kode.lower()!r}")
        print(f"{kode!r:6} upper      : {kode.upper()!r}")
        print(f"{kode!r:6} capitalize : {kode.capitalize()!r}")
        print(f"{kode!r:6} swapcase   : {kode.swapcase()!r}")
    salah = "CO".capitalize()
    print("'CO'.capitalize() ->", salah, "->", ZAT[salah][0])
    print("-- kunci dijadikan huruf kecil --")
    kunci_kecil = {}
    for kode in ZAT:
        kunci_kecil[kode.lower()] = ZAT[kode]
    print("kunci asli        :", len(ZAT), "zat")
    print("kunci huruf kecil :", len(kunci_kecil), "zat")
    print("kunci_kecil['co'] :", kunci_kecil["co"][0])


def percobaan_unicode():
    """Percobaan 6: aturan Unicode, panjang teks bisa berubah."""
    print("== Percobaan 6: Unicode ==")
    yunani = "\u039f\u0394\u03a5\u03a3" "\u03a3\u0395\u03a5\u03a3"
    kasus = (
        ("kata Jerman", "stra\u00dfe"),
        ("huruf Turki", "\u0130"),
        ("nama Yunani", yunani),
    )
    for label, teks in kasus:
        kecil = teks.lower()
        besar = teks.upper()
        print(label)
        print("  asli  :", len(teks), "karakter |", ascii(teks))
        print("  lower :", len(kecil), "karakter |", ascii(kecil))
        print("  upper :", len(besar), "karakter |", ascii(besar))
    print("-- swapcase dua kali --")
    for teks in ("Gempa M5", "stra\u00dfe"):
        bolak = teks.swapcase().swapcase()
        print(f"{ascii(teks):14} -> {ascii(bolak):14} sama: {bolak == teks}")


def percobaan_cocok():
    """Percobaan 7: pencocokan tanpa peduli huruf besar kecil."""
    print("== Percobaan 7: pencocokan ==")
    for jawaban in ("ya", "Ya", "YA", "yA", "tidak", "TIDAK"):
        mentah = jawaban == "ya"
        baku = jawaban.lower() == "ya"
        print(f"{jawaban!r:8} | == 'ya': {mentah!s:5} | lower: {baku}")
    a, b = "stra\u00dfe", "STRASSE"
    print("-- kata Jerman lawan versi hurufnya --")
    print("lower sama    :", a.lower() == b.lower())
    print("upper sama    :", a.upper() == b.upper())
    print("casefold sama :", a.casefold() == b.casefold())


def percobaan_error():
    """Percobaan 8: salah objek dan salah argumen."""
    print("== Percobaan 8: error ==")
    coba("(5).upper()", lambda: (5).upper())
    coba("None.lower()", lambda: None.lower())
    coba("['a'].upper()", lambda: ["a"].upper())
    coba("'abc'.upper(1)", lambda: "abc".upper(1))
    coba("str.upper('abc')", str.upper, "abc")
    coba("str.upper(5)", str.upper, 5)
    coba("str.upper()", str.upper)


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_capitalize()
    percobaan_title()
    percobaan_provinsi()
    percobaan_kimia()
    percobaan_unicode()
    percobaan_cocok()
    percobaan_error()


if __name__ == "__main__":
    main()
