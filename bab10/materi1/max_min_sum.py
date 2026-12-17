#!/usr/bin/env python3
"""max(), min(), dan sum(): terbesar, terkecil, dan jumlah.

Tema: masa kekaisaran (sejarah), kurs rupiah (ekonomi), dan gempa bumi
(kebumian).

Sumber data (diakses 8 November 2026), seluruhnya perkiraan:
- Masa kekaisaran: daftar kekaisaran di Wikipedia. Tahun SM ditulis
  negatif. Batas awal dan akhir berbeda antar sumber.
- Kurs: JISDOR, kurs referensi USD/IDR dari Bank Indonesia (BI).
- Gempa: rilis BMKG yang dimuat media; tanggal adalah tanggal berita.
"""

from decimal import Decimal

# Masa kekaisaran: (nama, tahun mulai, tahun akhir); SM bernilai negatif.
KEKAISARAN = [
    ("Zhou", -1046, -256),
    ("Abbasiyah", 750, 1517),
    ("Makedonia", -808, -148),
    ("Mali", 1235, 1670),
    ("Kesultanan Aceh", 1496, 1903),
    ("Majapahit", 1293, 1527),
    ("Achaemenid Persia", -550, -330),
    ("Yuan", 1271, 1368),
    ("Romawi Barat", 395, 476),
    ("Kekaisaran Latin", 1204, 1261),
]

# Kurs JISDOR: tanggal (ISO 8601) -> rupiah (Rp) per 1 dolar AS (USD).
KURS = {
    "2026-10-23": 18069,
    "2026-10-26": 18116,
    "2026-10-27": 18139,
    "2026-10-28": 18183,
    "2026-10-29": 18128,
    "2026-10-30": 18138,
    "2026-11-02": 18161,
    "2026-11-03": 18148,
    "2026-11-04": 18140,
    "2026-11-05": 18094,
}

# Gempa: (lokasi, tanggal berita, magnitudo).
GEMPA = [
    ("Tanimbar, Maluku", "2026-10-29", 6.4),
    ("Lombok Barat, NTB", "2026-10-07", 5.2),
    ("Sigi, Sulawesi Tengah", "2026-11-07", 4.9),
    ("Labuan Bajo, NTT", "2026-10-19", 4.7),
    ("Kodi, Sumba Barat Daya", "2026-10-06", 4.6),
    ("Ruteng, Manggarai", "2026-10-06", 4.4),
    ("Pasaman, Sumatera Barat", "2026-10-11", 4.0),
    ("Sentani, Papua", "2026-10-01", 3.2),
]


def buat_durasi(daftar):
    """Ubah daftar (nama, mulai, akhir) menjadi dict nama -> lama (tahun).

    Hanya benar bila kedua tahun berada di era yang sama (sama-sama SM
    atau sama-sama M). Untuk lintas era, lihat lama_tahun().
    """
    durasi = {}
    for nama, mulai, akhir in daftar:
        durasi[nama] = akhir - mulai
    return durasi


def lama_tahun(mulai, akhir):
    """Hitung lama (tahun) antara dua tahun; tahun SM bernilai negatif.

    Penanggalan SM dan M tidak punya tahun 0 (1 SM disusul 1 M), maka
    selisih yang melintasi pergantian era dikurangi satu.
    """
    lama = akhir - mulai
    if mulai < 0 < akhir:
        lama -= 1
    return lama


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError) as e:
        print(f"{label:26} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:26} -> {hasil!r}")


def percobaan_dasar():
    """Percobaan 1: max dan min pada angka, teks, dan tuple."""
    print("== Percobaan 1: dasar ==")
    suhu_c = [28.5, 31.0, 24.2, 30.8]
    print("suhu harian (°C)      :", suhu_c)
    print("terpanas / terdingin  :", max(suhu_c), "/", min(suhu_c))
    print("max(3, 7, 5)          :", max(3, 7, 5))
    print("min(3, 7.5, 5)        :", min(3, 7.5, 5))
    print("max(2, 2.0)           :", max(2, 2.0))
    print("max(2.0, 2)           :", max(2.0, 2))
    print('max("kata")           :', max("kata"))
    print(
        "min / max kata        :",
        min("kelapa", "apel", "jeruk"),
        "/",
        max("kelapa", "apel", "jeruk"),
    )
    print('max("a", "B")         :', max("a", "B"))
    print("max((1, 9), (2, 0))   :", max((1, 9), (2, 0)))
    print("max(True, False)      :", max(True, False))


