#!/usr/bin/env python3
"""Memeriksa awalan dan akhiran teks: startswith dan endswith.

Isi: startswith dan endswith dasar (awalan, akhiran, teks kosong, huruf
besar kecil), jangkauan start dan end, tuple berisi beberapa pilihan,
pemeriksaan alamat web dan jebakan domain, normalisasi nomor telepon,
penamaan senyawa hidrokarbon menurut akhiran (beserta kegagalannya),
dan error argumen.

Tema: berkas dan web, telekomunikasi, kimia organik.

Sumber dan label data: nama berkas, alamat web (domain cadangan
example), dan nomor telepon adalah data contoh rekaan. Nama senyawa dan
rumus adalah pengetahuan umum. Massa molar (g/mol) dibulatkan,
PERKIRAAN, tidak dicek ulang lewat web.
"""

BERKAS = (
    "foto_gunung.jpg",
    "FOTO_PANTAI.JPG",
    "sketsa.png",
    "laporan.pdf",
    "arsip.tar.gz",
    "catatan.txt",
    "backup.png.bak",
)

ALAMAT = (
    "https://example.com",
    "https://example.com/halaman",
    "http://example.com/halaman",
    "https://example.com.penipu.example/masuk",
    "ftp://example.com/berkas",
    "example.com",
)

NOMOR = (
    "081200000001",
    "+6281200000002",
    "6281200000003",
    "81200000004",
    "",
)

# (nama, rumus molekul, massa molar dalam g/mol)
SENYAWA = (
    ("metana", "CH4", 16.04),
    ("etana", "C2H6", 30.07),
    ("propana", "C3H8", 44.10),
    ("etena", "C2H4", 28.05),
    ("propena", "C3H6", 42.08),
    ("etuna", "C2H2", 26.04),
    ("propuna", "C3H4", 40.06),
    ("benzena", "C6H6", 78.11),
    ("etanol", "C2H5OH", 46.07),
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:30} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:30} -> {hasil!r}")


def normalisasi(nomor):
    """Ubah nomor telepon ke bentuk +62..., ValueError bila tak dikenal."""
    if nomor.startswith("+62"):
        return nomor
    if nomor.startswith("62"):
        return "+" + nomor
    if nomor.startswith("0"):
        return "+62" + nomor[1:]
    raise ValueError(f"awalan tidak dikenal: {nomor!r}")


def golongan(nama):
    """Tebak golongan hidrokarbon dari akhiran nama (cara KASAR)."""
    if nama.endswith("ana"):
        return "alkana"
    if nama.endswith("ena"):
        return "alkena"
    if nama.endswith("una"):
        return "alkuna"
    return "tidak diketahui"


def percobaan_dasar():
    """Percobaan 1: startswith dan endswith dasar."""
    print("== Percobaan 1: startswith dan endswith ==")
    teks = "gempa bumi"
    print("teks                   :", teks)
    print("len                    :", len(teks), "karakter")
    print("startswith('gempa')    :", teks.startswith("gempa"))
    print("startswith('bumi')     :", teks.startswith("bumi"))
    print("startswith('Gempa')    :", teks.startswith("Gempa"))
    print("endswith('bumi')       :", teks.endswith("bumi"))
    print("endswith('gempa')      :", teks.endswith("gempa"))
    print("endswith('i')          :", teks.endswith("i"))
    print("-- awalan dan akhiran istimewa --")
    print("startswith('')         :", teks.startswith(""))
    print("endswith('')           :", teks.endswith(""))
    print("startswith(teks)       :", teks.startswith(teks))
    print("startswith(teks + 'x') :", teks.startswith(teks + "x"))
    print("''.startswith('')      :", "".startswith(""))
    print("''.startswith('a')     :", "".startswith("a"))
    print("-- seragamkan huruf dulu --")
    besar = "GEMPA BUMI"
    print("besar.startswith('gempa')         :", besar.startswith("gempa"))
    kecil = besar.lower()
    print("besar.lower().startswith('gempa') :", kecil.startswith("gempa"))
    print("-- empat cara bertanya: diawali 'gempa'? --")
    for contoh in ("gempa bumi", "bumi gempa"):
        a = contoh.startswith("gempa")
        b = contoh[:5] == "gempa"
        c = contoh.find("gempa") == 0
        d = "gempa" in contoh
        print(f"{contoh!r:14} startswith: {a} | irisan: {b}")
        print(f"{'':14} find == 0  : {c} | in: {d}")


def percobaan_jangkauan():
    """Percobaan 2: start dan end."""
    print("== Percobaan 2: start dan end ==")
    teks = "gempa bumi, gempa laut"
    print("teks                   :", teks)
    print("len                    :", len(teks), "karakter")
    print("-- startswith dengan start --")
    print("startswith('bumi', 6)   :", teks.startswith("bumi", 6))
    print("startswith('bumi', 5)   :", teks.startswith("bumi", 5))
    print("startswith('gempa', 12) :", teks.startswith("gempa", 12))
    print("startswith('gempa', -10):", teks.startswith("gempa", -10))
    print("-- endswith dengan start dan end --")
    print("endswith('gempa', 0, 5) :", teks.endswith("gempa", 0, 5))
    print("endswith('gempa', 0, 4) :", teks.endswith("gempa", 0, 4))
    print("endswith('bumi', 0, 10) :", teks.endswith("bumi", 0, 10))
    print("endswith('bumi', 0, 11) :", teks.endswith("bumi", 0, 11))
    print("endswith('laut', -4)    :", teks.endswith("laut", -4))
    print("endswith('laut', 0, -1) :", teks.endswith("laut", 0, -1))
    print("-- awalan kosong dan posisi mulai --")
    print("startswith('', 22)      :", teks.startswith("", 22))
    print("startswith('', 23)      :", teks.startswith("", 23))
    print("-- sama dengan irisan --")
    irisan = teks[0:10]
    print("teks[0:10]              :", repr(irisan))
    print("irisan.endswith('bumi') :", irisan.endswith("bumi"))


