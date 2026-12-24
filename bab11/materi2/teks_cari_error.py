#!/usr/bin/env python3
"""Mencari posisi dengan error: index dan rindex.

Isi: index dan rindex dibandingkan dengan find dan rfind, penanganan
ValueError dengan try-except (EAFP lawan LBYL), mengurai baris log
server dengan index, memotong nama berkas dan ekstensi dengan rindex
(serta jebakan berkas tersembunyi), try sempit lawan lebar, dan error
argumen.

Tema: operasi server (log) dan sistem berkas Termux.

Sumber dan label data: baris log, nama berkas, dan jalur adalah data
contoh rekaan (waktu WIB; nilai persen dan kode hanya contoh).
"""

import os

LOG = (
    "2026-12-18 08:15:02 | INFO | layanan mulai (pid=4120)",
    "2026-12-18 08:15:09 | WARN | memori 91 persen (batas=90)",
    "2026-12-18 08:16:44 | ERROR | disk penuh (kode=507)",
    "2026-12-18 08:17:03 | ERROR | koneksi putus",
    "2026-12-18 08:17:30 | INFO | uji parser (nilai=abc)",
)

JALUR = (
    "/data/data/com.termux/files/home/laporan.final.txt",
    "/data/data/com.termux/files/home/arsip.tar.gz",
    "/data/data/com.termux/files/home/catatan",
    "/data/data/com.termux/files/home/.bashrc",
)


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:28} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:28} -> {hasil!r}")


def cari_posisi(teks, sub):
    """Posisi pertama sub, atau None bila tidak ada (gaya EAFP)."""
    try:
        return teks.index(sub)
    except ValueError:
        return None


def cari_posisi_lbyl(teks, sub):
    """Posisi pertama sub, atau None bila tidak ada (gaya LBYL)."""
    if sub in teks:
        return teks.index(sub)
    return None


def ambil_antara(teks, buka, tutup):
    """Teks di antara penanda buka dan tutup; ValueError bila tak ada."""
    awal = teks.index(buka) + len(buka)
    akhir = teks.index(tutup, awal)
    return teks[awal:akhir]


def pecah_log(baris):
    """Pecah baris log menjadi (waktu, level, pesan) dengan index."""
    sekat = " | "
    akhir_waktu = baris.index(sekat)
    awal_level = akhir_waktu + len(sekat)
    akhir_level = baris.index(sekat, awal_level)
    awal_pesan = akhir_level + len(sekat)
    return (
        baris[:akhir_waktu],
        baris[awal_level:akhir_level],
        baris[awal_pesan:],
    )


def baca_nilai_lebar(pesan):
    """Try LEBAR: dua sumber ValueError tercampur dalam satu except."""
    try:
        return int(ambil_antara(pesan, "=", ")"))
    except ValueError as e:
        return f"gagal: {e}"


def baca_nilai_sempit(pesan):
    """Try SEMPIT: tiap langkah punya penanganan sendiri."""
    try:
        mentah = ambil_antara(pesan, "=", ")")
    except ValueError:
        return "tidak ada nilai di dalam kurung"
    try:
        return int(mentah)
    except ValueError:
        return f"bukan bilangan bulat: {mentah!r}"


def nama_berkas(jalur):
    """Bagian jalur sesudah garis miring terakhir (rindex)."""
    return jalur[jalur.rindex("/") + 1 :]


def ekstensi_rindex(nama):
    """Ekstensi menurut titik terakhir; ValueError bila tak ada titik."""
    return nama[nama.rindex(".") + 1 :]


def percobaan_dasar():
    """Percobaan 1: index dan rindex lawan find dan rfind."""
    print("== Percobaan 1: index dan rindex ==")
    teks = "gempa bumi, gempa laut"
    print("teks                   :", teks)
    print("len                    :", len(teks), "karakter")
    for sub in ("gempa", "bumi", "Gempa", "x"):
        print(f"find({sub!r}) = {teks.find(sub)}")
        coba(f"index({sub!r})", teks.index, sub)
        print(f"rfind({sub!r}) = {teks.rfind(sub)}")
        coba(f"rindex({sub!r})", teks.rindex, sub)
    print("-- jangkauan --")
    coba("index('gempa', 1)", teks.index, "gempa", 1)
    coba("index('gempa', 1, 10)", teks.index, "gempa", 1, 10)
    coba("rindex('gempa', 0, 15)", teks.rindex, "gempa", 0, 15)
    print("-- teks kosong --")
    coba("index('')", teks.index, "")
    coba("rindex('')", teks.rindex, "")
    coba("index('', 22)", teks.index, "", 22)
    coba("index('', 23)", teks.index, "", 23)
    print("-- jenis error --")
    try:
        teks.index("x")
    except ValueError as e:
        print("jenis                  :", type(e).__name__)
        print("pesan                  :", e)
        print("e.args                 :", e.args)
    ya = issubclass(ValueError, Exception)
    print("ValueError subkelas Exception :", ya)


