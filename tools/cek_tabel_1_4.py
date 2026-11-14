#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
cek_tabel_1_4.py — pemeriksaan mekanis Tabel 1.4 (contoh pengodean V1).

Cara pakai (dari folder SEMPRO YUK):
    python tools/cek_tabel_1_4.py                 -> memeriksa 04_NASKAH_PROPOSAL_BARU.md
    python tools/cek_tabel_1_4.py berkas_draf.md  -> memeriksa draf yang memuat Tabel 1.4

Yang diperiksa (semuanya bisa dicek ke berkas, tanpa penilaian):
  1. Tiap kutipan di tabel ada di transkrip V1.
  2. Tiap penanda waktu berselisih paling banyak 1,5 detik dari transkrip.
  3. Tiap argumen punya klaim (C), data (D), dan tepat satu pembenaran (W).
  4. Modalitas (Q) berupa kata/frasa yang ada di dalam kalimat klaimnya.
  5. Data yang merujuk klaim argumen sebelumnya memakai nomor dan waktu yang benar.
  6. Tidak ada kalimat yang dikode dua kali.
  7. Aturan ketiga J.6: kalimat bantahan terhadap pendapat pihak lain menjadi klaim sebuah argumen.
  8. Jumlah argumen di judul tabel dan kalimat pengantar sama dengan isi tabel.
  9. Peta kalimat V1 (tools/peta_kalimat_V1.json) menutup seluruh transkrip, kata demi kata.
 10. Bila ada referensi_fulltext/V1_kata_per_waktu_dari_suara_14Nov.json (hasil pengenalan
     suara dari berkas video V1): tiap kutipan dicari lagi di sana, dan detik mulainya
     dibandingkan dengan penanda waktu di tabel (sumber kedua, lepas dari transkrip YouTube).

Yang TIDAK diperiksa skrip ini: pilihan tafsir (misalnya 01:02 sanggahan atau bukan).
Pilihan itu dicatat di 32_TABEL_1_4_... Bagian "Kunci keputusan" dan tidak dibuka lagi
kecuali ada kesalahan yang bisa ditunjuk.

