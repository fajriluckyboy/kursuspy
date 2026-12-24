#!/usr/bin/env python3
"""Memangkas dan mengganti teks: strip, lstrip, rstrip, replace
(ditambah removeprefix dan removesuffix).

Isi: strip dan kawan-kawan (ruang kosong, karakter Unicode, karakter
siluman), argumen strip sebagai himpunan karakter (jebakan lstrip dan
rstrip), removeprefix dan removesuffix, membaca baris sensor suhu,
replace (jumlah penggantian, teks kosong, penggantian berantai),
membersihkan nomor telepon, merapikan spasi berlebih, dan error.

Tema: fisika (suhu: Celsius, Fahrenheit, Kelvin), telekomunikasi
(nomor telepon), web dan berkas (alamat dan nama berkas).

Sumber dan label data: seluruh teks adalah data contoh rekaan. Rumus
konversi suhu adalah pengetahuan umum: K = C + 273,15 dan
K = (F - 32) x 5/9 + 273,15.
"""

BARIS_SENSOR = (
    "  28.4 °C\n",
    "301.55 K \n",
    "\t98.6 °F\n",
    "100 °C",
    "\u00a075.2 °F\u00a0\n",
    "\u200b30.0 °C\n",
    "  \n",
    "abc °C\n",
    "12.5 X\n",
)

NOMOR_KOTOR = (
    "0812-0000-0001",
    "(+62) 812 0000 0002",
    "0812 0000 0003",
    "+62-812-0000-0004",
    "62812.0000.0005",
    "08 12 00 00 00 06",
)

KALIMAT = (
    "gempa    kuat   di   laut",
    "  awal dan akhir  ",
    "a     b",
    "a\u00a0\u00a0b",
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:30} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:30} -> {hasil!r}")


def tampil(label, nilai):
    """Cetak label dan nilai dalam bentuk repr."""
    print(f"{label:34}: {nilai!r}")


def ke_kelvin(baris):
    """Ubah baris sensor menjadi suhu Kelvin (ValueError bila rusak)."""
    bersih = baris.strip()
    if bersih.endswith("°C"):
        nilai = float(bersih.removesuffix("°C").strip())
        return nilai + 273.15
    if bersih.endswith("°F"):
        nilai = float(bersih.removesuffix("°F").strip())
        return (nilai - 32) * 5 / 9 + 273.15
    if bersih.endswith("K"):
        return float(bersih.removesuffix("K").strip())
    raise ValueError(f"satuan tidak dikenal: {bersih!r}")


def tampil_kelvin(baris):
    """Teks hasil konversi ke Kelvin, atau alasan gagalnya."""
    try:
        kelvin = ke_kelvin(baris)
    except ValueError as e:
        return f"GAGAL ({e})"
    return f"{kelvin:.2f} K"


def bersihkan_nomor(teks):
    """Buang pemisah tampilan dari nomor telepon."""
    for pemisah in (" ", "-", ".", "(", ")"):
        teks = teks.replace(pemisah, "")
    return teks


def normalisasi(nomor):
    """Ubah nomor telepon ke bentuk +62..., ValueError bila tak dikenal."""
    if nomor.startswith("+62"):
        return nomor
    if nomor.startswith("62"):
        return "+" + nomor
    if nomor.startswith("0"):
        return "+62" + nomor[1:]
    raise ValueError(f"awalan tidak dikenal: {nomor!r}")


def rapikan_spasi(teks):
    """Ganti dua spasi dengan satu sampai stabil; kembalikan hasil, putaran."""
    putaran = 0
    while "  " in teks:
        teks = teks.replace("  ", " ")
        putaran += 1
    return teks.strip(), putaran


