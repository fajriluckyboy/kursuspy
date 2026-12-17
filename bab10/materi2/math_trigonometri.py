#!/usr/bin/env python3
"""Modul math, bagian D: trigonometri.

Tema: menara dan lereng (geodesi), lontaran (fisika), listrik bolak-balik
(elektronika), dan jarak antarkota (kebumian).

Sumber dan label data:
- Gravitasi standar 9,80665 m/s^2: konstanta baku.
- Jari-jari rata-rata bumi 6371,0088 km: PERKIRAAN (bumi dianggap bola).
- Koordinat kota: PERKIRAAN, dibulatkan dua desimal dari pengetahuan
  umum; tidak diverifikasi lewat pencarian web.
- Listrik 220 V rms, 50 Hz: nilai nominal umum.
- Tinggi menara, sudut elevasi, tinggi mata, kecepatan lontar: data
  contoh rekaan.
"""

import math

GRAVITASI = 9.80665  # m/s^2, standar
JARI_JARI_BUMI_KM = 6371.0088  # km, rata-rata, perkiraan

# Koordinat (lintang, bujur) dalam derajat; perkiraan.
KOTA = {
    "Jakarta": (-6.21, 106.85),
    "Jayapura": (-2.53, 140.72),
    "Banda Aceh": (5.55, 95.32),
    "Kupang": (-10.18, 123.61),
}


def jangkauan_m(kecepatan, sudut_derajat):
    """Jarak mendatar lontaran (m), tanpa hambatan udara."""
    radian = math.radians(2 * sudut_derajat)
    return kecepatan**2 * math.sin(radian) / GRAVITASI


def waktu_terbang_s(kecepatan, sudut_derajat):
    """Lama di udara (s), tanpa hambatan udara."""
    radian = math.radians(sudut_derajat)
    return 2 * kecepatan * math.sin(radian) / GRAVITASI


def tinggi_maks_m(kecepatan, sudut_derajat):
    """Ketinggian puncak lintasan (m), tanpa hambatan udara."""
    radian = math.radians(sudut_derajat)
    return (kecepatan * math.sin(radian)) ** 2 / (2 * GRAVITASI)


def tinggi_menara_m(jarak, elevasi_derajat, tinggi_mata):
    """Tinggi menara (m) dari jarak, sudut elevasi, dan tinggi mata."""
    return jarak * math.tan(math.radians(elevasi_derajat)) + tinggi_mata


def sudut_lereng_derajat(persen):
    """Ubah kemiringan persen menjadi derajat."""
    return math.degrees(math.atan(persen / 100))


def persen_lereng(sudut_derajat):
    """Ubah kemiringan derajat menjadi persen."""
    return math.tan(math.radians(sudut_derajat)) * 100


def tegangan_v(rms, frekuensi, detik):
    """Tegangan sesaat (V) listrik bolak-balik sinus."""
    puncak = rms * math.sqrt(2)
    return puncak * math.sin(2 * math.pi * frekuensi * detik)


def jarak_bumi_km(lintang1, bujur1, lintang2, bujur2):
    """Jarak lingkaran besar (km) lewat rumus haversine."""
    phi1 = math.radians(lintang1)
    phi2 = math.radians(lintang2)
    selisih_phi = phi2 - phi1
    selisih_lambda = math.radians(bujur2 - bujur1)
    a = (
        math.sin(selisih_phi / 2) ** 2
        + math.cos(phi1) * math.cos(phi2) * math.sin(selisih_lambda / 2) ** 2
    )
    # min(...) menjaga asin dari nilai sedikit di atas 1 akibat galat float
    return 2 * JARI_JARI_BUMI_KM * math.asin(min(1.0, math.sqrt(a)))


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, OverflowError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_radian():
    """Percobaan 1: derajat dan radian."""
    print("== Percobaan 1: derajat dan radian ==")
    for derajat in (0, 30, 45, 90, 180, 360):
        print(f"{derajat:3} derajat = {math.radians(derajat)!r} rad")
    print("pi / 2               :", math.pi / 2)
    print("degrees(1)           :", math.degrees(1))
    print("degrees(pi)          :", math.degrees(math.pi))
    print("jenis radians(90)    :", type(math.radians(90)).__name__)
    print("radians(360) == 2*pi :", math.radians(360) == 2 * math.pi)
    for derajat in (37, 123.456, 211):
        balik = math.degrees(math.radians(derajat))
        print(f"{derajat} -> rad -> derajat: {balik!r}")
        print(
            f"   sama persis: {balik == derajat} | "
            f"isclose: {math.isclose(balik, derajat)}"
        )
    print("30 derajat, manual   :", 30 * math.pi / 180)
    print("30 derajat, radians  :", math.radians(30))
    print("sin(30) tanpa radians:", math.sin(30))
    print("sin(radians(30))     :", math.sin(math.radians(30)))


