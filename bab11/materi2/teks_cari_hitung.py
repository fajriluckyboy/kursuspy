#!/usr/bin/env python3
"""Mencari dan menghitung dalam teks: count, find, rfind.

Isi: count (tidak tumpang tindih, teks kosong, jangkauan), find dan
rfind (posisi pertama dan terakhir, nilai -1, jangkauan), jebakan nilai
-1 dan 0, mencari semua posisi lewat find berulang, serta urutan DNA
sebagai bahan latihan (basa, kandungan GC, motif, kodon).

Tema: biologi molekuler (DNA) dan kebumian (kata dalam laporan gempa).

Sumber dan label data: seluruh teks adalah data contoh rekaan (urutan
DNA dan kalimat laporan buatan sendiri untuk latihan).
"""

DNA = "ATGGCTAAGTATAAACGCTTAGCATGGATAAATGCCGTATAAAGGCTAGCTAAGTGA"
DNA_TANDEM = "GCTATATAGC"
DNA_CAMPUR = "ATGgcgATGatg"
LAPORAN = "Gempa kuat, gempa susulan, GEMPA dangkal"


def coba(label, fungsi, *argumen, **kata_kunci):
    """Jalankan fungsi, cetak hasil atau pesan errornya."""
    try:
        hasil = fungsi(*argumen, **kata_kunci)
    except (TypeError, ValueError, AttributeError) as e:
        print(f"{label:24} -> {type(e).__name__}: {e}")
    else:
        print(f"{label:24} -> {hasil!r}")


def semua_posisi(teks, sub):
    """Daftar posisi awal sub di teks (tumpang tindih diperbolehkan)."""
    hasil = []
    posisi = teks.find(sub)
    while posisi != -1:
        hasil.append(posisi)
        posisi = teks.find(sub, posisi + 1)
    return hasil


def cek_salah(teks, sub):
    """Pemeriksaan KELIRU: memakai hasil find langsung sebagai kondisi."""
    if teks.find(sub):
        return "dianggap ada"
    return "dianggap tidak ada"


def cek_benar(teks, sub):
    """Pemeriksaan baku: operator in."""
    if sub in teks:
        return "ada"
    return "tidak ada"


def percobaan_count():
    """Percobaan 1: count."""
    print("== Percobaan 1: count ==")
    print("'kakak'.count('ka')    :", "kakak".count("ka"), "kali")
    print("'kakak'.count('k')     :", "kakak".count("k"), "kali")
    print("'kakak'.count('kaka')  :", "kakak".count("kaka"), "kali")
    print("'aaaa'.count('aa')     :", "aaaa".count("aa"), "kali")
    print("'gempa'.count('x')     :", "gempa".count("x"), "kali")
    print("'gempa'.count('')      :", "gempa".count(""), "kali")
    print("len('gempa')           :", len("gempa"), "karakter")
    print("-- peka huruf besar kecil --")
    print("laporan                :", LAPORAN)
    print("count('gempa')         :", LAPORAN.count("gempa"), "kali")
    print("count('Gempa')         :", LAPORAN.count("Gempa"), "kali")
    print("count('GEMPA')         :", LAPORAN.count("GEMPA"), "kali")
    print("lower().count('gempa') :", LAPORAN.lower().count("gempa"), "kali")
    print("-- jangkauan start dan end --")
    teks = "kakak kakek kakak"
    print("teks                   :", teks)
    print("count('kak')           :", teks.count("kak"), "kali")
    print("count('kak', 6)        :", teks.count("kak", 6), "kali")
    print("count('kak', 0, 5)     :", teks.count("kak", 0, 5), "kali")
    print("count('kak', 0, 4)     :", teks.count("kak", 0, 4), "kali")
    print("count('kak', -5)       :", teks.count("kak", -5), "kali")


def percobaan_find():
    """Percobaan 2: find dan rfind."""
    print("== Percobaan 2: find dan rfind ==")
    teks = "gempa bumi, gempa laut"
    print("teks                   :", teks)
    print("len                    :", len(teks), "karakter")
    print("find('gempa')          :", teks.find("gempa"))
    print("rfind('gempa')         :", teks.rfind("gempa"))
    print("find('bumi')           :", teks.find("bumi"))
    print("find('Gempa')          :", teks.find("Gempa"))
    print("find('x')              :", teks.find("x"))
    print("rfind('x')             :", teks.rfind("x"))
    print("-- jangkauan --")
    print("find('gempa', 1)       :", teks.find("gempa", 1))
    print("find('gempa', 1, 10)   :", teks.find("gempa", 1, 10))
    print("rfind('gempa', 0, 15)  :", teks.rfind("gempa", 0, 15))
    print("find('gempa', -10)     :", teks.find("gempa", -10))
    print("-- teks kosong sebagai sub --")
    print("find('')               :", teks.find(""))
    print("rfind('')              :", teks.rfind(""))
    print("find('', 5)            :", teks.find("", 5))
    print("find('', 22)           :", teks.find("", 22))
    print("find('', 23)           :", teks.find("", 23))
    print("-- dipakai untuk slicing --")
    posisi = teks.find("bumi")
    print("teks[posisi:]          :", teks[posisi:])
    print("teks[:posisi]          :", repr(teks[:posisi]))