def percobaan_strip():
    """Percobaan 1: strip, lstrip, rstrip tanpa argumen."""
    print("== Percobaan 1: strip, lstrip, rstrip ==")
    contoh = (
        "  halo  ",
        "halo  ",
        "  halo",
        "halo",
        "  ha lo  ",
        "\thalo\n",
        "\r\nhalo\r\n",
        "  ",
        "",
        "\u00a0halo\u00a0",
        "\u200bhalo\u200b",
        " \u200b halo",
    )
    for teks in contoh:
        print(f"{ascii(teks)} | {len(teks)} karakter")
        print(f"   strip : {ascii(teks.strip())}")
        print(f"   lstrip: {ascii(teks.lstrip())}")
        print(f"   rstrip: {ascii(teks.rstrip())}")
    print("-- hasil harus ditangkap --")
    teks = "  halo  "
    teks.strip()
    print("sesudah teks.strip() saja:", repr(teks))
    teks = teks.strip()
    print("sesudah ditangkap        :", repr(teks))
    print("-- panjang sebelum dan sesudah --")
    kotor = "   gempa bumi   "
    bersih = kotor.strip()
    print("kotor                  :", len(kotor), "karakter")
    print("bersih                 :", len(bersih), "karakter")
    print("selisih                :", len(kotor) - len(bersih), "karakter")


def percobaan_himpunan():
    """Percobaan 2: strip dengan argumen, jebakan, removeprefix."""
    print("== Percobaan 2: strip dengan himpunan karakter ==")
    tampil("'xxhalo'.strip('x')", "xxhalo".strip("x"))
    tampil("'xxhalo xx'.strip('x')", "xxhalo xx".strip("x"))
    tampil("'abcba'.strip('ab')", "abcba".strip("ab"))
    tampil("'abcba'.strip('ba')", "abcba".strip("ba"))
    tampil("'***a*b***'.strip('*')", "***a*b***".strip("*"))
    tampil("'  halo '.strip(' ')", "  halo ".strip(" "))
    tampil("'\\thalo '.strip(' ')", "\thalo ".strip(" "))
    tampil("'  halo  '.strip('')", "  halo  ".strip(""))
    tampil("'  halo  '.strip(None)", "  halo  ".strip(None))
    print("-- jebakan: argumen adalah himpunan --")
    alamat = "https://tahu.example"
    tampil("alamat", alamat)
    tampil("lstrip('https://')", alamat.lstrip("https://"))
    tampil("removeprefix('https://')", alamat.removeprefix("https://"))
    nama = "gambar_cc.cc"
    tampil("nama", nama)
    tampil("rstrip('.cc')", nama.rstrip(".cc"))
    tampil("removesuffix('.cc')", nama.removesuffix(".cc"))
    print("-- removeprefix dan removesuffix --")
    tampil("tak cocok: removeprefix", "example.com".removeprefix("https://"))
    tampil("dua kali: removesuffix", "a.cc.cc".removesuffix(".cc"))
    tampil("beda huruf: removesuffix", "FOTO.JPG".removesuffix(".jpg"))
    tampil("removeprefix('')", "halo".removeprefix(""))
    print("-- angka nol --")
    tampil("'000123'.lstrip('0')", "000123".lstrip("0"))
    tampil("'0000'.lstrip('0')", "0000".lstrip("0"))
    tampil("int('0000')", int("0000"))
    tampil("'102000'.rstrip('0')", "102000".rstrip("0"))


def percobaan_sensor():
    """Percobaan 3: membaca baris sensor suhu."""
    print("== Percobaan 3: baris sensor suhu ==")
    baris = "  28.4 °C\n"
    print("baris                  :", ascii(baris))
    print("rstrip('\\n')           :", ascii(baris.rstrip("\n")))
    print("strip()                :", ascii(baris.strip()))
    terakhir = "100 °C"
    print("baris terakhir, rstrip :", ascii(terakhir.rstrip("\n")))
    print("-- konversi ke Kelvin --")
    for isi in BARIS_SENSOR:
        print(f"{ascii(isi):24} -> {tampil_kelvin(isi)}")
    print("-- titik acuan --")
    for acuan in ("0 °C", "100 °C", "32 °F", "212 °F"):
        print(f"{acuan:8} -> {tampil_kelvin(acuan)}")