def percobaan_istimewa():
    """Percobaan 2: sin, cos, tan pada sudut istimewa dan identitas."""
    print("== Percobaan 2: sin, cos, tan ==")
    for derajat in (0, 30, 45, 60, 90, 180):
        radian = math.radians(derajat)
        print(f"-- {derajat} derajat --")
        print("sin :", math.sin(radian))
        print("cos :", math.cos(radian))
        print("tan :", math.tan(radian))
    s30 = math.sin(math.radians(30))
    print("sin(30) == 0.5       :", s30 == 0.5)
    print("isclose(sin(30), 0.5):", math.isclose(s30, 0.5))
    s180 = math.sin(math.pi)
    print("sin(pi) == 0         :", s180 == 0)
    print("isclose(sin(pi), 0)  :", math.isclose(s180, 0))
    print("dengan abs_tol=1e-9  :", math.isclose(s180, 0, abs_tol=1e-9))
    for derajat in (37, 200, -75):
        radian = math.radians(derajat)
        jumlah = math.sin(radian) ** 2 + math.cos(radian) ** 2
        print(f"sin^2 + cos^2 ({derajat:4} derajat): {jumlah!r}")
    sin_30 = math.sin(math.radians(30))
    sin_390 = math.sin(math.radians(390))
    print("sin(30) lawan sin(390):", math.isclose(sin_30, sin_390))
    r60 = math.radians(60)
    print(
        "tan = sin / cos (60) :",
        math.isclose(math.tan(r60), math.sin(r60) / math.cos(r60)),
    )


def percobaan_invers():
    """Percobaan 3: asin, acos, atan dan batas hasilnya."""
    print("== Percobaan 3: fungsi invers ==")
    print("asin(0.5)  derajat   :", math.degrees(math.asin(0.5)))
    print("acos(0.5)  derajat   :", math.degrees(math.acos(0.5)))
    print("atan(1)    derajat   :", math.degrees(math.atan(1)))
    print("atan(inf)  derajat   :", math.degrees(math.atan(math.inf)))
    print("-- sudut -> fungsi -> invers -> kembali (derajat) --")
    for derajat in (30, 150, 210, -30):
        radian = math.radians(derajat)
        dari_sin = math.degrees(math.asin(math.sin(radian)))
        dari_cos = math.degrees(math.acos(math.cos(radian)))
        dari_tan = math.degrees(math.atan(math.tan(radian)))
        print(
            f"{derajat:4} | asin {dari_sin:8.3f} | "
            f"acos {dari_cos:8.3f} | atan {dari_tan:8.3f}"
        )


def percobaan_segitiga():
    """Percobaan 4: menara, segitiga 3-4-5, dan lereng."""
    print("== Percobaan 4: menara, segitiga, lereng ==")
    print("-- tinggi menara (data rekaan) --")
    jarak, elevasi, mata = 50.0, 38.0, 1.6  # m, derajat, m
    tinggi = tinggi_menara_m(jarak, elevasi, mata)
    print(f"jarak {jarak} m, elevasi {elevasi} derajat, " f"tinggi mata {mata} m")
    print(f"tinggi menara        : {tinggi:.2f} m")
    print("-- sudut elevasi dari tinggi (rekaan) --")
    selisih = 30.0  # m di atas mata
    sudut = math.degrees(math.atan(selisih / jarak))
    print(f"naik {selisih} m pada jarak {jarak} m -> " f"{sudut:.2f} derajat")
    print("-- segitiga 3-4-5 --")
    depan, samping = 3.0, 4.0
    miring = math.hypot(depan, samping)
    dari_atan = math.degrees(math.atan(depan / samping))
    dari_asin = math.degrees(math.asin(depan / miring))
    dari_acos = math.degrees(math.acos(samping / miring))
    print("sisi miring (m)      :", miring)
    print("sudut dari atan      :", dari_atan)
    print("sudut dari asin      :", dari_asin)
    print("sudut dari acos      :", dari_acos)
    sama = math.isclose(dari_atan, dari_asin) and math.isclose(dari_asin, dari_acos)
    print("ketiganya isclose    :", sama)
    sudut_lain = math.degrees(math.atan(samping / depan))
    print("jumlah dua sudut lancip:", dari_atan + sudut_lain)
    print("-- lereng: persen -> derajat --")
    for persen in (5, 8, 10, 30, 100):
        print(f"{persen:3} persen = " f"{sudut_lereng_derajat(persen):6.2f} derajat")
    print("-- lereng: derajat -> persen --")
    for derajat in (5, 15, 45):
        print(f"{derajat:2} derajat = {persen_lereng(derajat):7.2f} persen")


