#!/usr/bin/env python3
"""Modul math, bagian B: pangkat, akar, eksponen, dan logaritma.

Tema: periode komet Halley (astronomi), penanggalan karbon-14 dan
iodin-131 (nuklir), pH (kimia), imbal hasil IHSG (ekonomi), dan jarak
miring gempa (kebumian).

Sumber dan label data (dikumpulkan 8 November 2026):
- Satu AU: 149.597.870.700 meter, tepat menurut definisi IAU.
- Waktu paruh C-14 5730 tahun dan I-131 8,07 hari: PERKIRAAN dari
  buku teks dan sumber nuklir; sumber berbeda tipis.
- Sumbu semi-mayor Halley 17,834 AU dan 17,737 AU: PERKIRAAN dari
  dua sumber berbeda.
- IHSG (poin): Bisnis.com untuk 17 September dan 6 November 2026;
  Metro TV untuk 14 Oktober 2026 (dibulatkan media).
- Kedalaman gempa Tanimbar 160 km: rilis BMKG 29 Oktober 2026.
  Jarak permukaan 120 km: data contoh rekaan.
- pH tipikal: PERKIRAAN umum buku kimia.
"""

import math

AU_METER = 149_597_870_700  # satu AU, meter (m); tepat
PARUH_C14_TAHUN = 5730  # waktu paruh C-14, tahun
PARUH_I131_HARI = 8.07  # waktu paruh I-131, hari; perkiraan
SUMBU_HALLEY_AU = 17.834  # sumbu semi-mayor Halley, AU
SUMBU_HALLEY_ALT_AU = 17.737  # nilai lain dari sumber berbeda
KEDALAMAN_TANIMBAR_KM = 160  # kedalaman gempa, kilometer (km)
IHSG_17_SEP = 6462.43  # poin
IHSG_14_OKT = 5943.0  # poin, dibulatkan media
IHSG_6_NOV = 5050.42  # poin
HARI_17_SEP_KE_6_NOV = 50  # hari kalender


def periode_kepler(sumbu_au):
    """Periode orbit (tahun) dari sumbu semi-mayor (AU): T^2 = a^3."""
    return math.sqrt(sumbu_au**3)


def sumbu_dari_periode(periode_tahun):
    """Sumbu semi-mayor (AU) dari periode orbit (tahun)."""
    return math.pow(periode_tahun, 2 / 3)


def sisa_fraksi(waktu, paruh):
    """Fraksi zat tersisa setelah 'waktu' (satuan sama dengan paruh)."""
    return 0.5 ** (waktu / paruh)


def umur_dari_fraksi(fraksi, paruh):
    """Umur sampel dari fraksi tersisa (0 < fraksi <= 1)."""
    if not 0 < fraksi <= 1:
        raise ValueError("fraksi sisa harus lebih dari 0 dan paling " "besar 1")
    return math.log(fraksi) / math.log(0.5) * paruh


def ph_dari_konsentrasi(h_mol_per_liter):
    """pH dari konsentrasi ion hidrogen (mol per liter)."""
    return -math.log10(h_mol_per_liter)


def konsentrasi_dari_ph(ph):
    """Konsentrasi ion hidrogen (mol per liter) dari pH."""
    return 10 ** (-ph)