Hanya memakai pustaka bawaan Python. Dibuat Claude, 14 November 2026.
"""
import difflib, json, os, re, sys

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TRANSKRIP = os.path.join(AKAR, "referensi_fulltext", "Transkrip_5_Video_Sakral_Agustino_Zulys.md")
PETA = os.path.join(AKAR, "tools", "peta_kalimat_V1.json")
SUARA = os.path.join(AKAR, "referensi_fulltext", "V1_kata_per_waktu_dari_suara_14Nov.json")
NASKAH = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AKAR, "04_NASKAH_PROPOSAL_BARU.md")
TOLERANSI = 1.5  # detik

# Ejaan transkrip otomatis -> ejaan yang dipakai naskah (hanya ejaan, bukan isi)
EJAAN = [("sekedar", "sekadar"), ("ilmuan", "ilmuwan"), ("digaras bawahi", "digarisbawahi"),
         ("zulis", "zulys"), ("senotransplantasi", "xenotransplantasi"), ("fmipaui", "fmipa ui"),
         # ragam ejaan mesin pengenal suara
         ("di garas bawahi", "digarisbawahi"), ("science", "sains"), ("konkrit", "konkret"),
         ("research", "riset"), ("mahatahu", "maha tahu")]
ANGKA = {"dua": 2, "tiga": 3, "empat": 4, "lima": 5}


def norm(s):
    s = s.lower()
    for a, b in EJAAN:
        s = s.replace(a, b)
    s = re.sub(r"[^a-z0-9% ]+", " ", s)
    return re.sub(r"\s+", " ", s).strip()


def detik(mmss):
    m, s = mmss.split(":")
    return int(m) * 60 + int(s)


def mmss(x):
    x = int(round(x))
    return "%02d:%02d" % (x // 60, x % 60)


def muat_transkrip():
    teks = open(TRANSKRIP, encoding="utf-8").read()
    v1 = teks.split("## Video 1")[1].split("## Video 2")[0]
    seg = [(int(m.group(1)) * 60 + float(m.group(2)), m.group(3).strip())
           for m in re.finditer(r"- \[(\d\d):(\d\d\.\d\d)\] (.*)", v1)]
    kata = []
    for i, (t, isi) in enumerate(seg):
        ws = norm(isi).split()
        t1 = seg[i + 1][0] if i + 1 < len(seg) else t + 2.5
        for j, w in enumerate(ws):
            kata.append((w, t + (t1 - t) * j / max(1, len(ws))))
    return kata


def semua_posisi(kata, kutipan):
    q = norm(kutipan).split()
    if not q:
        return []
    return [kata[i][1] for i in range(len(kata) - len(q) + 1)
            if [w for w, _ in kata[i:i + len(q)]] == q]


def token_berwaktu(kata):
    """Daftar (token, detik mulai) dari hasil pengenalan suara; ejaan disamakan tanpa menggeser waktu."""
    W = []
    for w in kata:
        for bagian in re.sub(r"[^a-z0-9% ]+", " ", w["k"].lower()).split():
            W.append((bagian, w["mulai"]))
    for a, b in EJAAN:
        ta, tb = a.split(), b.split()
        i = 0
        while i <= len(W) - len(ta):
            if [x for x, _ in W[i:i + len(ta)]] == ta:
                t0 = W[i][1]
                W[i:i + len(ta)] = [(x, t0) for x in tb]
                i += len(tb)
            else:
                i += 1
    return W


def cek_suara(rows, temuan):
    if not os.path.exists(SUARA):
        print("\n[10] Sumber suara: berkas tidak ada, dilewati")
        return
    data = json.load(open(SUARA, encoding="utf-8"))["model"]
    print("\n[10] Kutipan dan waktu terhadap suara video (pengenalan suara, dua model)")
    for r in rows:
        kut = r.get("kutipan") or []
        if not kut or r["isi"].startswith("Tidak diucapkan"):
            continue
        k = max(kut, key=lambda x: len(x.split()))
        q = norm(k).split()
        t_tabel = detik(r["waktu"])
        hasil = []
        for nama, kata in sorted(data.items()):
            W = token_berwaktu(kata)
            terbaik = (0, None)
            for n in range(max(1, len(q) - 2), len(q) + 3):
                for i in range(0, len(W) - n + 1):
                    if abs(W[i][1] - t_tabel) > 6:
                        continue
                    rasio = difflib.SequenceMatcher(None, " ".join(q), " ".join(x for x, _ in W[i:i + n])).ratio()
                    if rasio > terbaik[0]:
                        terbaik = (rasio, W[i][1])
            hasil.append((nama, terbaik))
        ket = []
        lulus = False
        for nama, (rasio, mulai) in hasil:
            if mulai is None or rasio < 0.8:
                ket.append("%s: tidak cocok" % nama)
                continue
            tepat = int(mulai) == t_tabel
            dekat = abs(mulai - t_tabel) <= 1.0 or tepat
            lulus = lulus or dekat
            ket.append("%s: %.1f dtk (%s), mirip %.0f%%" % (nama, mulai, "tepat" if tepat else ("selisih <=1" if dekat else "JAUH"), rasio * 100))
        print("  %-3s %s  %s  %s" % (r["kode"], r["waktu"], " | ".join(ket), "ok" if lulus else "GAGAL"))
        if not lulus:
            temuan.append("%s: kutipan/waktu tidak cocok dengan suara video" % r["kode"])


def baca_tabel(path):
    baris = open(path, encoding="utf-8").read().split("\n")
    mulai = [i for i, l in enumerate(baris) if l.startswith("**Tabel 1.4")]
    if not mulai:
        sys.exit("Tabel 1.4 tidak ditemukan di " + path)
    i = mulai[0]
    judul = baris[i]
    pengantar = " ".join(baris[max(0, i - 3):i])
    rows = []
    for l in baris[i + 1:]:
        if l.startswith("*Sumber"):
            break
        m = re.match(r"\|\s*([CDWBQR]\d)\s*\|(.*)\|\s*([0-9:–\-]+)\s*\|", l)
        if m:
            rows.append({"kode": m.group(1), "isi": m.group(2).strip(), "waktu": m.group(3).strip()})
    return judul, pengantar, rows


def main():
    kata = muat_transkrip()
    judul, pengantar, rows = baca_tabel(NASKAH)
    temuan = []
    print("Berkas diperiksa :", os.path.basename(NASKAH))
    print("Jumlah baris     :", len(rows))
    print("\n[1-2] Kutipan dan penanda waktu")
    arg = {}
    semua_kutipan = []
    for r in rows:
        arg.setdefault(r["kode"][1], []).append(r)
        kut = re.findall(r"“([^”]+)”", r["isi"])
        r["kutipan"] = kut
        if r["isi"].startswith("Tidak diucapkan"):
            print("  %-3s tersirat (rumusan peneliti), tanpa waktu" % r["kode"])
            continue
        ruj = re.search(r"\((C\d)\)", r["isi"])
        if r["kode"][0] == "D" and ruj and not kut:
            r["rujuk"] = ruj.group(1)
            continue
        if not kut:
            temuan.append("%s: tidak ada kutipan bertanda petik" % r["kode"])
            continue
        t_tabel = detik(r["waktu"])
        terpanjang = max(kut, key=lambda k: len(k.split()))
        for k in kut:
            pos = semua_posisi(kata, k)
            if not pos:
                temuan.append("%s: kutipan tidak ada di transkrip: “%s”" % (r["kode"], k[:50]))
                print("  %-3s GAGAL  kutipan tidak ada di transkrip: %s" % (r["kode"], k[:50]))
                continue
            if k is terpanjang:
                dekat = min(pos, key=lambda p: abs(p - t_tabel))
                sel = abs(dekat - t_tabel)
                ok = sel <= TOLERANSI
                print("  %-3s %s  transkrip %s  selisih %.1f dtk  %s" %
                      (r["kode"], r["waktu"], mmss(dekat), sel, "ok" if ok else "GAGAL"))
                if not ok:
                    temuan.append("%s: waktu %s berselisih %.1f detik dari transkrip (%s)" %
                                  (r["kode"], r["waktu"], sel, mmss(dekat)))
        if r["kode"][0] in "CDWB":
            semua_kutipan += kut

    print("\n[3-5] Susunan tiap argumen")
    for n in sorted(arg):
        jenis = [r["kode"][0] for r in arg[n]]
        print("  Argumen %s: %s | B: %s | R: %s" % (n, " ".join(jenis),
              "ada" if "B" in jenis else "tidak ditemukan", "ada" if "R" in jenis else "tidak ditemukan"))
        for wajib in "CD":
            if wajib not in jenis:
                temuan.append("Argumen %s tidak punya %s" % (n, wajib))
        if jenis.count("W") != 1:
            temuan.append("Argumen %s: jumlah W = %d (harus 1)" % (n, jenis.count("W")))
        klaim = " ".join(k for r in arg[n] if r["kode"][0] == "C" for k in r["kutipan"])
        for r in arg[n]:
            if r["kode"][0] == "Q" and r["kutipan"]:
                if norm(r["kutipan"][0]) not in norm(klaim):
                    temuan.append("%s: “%s” tidak ada di kalimat klaim argumen %s" % (r["kode"], r["kutipan"][0], n))
            if r.get("rujuk"):
                harap = "C%d" % (int(n) - 1)
                asal = [x for x in rows if x["kode"] == r["rujuk"]]
                if r["rujuk"] != harap or not asal or asal[0]["waktu"] != r["waktu"]:
                    temuan.append("%s: rujukan %s atau waktunya tidak cocok dengan klaim argumen sebelumnya" % (r["kode"], r["rujuk"]))

    print("\n[6] Kalimat dikode ganda:", "ada" if len(semua_kutipan) != len(set(semua_kutipan)) else "tidak ada")
    if len(semua_kutipan) != len(set(semua_kutipan)):
        temuan.append("Ada kutipan yang dipakai dua kali")

    print("\n[7] Aturan ketiga (bantahan menjadi argumen tersendiri)")
    peta = json.load(open(PETA, encoding="utf-8"))
    klaim_semua = " ".join(norm(k) for r in rows if r["kode"][0] == "C" for k in r["kutipan"])
    for s in peta["kalimat"]:
        if s.get("bantahan"):
            ok = norm(s["teks"]) in klaim_semua
            print("  Kalimat %d (%s) %s" % (s["no"], s["waktu"], "menjadi klaim: ok" if ok else "TIDAK menjadi klaim: GAGAL"))
            if not ok:
                temuan.append("Aturan ketiga: bantahan pada %s (“%s…”) tidak dikode sebagai klaim" % (s["waktu"], s["teks"][:40]))

    print("\n[8] Jumlah argumen di judul dan kalimat pengantar")
    n_arg = len(arg)
    for nama, teks in (("judul", judul), ("pengantar", pengantar)):
        m = re.search(r"\b(dua|tiga|empat|lima)\s+argumen", teks.lower())
        if m and ANGKA[m.group(1)] != n_arg:
            temuan.append("%s menyebut %s argumen, tabel berisi %d" % (nama, m.group(1), n_arg))
        print("  %-9s: %s | tabel: %d argumen" % (nama, m.group(1) if m else "(tidak menyebut jumlah)", n_arg))

    print("\n[9] Peta kalimat V1 menutup seluruh transkrip")
    gabung = norm(" ".join(s["teks"] for s in peta["kalimat"])).split()
    sama = gabung == [w for w, _ in kata]
    print("  %d kalimat, %d kata; sama persis dengan transkrip: %s" % (len(peta["kalimat"]), len(gabung), "ya" if sama else "TIDAK"))
    if not sama:
        temuan.append("Peta kalimat tidak sama dengan transkrip")

    cek_suara(rows, temuan)

    print("\n" + "=" * 60)
    if temuan:
        print("HASIL: ADA %d TEMUAN" % len(temuan))
        for t in temuan:
            print("  -", t)
        sys.exit(1)
    print("HASIL: LULUS, nol temuan")


if __name__ == "__main__":
    main()