def percobaan_proyektil():
    """Percobaan 5: lontaran tanpa hambatan udara."""
    print("== Percobaan 5: lontaran ==")
    kecepatan = 20.0  # m/s, rekaan
    daftar_sudut = [15, 30, 45, 60, 75]  # derajat
    print(f"kecepatan awal {kecepatan} m/s, g = {GRAVITASI} m/s^2")
    for sudut in daftar_sudut:
        jauh = jangkauan_m(kecepatan, sudut)
        waktu = waktu_terbang_s(kecepatan, sudut)
        tinggi = tinggi_maks_m(kecepatan, sudut)
        print(
            f"{sudut:2} derajat | jangkauan {jauh:6.2f} m | "
            f"waktu {waktu:4.2f} s | tinggi maks {tinggi:5.2f} m"
        )
    terbaik = max(daftar_sudut, key=lambda s: jangkauan_m(kecepatan, s))
    print("sudut terjauh        :", terbaik, "derajat")
    for a, b in ((30, 60), (15, 75), (40, 50), (30, 45)):
        sama = math.isclose(jangkauan_m(kecepatan, a), jangkauan_m(kecepatan, b))
        print(f"jangkauan {a} lawan {b} derajat sama: {sama}")


def percobaan_gelombang():
    """Percobaan 6: tegangan listrik bolak-balik 220 V, 50 Hz."""
    print("== Percobaan 6: gelombang listrik ==")
    rms, frekuensi = 220.0, 50.0
    puncak = rms * math.sqrt(2)
    periode_ms = 1000 / frekuensi
    print(f"tegangan rms         : {rms} V")
    print(f"frekuensi            : {frekuensi} Hz")
    print(f"periode              : {periode_ms} ms")
    print(f"tegangan puncak      : {puncak:.3f} V")
    for i in range(9):
        t_ms = i * 2.5
        volt = tegangan_v(rms, frekuensi, t_ms / 1000)
        print(f"t = {t_ms:5.1f} ms | {volt:9.3f} V")
    sisa = tegangan_v(rms, frekuensi, 0.02)
    print("tegangan t = 20 ms   :", sisa)
    print("isclose dengan 0     :", math.isclose(sisa, 0))
    print("dengan abs_tol=1e-9  :", math.isclose(sisa, 0, abs_tol=1e-9))


def percobaan_bumi():
    """Percobaan 7: jarak antarkota lewat haversine."""
    print("== Percobaan 7: jarak di bumi ==")
    pasangan = (
        ("Jakarta", "Jayapura"),
        ("Jakarta", "Banda Aceh"),
        ("Jakarta", "Kupang"),
        ("Banda Aceh", "Jayapura"),
    )
    for kota1, kota2 in pasangan:
        lintang1, bujur1 = KOTA[kota1]
        lintang2, bujur2 = KOTA[kota2]
        jauh = jarak_bumi_km(lintang1, bujur1, lintang2, bujur2)
        print(f"{kota1:10} - {kota2:10}: {jauh:8.1f} km")
    print("1 derajat bujur di ekuator (km):", jarak_bumi_km(0, 0, 0, 1))
    print("1 derajat lintang (km)          :", jarak_bumi_km(0, 0, 1, 0))
    print(
        "titik yang sama (km)            :", jarak_bumi_km(-6.21, 106.85, -6.21, 106.85)
    )
    antipoda = jarak_bumi_km(0, 0, 0, 180)
    setengah_keliling = math.pi * JARI_JARI_BUMI_KM
    print("dua titik berseberangan (km)    :", antipoda)
    print("pi * R (km)                     :", setengah_keliling)
    print(
        "keduanya isclose                :", math.isclose(antipoda, setengah_keliling)
    )


def percobaan_error():
    """Percobaan 8: masukan di luar batas dan jenis salah."""
    print("== Percobaan 8: error ==")
    coba("asin(2)", math.asin, 2)
    coba("acos(-1.5)", math.acos, -1.5)
    coba("asin(1.0000000001)", math.asin, 1.0000000001)
    coba("sin(inf)", math.sin, math.inf)
    coba("cos(-inf)", math.cos, -math.inf)
    coba("sin(nan)", math.sin, math.nan)
    coba("tan(nan)", math.tan, math.nan)
    coba("sin(10 ** 400)", math.sin, 10**400)
    coba('sin("1")', math.sin, "1")
    coba("sin(1+0j)", math.sin, 1 + 0j)
    coba("sin(True)", math.sin, True)
    coba("radians(None)", math.radians, None)
    coba('degrees("90")', math.degrees, "90")
    coba("radians(inf)", math.radians, math.inf)
    coba("tan(pi / 2)", math.tan, math.pi / 2)
    coba("atan(inf)", math.atan, math.inf)
    coba("atan(-inf)", math.atan, -math.inf)
    coba("sin()", math.sin)


def main():
    """Alur utama program."""
    percobaan_radian()
    percobaan_istimewa()
    percobaan_invers()
    percobaan_segitiga()
    percobaan_proyektil()
    percobaan_gelombang()
    percobaan_bumi()
    percobaan_error()


if __name__ == "__main__":
    main()