def percobaan_replace():
    """Percobaan 4: replace dan batasnya."""
    print("== Percobaan 4: replace ==")
    teks = "gempa bumi, gempa laut"
    tampil("teks", teks)
    tampil("replace('gempa', 'tsunami')", teks.replace("gempa", "tsunami"))
    tampil("... jumlah 1", teks.replace("gempa", "tsunami", 1))
    tampil("... jumlah 0", teks.replace("gempa", "tsunami", 0))
    tampil("... jumlah -1", teks.replace("gempa", "tsunami", -1))
    tampil("replace('Gempa', 'x')", teks.replace("Gempa", "x"))
    tampil("panjang asli", len(teks))
    tampil("panjang sesudah", len(teks.replace("gempa", "tsunami")))
    print("-- tidak tumpang tindih, tidak rekursif --")
    tampil("'aaaa'.replace('aa', 'b')", "aaaa".replace("aa", "b"))
    tampil("'aaaa'.replace('a', 'aa')", "aaaa".replace("a", "aa"))
    tampil("'banana'.replace('an', 'AN')", "banana".replace("an", "AN"))
    print("-- teks kosong --")
    tampil("'abc'.replace('', '-')", "abc".replace("", "-"))
    tampil("'abc'.replace('', '-', 2)", "abc".replace("", "-", 2))
    tampil("'abc'.replace('b', '')", "abc".replace("b", ""))
    tampil("''.replace('', '-')", "".replace("", "-"))
    print("-- tak ada yang cocok --")
    tampil("'abc'.replace('x', 'y')", "abc".replace("x", "y"))
    print("-- penggantian berantai: menukar A dan B --")
    asal = "AB BA"
    tampil("asal", asal)
    tampil("replace A->B", asal.replace("A", "B"))
    tampil("lalu replace B->A", asal.replace("A", "B").replace("B", "A"))


def percobaan_telepon():
    """Percobaan 5: membersihkan nomor telepon."""
    print("== Percobaan 5: nomor telepon ==")
    for nomor in NOMOR_KOTOR:
        bersih = bersihkan_nomor(nomor)
        print(f"{nomor!r:24} -> {bersih!r}")
        coba("   normalisasi", normalisasi, bersih)


def percobaan_spasi():
    """Percobaan 6: merapikan spasi berlebih."""
    print("== Percobaan 6: spasi berlebih ==")
    for teks in KALIMAT:
        satu = teks.replace("  ", " ")
        hasil, putaran = rapikan_spasi(teks)
        print(ascii(teks))
        print(f"   sekali replace: {ascii(satu)}")
        print(f"   rapikan_spasi : {ascii(hasil)} ({putaran} putaran)")
    print("-- ganti spasi tanpa putus dulu --")
    kotor = "a\u00a0\u00a0b"
    sama = kotor.replace("\u00a0", " ")
    print("sesudah replace        :", ascii(sama))
    print("rapikan_spasi          :", ascii(rapikan_spasi(sama)))


def percobaan_error():
    """Percobaan 7: error argumen."""
    print("== Percobaan 7: error ==")
    teks = "abc"
    coba("replace('a')", teks.replace, "a")
    coba("replace(1, 'b')", teks.replace, 1, "b")
    coba("replace('a', 2)", teks.replace, "a", 2)
    coba("replace(None, 'b')", teks.replace, None, "b")
    coba("replace('a', 'b', 'x')", teks.replace, "a", "b", "x")
    coba("replace('a', 'b', 1.5)", teks.replace, "a", "b", 1.5)
    coba("replace('a', 'b', 1, 2)", teks.replace, "a", "b", 1, 2)
    coba("replace(old=, new=)", teks.replace, old="a", new="b")
    coba("replace('a', 'b', count=1)", teks.replace, "a", "b", count=1)
    coba("strip(5)", teks.strip, 5)
    coba("strip(b'a')", teks.strip, b"a")
    coba("strip(('a',))", teks.strip, ("a",))
    coba("strip('a', 'b')", teks.strip, "a", "b")
    coba("strip(chars='a')", teks.strip, chars="a")
    coba("lstrip(5)", teks.lstrip, 5)
    coba("rstrip(5)", teks.rstrip, 5)
    coba("removeprefix(5)", teks.removeprefix, 5)
    coba("removeprefix(('a',))", teks.removeprefix, ("a",))
    coba("removesuffix(b'c')", teks.removesuffix, b"c")


def main():
    """Alur utama program."""
    percobaan_strip()
    percobaan_himpunan()
    percobaan_sensor()
    percobaan_replace()
    percobaan_telepon()
    percobaan_spasi()
    percobaan_error()


if __name__ == "__main__":
    main()