def coba(label, fungsi, *argumen):
    """Jalankan fungsi(*argumen), cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen)
    except (TypeError, ValueError, OverflowError, ZeroDivisionError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def percobaan_pangkat():
    """Percobaan 1: tiga cara memangkatkan."""
    print("== Percobaan 1: pangkat ==")
    print("2 ** 10          :", 2**10, type(2**10).__name__)
    print("pow(2, 10)       :", pow(2, 10), type(pow(2, 10)).__name__)
    print("math.pow(2, 10)  :", math.pow(2, 10), type(math.pow(2, 10)).__name__)
    print("2 ** -2          :", 2**-2)
    print("pow(2, 10, 1000) :", pow(2, 10, 1000))
    print("(-8) ** (1 / 3)  :", (-8) ** (1 / 3))
    print("jumlah digit 10 ** 400 :", len(str(10**400)))
    coba("math.pow(-8, 1 / 3)", math.pow, -8, 1 / 3)
    coba("math.pow(10, 400)", math.pow, 10, 400)
    coba("math.pow(0, -1)", math.pow, 0, -1)
    coba("0 ** -1", lambda: 0**-1)
    coba("math.pow(2, 'a')", math.pow, 2, "a")
    coba("math.pow(2)", math.pow, 2)


def percobaan_akar():
    """Percobaan 2: akar kuadrat dan galat float."""
    print("== Percobaan 2: akar kuadrat ==")
    for x in (0, 1, 2, 16, 2.25, 1e-10):
        print(f"sqrt({x!r:6}) = {math.sqrt(x)!r}")
    print("jenis sqrt(16)       :", type(math.sqrt(16)).__name__)
    print("16 ** 0.5            :", 16**0.5)
    print("16 ** (1 / 2)        :", 16 ** (1 / 2))
    print("16 ** 1 / 2 (salah)  :", 16**1 / 2)
    akar2 = math.sqrt(2)
    print("sqrt(2)              :", akar2)
    print("sqrt(2) ** 2         :", akar2**2)
    print("sqrt(2) ** 2 == 2    :", akar2**2 == 2)
    print("abs(selisih) < 1e-9  :", abs(akar2**2 - 2) < 1e-9)
    print("(-4) ** 0.5          :", (-4) ** 0.5)
    coba("math.sqrt(-4)", math.sqrt, -4)
    coba("math.sqrt(10 ** 400)", math.sqrt, 10**400)
    coba('math.sqrt("16")', math.sqrt, "16")
    coba("sqrt(inf) dan sqrt(nan)", lambda: (math.sqrt(math.inf), math.sqrt(math.nan)))


def percobaan_exp_log():
    """Percobaan 3: exp, log, log10, dan log2."""
    print("== Percobaan 3: exp dan logaritma ==")
    print("exp(0), exp(1)       :", math.exp(0), math.exp(1))
    print("exp(1) == math.e     :", math.exp(1) == math.e)
    print("exp(10)              :", math.exp(10))
    print("log(e), log(1)       :", math.log(math.e), math.log(1))
    print("log(10)              :", math.log(10))
    print("log10(1000)          :", math.log10(1000))
    print("log(1000, 10)        :", math.log(1000, 10))
    print("log(1000) / log(10)  :", math.log(1000) / math.log(10))
    print("log10(0.001)         :", math.log10(0.001))
    print("log2(1024)           :", math.log2(1024))
    print("log(8, 2), log2(8)   :", math.log(8, 2), math.log2(8))
    print("log10(10 ** 400)     :", math.log10(10**400))
    print("exp(log(5))          :", math.exp(math.log(5)))
    print("exp(log(5)) == 5     :", math.exp(math.log(5)) == 5)
    coba("log(0)", math.log, 0)
    coba("log(-1)", math.log, -1)
    coba("log10(0)", math.log10, 0)
    coba("log(10, 1)", math.log, 10, 1)
    coba("exp(1000)", math.exp, 1000)
    coba("log(inf) dan exp(-inf)", lambda: (math.log(math.inf), math.exp(-math.inf)))
    coba('log("10")', math.log, "10")


def percobaan_halley():
    """Percobaan 4: hukum Kepler ketiga dan komet Halley."""
    print("== Percobaan 4: hukum Kepler dan komet Halley ==")
    print("Bumi, a = 1 AU       :", periode_kepler(1.0), "tahun")
    for sumbu in (SUMBU_HALLEY_AU, SUMBU_HALLEY_ALT_AU):
        periode = periode_kepler(sumbu)
        print(f"a = {sumbu} AU -> periode {periode:.2f} tahun")
    lewat_akar = periode_kepler(SUMBU_HALLEY_AU)
    lewat_pangkat = math.pow(SUMBU_HALLEY_AU, 1.5)
    print("sqrt(a ** 3)         :", lewat_akar)
    print("pow(a, 1.5)          :", lewat_pangkat)
    print("selisih              :", abs(lewat_akar - lewat_pangkat))
    print(f"a dari periode 75,3 tahun : {sumbu_dari_periode(75.3):.3f} AU")
    sumbu_km = SUMBU_HALLEY_AU * AU_METER / 1000
    print(f"a Halley dalam km    : {sumbu_km:,.0f} km")


def percobaan_peluruhan():
    """Percobaan 5: peluruhan, karbon-14, dan iodin-131."""
    print("== Percobaan 5: peluruhan dan penanggalan karbon ==")
    k = math.log(2) / PARUH_C14_TAHUN
    print(f"tetapan peluruhan k  : {k:.4e} per tahun")
    for t in (0, 5730, 11460, 17190, 57300):
        sisa = sisa_fraksi(t, PARUH_C14_TAHUN)
        print(f"t = {t:6} tahun -> sisa {sisa:.6f} " f"({sisa * 100:.4f} persen)")
    t = 10000
    lewat_pangkat = sisa_fraksi(t, PARUH_C14_TAHUN)
    lewat_exp = math.exp(-k * t)
    print("0.5 ** (t / T)       :", lewat_pangkat)
    print("exp(-k * t)          :", lewat_exp)
    print("selisih              :", abs(lewat_pangkat - lewat_exp))
    for fraksi in (0.5, 0.25, 0.70, 0.1):
        umur = umur_dari_fraksi(fraksi, PARUH_C14_TAHUN)
        print(f"sisa {fraksi * 100:5.1f} persen -> umur {umur:,.1f} tahun")
    lewat_log2 = PARUH_C14_TAHUN * math.log2(1 / 0.70)
    print("sisa 70 persen lewat log2 :", lewat_log2)
    print("-- iodin-131 --")
    for hari in (8.07, 30, 60):
        sisa = sisa_fraksi(hari, PARUH_I131_HARI)
        print(f"{hari:5} hari -> sisa {sisa * 100:.2f} persen")
    satu_persen = umur_dari_fraksi(0.01, PARUH_I131_HARI)
    print(f"hingga tersisa 1 persen : {satu_persen:.1f} hari")
    coba("umur_dari_fraksi(0)", umur_dari_fraksi, 0, PARUH_C14_TAHUN)
    coba("umur_dari_fraksi(1.5)", umur_dari_fraksi, 1.5, PARUH_C14_TAHUN)


def percobaan_ph():
    """Percobaan 6: pH dan skala logaritmik."""
    print("== Percobaan 6: pH ==")
    contoh = [
        ("air murni, 25 °C", 7.0),
        ("darah manusia (tipikal)", 7.4),
        ("batas hujan asam", 5.6),
    ]
    for nama, ph in contoh:
        h = konsentrasi_dari_ph(ph)
        balik = ph_dari_konsentrasi(h)
        print(f"{nama:24}: pH {ph} -> [H+] = {h:.3e} mol/L " f"-> pH {balik:.2f}")
    kali = konsentrasi_dari_ph(5.6) / konsentrasi_dari_ph(7.0)
    print(f"[H+] pH 5,6 lawan pH 7,0 : {kali:.1f} kali")
    selisih_satu = konsentrasi_dari_ph(6) / konsentrasi_dari_ph(7)
    print(f"[H+] pH 6 lawan pH 7     : {selisih_satu:.1f} kali")
    coba("ph_dari_konsentrasi(0)", ph_dari_konsentrasi, 0)
    coba("ph_dari_konsentrasi(-1e-7)", ph_dari_konsentrasi, -1e-7)


def percobaan_imbal_hasil():
    """Percobaan 7: imbal hasil sederhana dan logaritmik IHSG."""
    print("== Percobaan 7: imbal hasil IHSG ==")
    sederhana = IHSG_6_NOV / IHSG_17_SEP - 1
    logaritmik = math.log(IHSG_6_NOV / IHSG_17_SEP)
    print(f"17 Sep ke 6 Nov : {IHSG_17_SEP} ke {IHSG_6_NOV} poin")
    print(f"imbal hasil sederhana : {sederhana * 100:+.2f} persen")
    print(f"imbal hasil logaritmik: {logaritmik * 100:+.2f} persen")
    print("exp(logaritmik) - 1   :", math.exp(logaritmik) - 1)
    log_1 = math.log(IHSG_14_OKT / IHSG_17_SEP)
    log_2 = math.log(IHSG_6_NOV / IHSG_14_OKT)
    sed_1 = IHSG_14_OKT / IHSG_17_SEP - 1
    sed_2 = IHSG_6_NOV / IHSG_14_OKT - 1
    print("-- dua periode: 17 Sep ke 14 Okt, lalu 14 Okt ke 6 Nov --")
    print(
        f"logaritmik : {log_1 * 100:+.2f} + {log_2 * 100:+.2f} "
        f"= {(log_1 + log_2) * 100:+.2f} persen"
    )
    print(
        f"sederhana  : {sed_1 * 100:+.2f} + {sed_2 * 100:+.2f} "
        f"= {(sed_1 + sed_2) * 100:+.2f} persen"
    )
    print(f"total sebenarnya (sederhana) : {sederhana * 100:+.2f} persen")
    rata_harian = logaritmik / HARI_17_SEP_KE_6_NOV
    print(
        f"rata-rata logaritmik per hari kalender : " f"{rata_harian * 100:+.3f} persen"
    )
    coba("log(0 / 5050)", lambda: math.log(0 / IHSG_6_NOV))


def percobaan_hypot():
    """Percobaan 8: hypot dan jarak miring gempa."""
    print("== Percobaan 8: hypot ==")
    jarak_permukaan_km = 120.0
    miring = math.hypot(jarak_permukaan_km, KEDALAMAN_TANIMBAR_KM)
    print(
        f"jarak miring ke hiposenter : {miring} km "
        f"(permukaan {jarak_permukaan_km} km, kedalaman "
        f"{KEDALAMAN_TANIMBAR_KM} km)"
    )
    print("hypot(3, 4)          :", math.hypot(3, 4))
    print("hypot(-3, -4)        :", math.hypot(-3, -4))
    print("hypot(3, 4, 12)      :", math.hypot(3, 4, 12))
    print("hypot(5)             :", math.hypot(5))
    print("hypot()              :", math.hypot())
    print("jenis hypot(3, 4)    :", type(math.hypot(3, 4)).__name__)
    besar = 1e200
    print("sqrt(a*a + a*a), a=1e200 :", math.sqrt(besar * besar + besar * besar))
    print("hypot(a, a), a=1e200     :", math.hypot(besar, besar))
    kecil = 1e-200
    print("sqrt(a*a + a*a), a=1e-200:", math.sqrt(kecil * kecil + kecil * kecil))
    print("hypot(a, a), a=1e-200    :", math.hypot(kecil, kecil))
    coba("hypot('3', 4)", math.hypot, "3", 4)
    coba("hypot(inf, nan)", math.hypot, math.inf, math.nan)
    coba("hypot(nan, 1)", math.hypot, math.nan, 1)


def main():
    """Alur utama program."""
    percobaan_pangkat()
    percobaan_akar()
    percobaan_exp_log()
    percobaan_halley()
    percobaan_peluruhan()
    percobaan_ph()
    percobaan_imbal_hasil()
    percobaan_hypot()


if __name__ == "__main__":
    main()