def percobaan_jebakan():
    """Percobaan 3: jebakan nilai -1 dan 0."""
    print("== Percobaan 3: jebakan -1 dan 0 ==")
    teks = "gempa bumi"
    for sub in ("gempa", "bumi", "x"):
        print(f"{sub!r:8} find = {teks.find(sub)}")
        print(f"   cek_salah : {cek_salah(teks, sub)}")
        print(f"   cek_benar : {cek_benar(teks, sub)}")
    print("-- -1 dipakai sebagai indeks --")
    posisi = teks.find("x")
    print("posisi 'x'             :", posisi)
    print("teks[posisi]           :", teks[posisi])
    print("teks[posisi:]          :", repr(teks[posisi:]))
    if posisi == -1:
        print("pemeriksaan benar      : 'x' tidak ditemukan")
    print("-- in lawan find --")
    for sub in ("gempa", "x"):
        lewat_in = sub in teks
        lewat_find = teks.find(sub) != -1
        print(f"{sub!r:8} in: {lewat_in!s:5} | find != -1: {lewat_find}")


def percobaan_semua():
    """Percobaan 4: mencari semua posisi dan tumpang tindih."""
    print("== Percobaan 4: semua posisi ==")
    print("DNA_TANDEM             :", DNA_TANDEM)
    print("count('TATA')          :", DNA_TANDEM.count("TATA"), "kali")
    print("semua_posisi('TATA')   :", semua_posisi(DNA_TANDEM, "TATA"))
    print("'aaaa'.count('aa')     :", "aaaa".count("aa"), "kali")
    print("'aaaa' semua_posisi    :", semua_posisi("aaaa", "aa"))
    print("laporan semua 'gempa'  :", semua_posisi(LAPORAN, "gempa"))
    print("laporan lower()        :", semua_posisi(LAPORAN.lower(), "gempa"))
    print("tidak ada              :", semua_posisi("abc", "z"))
    print("sub kosong             :", semua_posisi("abc", ""))
    print("-- jumlah posisi lawan count --")
    posisi = semua_posisi("aaaa", "aa")
    print("len(posisi)            :", len(posisi), "posisi")
    print("count                  :", "aaaa".count("aa"), "kali")


def percobaan_dna():
    """Percobaan 5: analisis urutan DNA contoh."""
    print("== Percobaan 5: urutan DNA ==")
    panjang = len(DNA)
    print("DNA                    :", DNA)
    print("panjang                :", panjang, "nt")
    total = 0
    for basa in "ATGC":
        jumlah = DNA.count(basa)
        total += jumlah
        persen = jumlah / panjang * 100
        print(f"basa {basa}: {jumlah:2} nt ({persen:.2f} persen)")
    print("jumlah A+T+G+C         :", total, "nt")
    print("sama dengan panjang?   :", total == panjang)
    gc = (DNA.count("G") + DNA.count("C")) / panjang * 100
    print(f"kandungan GC           : {gc:.2f} persen")
    print("-- kodon awal ATG --")
    print("ATG pertama (basis 0)  :", DNA.find("ATG"))
    print("ATG pertama (basis 1)  :", DNA.find("ATG") + 1)
    print("ATG terakhir           :", DNA.rfind("ATG"))
    print("semua ATG              :", semua_posisi(DNA, "ATG"))
    print("-- motif TATA --")
    print("semua TATA             :", semua_posisi(DNA, "TATA"))
    print("jumlah TATA            :", DNA.count("TATA"), "kali")
    print("-- kodon stop (pencarian teks, bukan bingkai baca) --")
    for kodon in ("TAA", "TAG", "TGA"):
        jumlah = DNA.count(kodon)
        awal = DNA.find(kodon)
        akhir = DNA.rfind(kodon)
        print(f"{kodon}: {jumlah} kali | pertama {awal} | terakhir {akhir}")
    print("-- huruf campur --")
    print("DNA_CAMPUR             :", DNA_CAMPUR)
    print("count('ATG')           :", DNA_CAMPUR.count("ATG"), "kali")
    print("upper().count('ATG')   :", DNA_CAMPUR.upper().count("ATG"), "kali")
    print("find('atg')            :", DNA_CAMPUR.find("atg"))
    print("lower().find('atg')    :", DNA_CAMPUR.lower().find("atg"))


def percobaan_error():
    """Percobaan 6: salah jenis dan salah argumen."""
    print("== Percobaan 6: error ==")
    teks = "gempa bumi"
    coba("count(5)", teks.count, 5)
    coba("find(None)", teks.find, None)
    coba("find(b'g')", teks.find, b"g")
    coba("find(('g', 'e'))", teks.find, ("g", "e"))
    coba("find()", teks.find)
    coba("find('g', 'x')", teks.find, "g", "x")
    coba("find('g', 1.5)", teks.find, "g", 1.5)
    coba("find('g', 0, 5, 9)", teks.find, "g", 0, 5, 9)
    coba("find(sub='g')", teks.find, sub="g")
    coba("rfind(5)", teks.rfind, 5)


def main():
    """Alur utama program."""
    percobaan_count()
    percobaan_find()
    percobaan_jebakan()
    percobaan_semua()
    percobaan_dna()
    percobaan_error()


if __name__ == "__main__":
    main()