def percobaan_tuple():
    """Percobaan 3: tuple berisi beberapa pilihan."""
    print("== Percobaan 3: tuple dan ekstensi berkas ==")
    gambar = (".jpg", ".jpeg", ".png")
    print("pilihan                :", gambar)
    for nama in BERKAS:
        mentah = nama.endswith(gambar)
        baku = nama.lower().endswith(gambar)
        print(f"{nama:18} mentah: {mentah!s:5} | lower: {baku}")
    print("-- menghitung berkas gambar --")
    jumlah = 0
    for nama in BERKAS:
        if nama.lower().endswith(gambar):
            jumlah += 1
    print("berkas gambar          :", jumlah, "berkas")
    print("dari total             :", len(BERKAS), "berkas")
    print("-- tuple istimewa --")
    print("tuple kosong           :", "a.png".endswith(()))
    print("satu pilihan           :", "a.png".endswith((".png",)))
    coba("tuple ('.png', 5)", "a.png".endswith, (".png", 5))
    coba("list ['.png']", "a.png".endswith, [".png"])
    coba("set {'.png'}", "a.png".endswith, {".png"})
    print("-- ekstensi berlapis --")
    arsip = "arsip.tar.gz"
    print("endswith('.gz')        :", arsip.endswith(".gz"))
    print("endswith('.tar.gz')    :", arsip.endswith(".tar.gz"))
    print("endswith('.tar')       :", arsip.endswith(".tar"))
    print("backup.png.bak gambar? :", "backup.png.bak".endswith(gambar))


def percobaan_web():
    """Percobaan 4: alamat web dan jebakan domain."""
    print("== Percobaan 4: alamat web ==")
    skema = ("http://", "https://")
    for alamat in ALAMAT:
        aman = alamat.startswith("https://")
        web = alamat.startswith(skema)
        print(alamat)
        print(f"   https: {aman} | http atau https: {web}")
    print("-- memeriksa domain dengan startswith: JEBAKAN --")
    for alamat in ALAMAT:
        kasar = alamat.startswith("https://example.com")
        lebih = alamat.startswith("https://example.com/")
        print(alamat)
        print(f"   tanpa garis miring: {kasar} | dengan garis miring: {lebih}")


def percobaan_telepon():
    """Percobaan 5: normalisasi nomor telepon."""
    print("== Percobaan 5: nomor telepon ==")
    for nomor in NOMOR:
        coba(f"normalisasi({nomor!r})", normalisasi, nomor)
    print("-- urutan pemeriksaan penting --")
    nomor = "6281200000003"
    print("nomor                  :", nomor)
    print("startswith('+62')      :", nomor.startswith("+62"))
    print("startswith('62')       :", nomor.startswith("62"))
    print("startswith('0')        :", nomor.startswith("0"))
    print("dikenal (tuple)        :", nomor.startswith(("+62", "62", "0")))


def percobaan_kimia():
    """Percobaan 6: akhiran nama senyawa dan kegagalannya."""
    print("== Percobaan 6: akhiran nama senyawa ==")
    for nama, rumus, massa in SENYAWA:
        print(f"{nama:8} {rumus:7} {massa:6.2f} g/mol | {golongan(nama)}")
    print("-- tuple akhiran --")
    hidrokarbon = ("ana", "ena", "una")
    for nama, rumus, massa in SENYAWA:
        cocok = nama.endswith(hidrokarbon)
        print(f"{nama:8} berakhiran ana/ena/una: {cocok}")


def percobaan_error():
    """Percobaan 7: error argumen."""
    print("== Percobaan 7: error ==")
    teks = "gempa bumi"
    coba("startswith(5)", teks.startswith, 5)
    coba("startswith(None)", teks.startswith, None)
    coba("startswith(['g', 'e'])", teks.startswith, ["g", "e"])
    coba("startswith(('g', 5))", teks.startswith, ("g", 5))
    coba("startswith()", teks.startswith)
    coba("startswith('g', 'x')", teks.startswith, "g", "x")
    coba("startswith('g', 0, 5, 9)", teks.startswith, "g", 0, 5, 9)
    coba("startswith(prefix='g')", teks.startswith, prefix="g")
    coba("endswith(5)", teks.endswith, 5)
    coba("endswith(b'i')", teks.endswith, b"i")
    coba("endswith(suffix='i')", teks.endswith, suffix="i")


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_jangkauan()
    percobaan_tuple()
    percobaan_web()
    percobaan_telepon()
    percobaan_kimia()
    percobaan_error()


if __name__ == "__main__":
    main()