def percobaan_pola():
    """Percobaan 2: dua gaya memeriksa, EAFP dan LBYL."""
    print("== Percobaan 2: EAFP dan LBYL ==")
    teks = "gempa bumi"
    for sub in ("bumi", "x"):
        eafp = cari_posisi(teks, sub)
        lbyl = cari_posisi_lbyl(teks, sub)
        print(f"{sub!r:8} EAFP: {eafp} | LBYL: {lbyl}")
    print("find('x') untuk banding :", teks.find("x"))
    print("-- try-except-else --")
    for sub in ("bumi", "x"):
        try:
            posisi = teks.index(sub)
        except ValueError:
            print(f"{sub!r:8} tidak ditemukan, lanjut tanpa posisi")
        else:
            print(f"{sub!r:8} ditemukan di posisi {posisi}")


def percobaan_log():
    """Percobaan 3: mengurai baris log."""
    print("== Percobaan 3: mengurai baris log ==")
    for baris in LOG:
        waktu, level, pesan = pecah_log(baris)
        print(f"{waktu} WIB | {level:5} | {pesan}")
    print("-- sekat pertama, kedua, ketiga --")
    baris = LOG[0]
    pertama = baris.index(" | ")
    kedua = baris.index(" | ", pertama + 1)
    print("sekat pertama          :", pertama)
    print("sekat kedua            :", kedua)
    coba("sekat ketiga", baris.index, " | ", kedua + 1)
    print("-- baris rusak --")
    coba("pecah_log('tanpa sekat')", pecah_log, "tanpa sekat")
    print("-- teks di antara tanda kurung --")
    for nomor in range(len(LOG)):
        pesan = pecah_log(LOG[nomor])[2]
        coba(f"baris {nomor} antara kurung", ambil_antara, pesan, "(", ")")
    print("-- try LEBAR lawan try SEMPIT --")
    for nomor in range(len(LOG)):
        pesan = pecah_log(LOG[nomor])[2]
        print(f"baris {nomor} lebar  -> {baca_nilai_lebar(pesan)!r}")
        print(f"baris {nomor} sempit -> {baca_nilai_sempit(pesan)!r}")


def percobaan_jalur():
    """Percobaan 4: jalur, nama berkas, dan ekstensi."""
    print("== Percobaan 4: jalur dan ekstensi ==")
    for jalur in JALUR:
        nama = nama_berkas(jalur)
        print("jalur                  :", jalur)
        print("  nama berkas          :", nama)
        coba("  ekstensi (rindex)", ekstensi_rindex, nama)
        print("  basename (os.path)   :", os.path.basename(jalur))
        print("  splitext (os.path)   :", os.path.splitext(nama))
    print("-- jalur tanpa garis miring --")
    coba("nama_berkas('catatan')", nama_berkas, "catatan")
    teks = "catatan"
    print("rfind('/') + 1         :", teks.rfind("/") + 1)
    print("teks[rfind('/') + 1:]  :", teks[teks.rfind("/") + 1 :])
    print("teks[rfind('.') + 1:]  :", teks[teks.rfind(".") + 1 :])


def percobaan_error():
    """Percobaan 5: error argumen dan perbedaan jenis error."""
    print("== Percobaan 5: error argumen ==")
    teks = "gempa bumi"
    coba("index(5)", teks.index, 5)
    coba("index(None)", teks.index, None)
    coba("index()", teks.index)
    coba("index('g', 'x')", teks.index, "g", "x")
    coba("index('g', 0, 5, 9)", teks.index, "g", 0, 5, 9)
    coba("index(sub='g')", teks.index, sub="g")
    coba("rindex(5)", teks.rindex, 5)
    print("-- ValueError tidak menangkap TypeError --")
    try:
        try:
            teks.index(5)
        except ValueError:
            print("tertangkap sebagai ValueError")
    except TypeError as e:
        print("lolos dari ValueError ->", type(e).__name__)


def main():
    """Alur utama program."""
    percobaan_dasar()
    percobaan_pola()
    percobaan_log()
    percobaan_jalur()
    percobaan_error()


if __name__ == "__main__":
    main()