def percobaan_kekaisaran():
    """Percobaan 2: masa kekaisaran (sejarah)."""
    print("== Percobaan 2: masa kekaisaran ==")
    durasi = buat_durasi(KEKAISARAN)
    print("jumlah kekaisaran      :", len(durasi))
    print("max(durasi)            :", max(durasi))
    terlama = max(durasi, key=durasi.get)
    tersingkat = min(durasi, key=durasi.get)
    print(f"terlama                : {terlama} ({durasi[terlama]} tahun)")
    print(f"tersingkat             : {tersingkat} " f"({durasi[tersingkat]} tahun)")
    print("max(durasi.values())   :", max(durasi.values()))
    rentang = durasi[terlama] - durasi[tersingkat]
    print("rentang                :", rentang, "tahun")
    total = sum(durasi.values())
    rata = total / len(durasi)
    print("total                  :", total, "tahun")
    print(f"rata-rata              : {rata:.1f} tahun")
    persen = durasi[terlama] / total * 100
    print(f"porsi terlama          : {persen:.1f} persen dari total")
    urut = sorted(durasi, key=durasi.get, reverse=True)
    print("tiga terlama           :", urut[:3])
    pasangan = max(KEKAISARAN, key=lambda k: k[2] - k[1])
    print("elemen asli terlama    :", pasangan)


def percobaan_kurs():
    """Percobaan 3: kurs JISDOR USD/IDR (Rp per USD)."""
    print("== Percobaan 3: kurs JISDOR (Rp per USD) ==")
    tertinggi = max(KURS, key=KURS.get)
    terendah = min(KURS, key=KURS.get)
    print(f"tertinggi : {tertinggi} = Rp{KURS[tertinggi]:,}")
    print(f"terendah  : {terendah} = Rp{KURS[terendah]:,}")
    print(f"rentang   : Rp{KURS[tertinggi] - KURS[terendah]:,}")
    rata = sum(KURS.values()) / len(KURS)
    print(f"rata-rata : Rp{rata:,.1f}")
    di_atas = 0
    for nilai in KURS.values():
        if nilai > rata:
            di_atas += 1
    print("hari di atas rata-rata :", di_atas, "dari", len(KURS))
    awal = KURS["2026-10-23"]
    akhir = KURS["2026-11-05"]
    perubahan = akhir - awal
    persen = perubahan / awal * 100
    print(f"23 Okt ke 5 Nov : {perubahan:+} rupiah ({persen:+.2f} persen)")


def percobaan_gempa():
    """Percobaan 4: gempa bumi (magnitudo, skala logaritmik)."""
    print("== Percobaan 4: gempa BMKG ==")
    terbesar = max(GEMPA, key=lambda g: g[2])
    terkecil = min(GEMPA, key=lambda g: g[2])
    print("terbesar :", terbesar)
    print("terkecil :", terkecil)
    selisih_m = terbesar[2] - terkecil[2]
    print(f"selisih magnitudo : {selisih_m:.1f}")
    print(f"amplitudo getaran : sekitar {10 ** selisih_m:,.0f} kali")
    print(f"energi gempa      : sekitar {10 ** (1.5 * selisih_m):,.0f} kali")
    kuat = 0
    for gempa in GEMPA:
        if gempa[2] >= 5.0:
            kuat += 1
    print("magnitudo 5,0 ke atas :", kuat, "dari", len(GEMPA), "kejadian")


def percobaan_tahun_nol():
    """Percobaan 5: selisih tahun melintasi pergantian era."""
    print("== Percobaan 5: tidak ada tahun 0 ==")
    mulai, akhir = -27, 476
    print("27 SM sampai 476 M, pengurangan biasa :", akhir - mulai, "tahun")
    print("27 SM sampai 476 M, lama_tahun        :", lama_tahun(mulai, akhir), "tahun")
    print("1293 sampai 1527 (sama-sama M)        :", lama_tahun(1293, 1527), "tahun")
    print("550 SM sampai 330 SM (sama-sama SM)   :", lama_tahun(-550, -330), "tahun")


def percobaan_jebakan():
    """Percobaan 6: seri, koleksi kosong, jenis campur, dan sum."""
    print("== Percobaan 6: jebakan ==")
    seri = [("A", 5), ("B", 5), ("C", 3)]
    print("seri, max dengan key  :", max(seri, key=lambda p: p[1]))
    print("seri, min dengan key  :", min(seri, key=lambda p: p[1]))
    print("max([], default=0)    :", max([], default=0))
    print("sum([])               :", sum([]))
    coba("max([])", max, [])
    coba("min(())", min, ())
    coba("max()", max)
    coba("max(5)", max, 5)
    coba("max(3, 'a')", max, 3, "a")
    coba("max(1, 2, default=0)", lambda: max(1, 2, default=0))
    coba("sum(['a', 'b'])", sum, ["a", "b"])
    coba("sum(5)", sum, 5)
    sepuluh = [0.1] * 10
    print("sum([0.1] * 10)       :", sum(sepuluh))
    print("sama dengan 1.0 ?     :", sum(sepuluh) == 1.0)
    desimal = [Decimal("0.1")] * 10
    print("sum Decimal           :", sum(desimal))
    print("sum([1, 2, 3], 10)    :", sum([1, 2, 3], 10))


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_kekaisaran()
    percobaan_kurs()
    percobaan_gempa()
    percobaan_tahun_nol()
    percobaan_jebakan()


if __name__ == "__main__":
    main()
