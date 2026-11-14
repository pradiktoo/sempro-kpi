#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
bangun_halaman.py - membangun RUANG_BELAJAR_SEMPRO.html dari berkas isi/*.md

Cara pakai (dari folder mana pun):
    python BELAJAR_SEMPRO/bangun_halaman.py
atau klik dua kali PERBARUI_HALAMAN.bat.

Hanya memakai pustaka bawaan Python 3 (tidak perlu memasang apa pun).
Yang diubah AI atau manusia adalah berkas di folder isi/. Berkas ini dan
mesin/kerangka.html hanya diubah bila tampilan atau jenis blok perlu ditambah.
Aturan penulisan isi ada di 00_BACA_DULU_CARA_PAKAI_DAN_UPDATE.md.
"""
import sys, os, re, json, html, hashlib, pathlib, shutil, subprocess, tempfile

DIR = pathlib.Path(__file__).resolve().parent
ISI = DIR / "isi"
KERANGKA = DIR / "mesin" / "kerangka.html"
KELUARAN = DIR / "RUANG_BELAJAR_SEMPRO.html"
KERANGKA_CETAK = DIR / "mesin" / "kerangka_cetak.html"
KELUARAN_CETAK = DIR / "CETAK_BELAJAR_SEMPRO.html"
KELUARAN_PDF = DIR / "CETAK_BELAJAR_SEMPRO.pdf"

peringatan = []


def gagal(pesan):
    print("\nGAGAL: " + pesan)
    sys.exit(1)


def kunci(teks):
    return hashlib.md5(teks.encode("utf-8")).hexdigest()[:8]


# --------------------------------------------------------------------------
# Markdown sebaris
# --------------------------------------------------------------------------
CIP = {"ok": '<span class="st">sudah dicek</span>',
       "k": '<span class="st k">belum dicek ke buku</span>',
       "l": '<span class="st l">jawaban lisan</span>'}


def tebal_miring(s):
    """**tebal**, *miring*, ***tebal miring***; \\* untuk bintang biasa."""
    out, tumpuk, i, n = [], [], 0, len(s)

    def buka(t):
        tumpuk.append(t); out.append("<b>" if t == "b" else "<em>")

    def tutup():
        t = tumpuk.pop(); out.append("</b>" if t == "b" else "</em>")

    while i < n:
        ch = s[i]
        if ch == "\\" and i + 1 < n and s[i + 1] == "*":
            out.append("*"); i += 2; continue
        if ch != "*":
            out.append(ch); i += 1; continue
        j = i
        while j < n and s[j] == "*":
            j += 1
        k = min(j - i, 3); i += k
        if k == 3:
            if not tumpuk: buka("b"); buka("em")
            elif len(tumpuk) == 2: tutup(); tutup()
            elif tumpuk[-1] == "em": tutup(); buka("b")
            else: tutup(); buka("em")
        elif k == 2:
            if tumpuk and tumpuk[-1] == "b": tutup()
            elif "b" in tumpuk: tutup(); tutup(); buka("em")
            else: buka("b")
        else:
            if tumpuk and tumpuk[-1] == "em": tutup()
            elif "em" in tumpuk: tutup(); tutup(); buka("b")
            else: buka("em")
    while tumpuk:
        tutup()
    return "".join(out)


def sebaris(s):
    """Mengubah Markdown sebaris menjadi HTML."""
    simpan = []

    def titip(h):
        simpan.append(h); return "\x00%d\x00" % (len(simpan) - 1)

    s = html.escape(s.strip(), quote=False)
    s = re.sub(r"`([^`]+)`", lambda m: titip("<code>" + m.group(1) + "</code>"), s)

    def tautan(m):
        url = m.group(2)
        luar = ' target="_blank" rel="noopener"' if not url.startswith("#") else ""
        return titip('<a href="' + html.escape(url) + '"' + luar + ">" + sebaris_dalam(m.group(1)) + "</a>")

    def sebaris_dalam(t):
        t = re.sub(r"\(\((.+?)\)\)", lambda m: titip('<span class="ck">' + tebal_miring(m.group(1)) + "</span>"), t)
        t = re.sub(r"\{(ok|k|l)\}", lambda m: titip(CIP[m.group(1)]), t)
        t = re.sub(r"\[([CDWBQRP])\](?!\()", lambda m: titip('<span class="el el-%s">%s</span>' % (m.group(1).lower(), m.group(1))), t)
        return tebal_miring(t)

    s = re.sub(r"\[((?:[^\[\]]|\[[^\]]*\])+)\]\(([^)\s]+)\)", tautan, s)
    s = sebaris_dalam(s)
    for _ in range(4):
        s = re.sub(r"\x00(\d+)\x00", lambda m: simpan[int(m.group(1))], s)
    return s


# --------------------------------------------------------------------------
# Membaca berkas dan memecahnya menjadi blok
# --------------------------------------------------------------------------
def baca(path):
    teks = path.read_text(encoding="utf-8-sig").replace("\r\n", "\n")
    if not teks.startswith("---\n"):
        gagal("%s harus diawali blok keterangan di antara dua baris ---" % path.name)
    try:
        kepala, badan = teks[4:].split("\n---\n", 1)
    except ValueError:
        gagal("%s: baris --- penutup blok keterangan tidak ditemukan" % path.name)
    meta = {}
    for baris in kepala.split("\n"):
        if not baris.strip():
            continue
        if ":" not in baris:
            gagal("%s: baris keterangan tanpa titik dua: %r" % (path.name, baris))
        k, v = baris.split(":", 1)
        meta[k.strip()] = v.strip()
    for wajib in ("id", "menu", "judul"):
        if wajib not in meta:
            gagal("%s: keterangan '%s' belum diisi" % (path.name, wajib))
    return meta, badan.split("\n")


RE_BUTIR = re.compile(r"^(\s*)([-*]|\d+\.)\s+(.*)$")


def pecah(baris):
    """Baris-baris Markdown -> daftar blok."""
    blok, i, n = [], 0, len(baris)
    while i < n:
        b = baris[i]
        if not b.strip():
            i += 1; continue
        m = re.match(r"^(#{1,4})\s+(.*)$", b)
        if m:
            blok.append({"t": "h", "tingkat": len(m.group(1)), "teks": m.group(2).strip()}); i += 1; continue
        if b.startswith(">"):
            isi = []
            while i < n and baris[i].startswith(">"):
                isi.append(re.sub(r"^> ?", "", baris[i])); i += 1
            m = re.match(r"^\[!([A-Za-z-]+)\]\s*(.*)$", isi[0]) if isi else None
            if m:
                blok.append({"t": "kotak", "jenis": m.group(1).upper(), "judul": m.group(2).strip(), "baris": isi[1:]})
            else:
                blok.append({"t": "kotak", "jenis": "KUTIP", "judul": "", "baris": isi})
            continue
        if b.lstrip().startswith("|"):
            rows = []
            while i < n and baris[i].lstrip().startswith("|"):
                r = baris[i].strip()
                sel = [c.strip().replace("\\|", "|") for c in re.split(r"(?<!\\)\|", r.strip("|"))]
                if not re.match(r"^[\s:|-]+$", r):
                    rows.append(sel)
                i += 1
            blok.append({"t": "tabel", "baris": rows}); continue
        if RE_BUTIR.match(b):
            butir = []
            while i < n:
                m = RE_BUTIR.match(baris[i])
                if m:
                    urut = m.group(2)[0].isdigit()
                    item = {"teks": m.group(3).strip(), "urut": urut, "anak": []}
                    if len(m.group(1)) >= 2 and butir:
                        butir[-1]["anak"].append(item)
                    else:
                        butir.append(item)
                    i += 1
                elif baris[i].strip() and baris[i].startswith(" ") and butir:
                    sasaran = butir[-1]["anak"][-1] if butir[-1]["anak"] else butir[-1]
                    sasaran["teks"] += " " + baris[i].strip(); i += 1
                elif not baris[i].strip():
                    j = i
                    while j < n and not baris[j].strip():
                        j += 1
                    if j < n and RE_BUTIR.match(baris[j]) and (RE_BUTIR.match(baris[j]).group(2)[0].isdigit() == butir[0]["urut"]):
                        i = j
                    else:
                        break
                else:
                    break
            blok.append({"t": "daftar", "urut": butir[0]["urut"], "butir": butir}); continue
        par = [b.strip()]; i += 1
        while i < n and baris[i].strip() and not baris[i].startswith(">") and not re.match(r"^#{1,4}\s", baris[i]) and not baris[i].lstrip().startswith("|") and not RE_BUTIR.match(baris[i]):
            par.append(baris[i].strip()); i += 1
        blok.append({"t": "p", "teks": " ".join(par)})
    return blok


# --------------------------------------------------------------------------
# Blok -> HTML
# --------------------------------------------------------------------------
RE_ANGKA = re.compile(r"^[\d.,:√–\-\s]+$")


def h_tabel(rows):
    if not rows:
        return ""
    n = max(len(r) for r in rows)
    out = ['<div class="tw"><table>']
    for ri, r in enumerate(rows):
        r = r + [""] * (n - len(r))
        if ri == 0:
            out.append("<tr>" + "".join("<th>" + sebaris(c) + "</th>" for c in r) + "</tr>")
        elif n > 1 and r[0] and not any(r[1:]):
            out.append('<tr><td colspan="%d" class="sela">%s</td></tr>' % (n, sebaris(r[0])))
        else:
            out.append("<tr>" + "".join(('<td class="num">' if c and RE_ANGKA.match(c) else "<td>") + sebaris(c) + "</td>" for c in r) + "</tr>")
    out.append("</table></div>")
    return "\n".join(out)


def h_daftar(b):
    tag = "ol" if b["urut"] else "ul"
    out = ["<" + tag + ">"]
    for it in b["butir"]:
        anak = ""
        if it["anak"]:
            anak = h_daftar({"urut": it["anak"][0]["urut"], "butir": it["anak"]})
        out.append("<li>" + sebaris(it["teks"]) + anak + "</li>")
    out.append("</" + tag + ">")
    return "\n".join(out)


def dua(teks):
    """'kiri :: kanan' -> (kiri, kanan)"""
    if " :: " in teks:
        a, b = teks.split(" :: ", 1)
        return a.strip(), b.strip()
    return teks.strip(), ""


def polos(teks):
    return re.sub(r"^\*\*(.*)\*\*$", r"\1", teks.strip())


def h_kotak(b, ctx):
    jenis, judul = b["jenis"], b["judul"]
    dalam = pecah(b["baris"])
    daftar = next((x for x in dalam if x["t"] == "daftar"), None)
    if jenis == "INTI":
        return '<div class="inti"><b class="lbl">Intinya</b>' + "".join("<p>" + sebaris(x["teks"]) + "</p>" for x in dalam if x["t"] == "p") + "</div>"
    if jenis in ("AKADEMIK", "SEDERHANA"):
        lbl = sebaris(judul) if judul else ("Bahasa akademik" if jenis == "AKADEMIK" else "Bahasa sederhana")
        return '<div class="%s"><span class="lbl">%s</span>%s</div>' % ("ak" if jenis == "AKADEMIK" else "sd", lbl, h_blok(dalam, ctx))
    if jenis == "KARTU":
        return '<div class="card">' + (("<h4>" + sebaris(judul) + "</h4>") if judul else "") + h_blok(dalam, ctx) + "</div>"
    if jenis == "PERINGATAN":
        return '<div class="warnbox">' + h_blok(dalam, ctx) + "</div>"
    if jenis == "CATATAN":
        return "".join('<p class="note">' + sebaris(x["teks"]) + "</p>" for x in dalam if x["t"] == "p")
    if jenis == "AYAT":
        return "".join('<p class="ayat" lang="ar">' + html.escape(x["teks"]) + "</p>" for x in dalam if x["t"] == "p")
    if jenis == "KUTIP":
        isi, ket = [], ""
        for x in dalam:
            if x["t"] == "p" and x["teks"].startswith("Keterangan:"):
                ket = x["teks"][len("Keterangan:"):].strip()
            elif x["t"] == "p":
                isi.append(sebaris(x["teks"]))
        return '<div class="kutip">' + "<br>".join(isi) + (("<small>" + sebaris(ket) + "</small>") if ket else "") + "</div>"
    if jenis == "LANGKAH" and daftar:
        return '<div class="rantai">' + "".join("<div><p>" + sebaris(it["teks"]) + "</p></div>" for it in daftar["butir"]) + "</div>"
    if jenis == "ANGKA" and daftar:
        out = []
        for it in daftar["butir"]:
            a, k = dua(it["teks"])
            out.append("<div><b>" + sebaris(polos(a)) + "</b><span>" + sebaris(k) + "</span></div>")
        return '<div class="angka">' + "".join(out) + "</div>"
    if jenis == "CORONG" and daftar:
        out = []
        for i, it in enumerate(daftar["butir"]):
            a, k = dua(it["teks"])
            out.append('<div style="width:%d%%">%s%s</div>' % (max(100 - 11 * i, 45), sebaris(a), ("<br>" + sebaris(k)) if k else ""))
        return '<div class="corong">' + "".join(out) + "</div>"
    if jenis == "PETA" and daftar:
        out = []
        for i, it in enumerate(daftar["butir"]):
            a, k = dua(it["teks"])
            langkah = []
            for an in it["anak"]:
                m = re.match(r"^\[(.+?)\]\((#[\w-]+)\)\s*(?:::\s*)?(.*)$", an["teks"])
                if not m:
                    gagal("%s: butir PETA harus berbentuk  - [**Nama**](#id) :: keterangan  (ditemukan: %s)" % (ctx["berkas"], an["teks"]))
                langkah.append('<a href="%s"><b>%s</b>%s</a>' % (m.group(2), sebaris(polos(m.group(1))), sebaris(m.group(3))))
            if i:
                out.append('<div class="panah">▼</div>')
            out.append('<div class="band"><div class="q">%s%s</div><div class="steps">%s</div></div>' % (sebaris(polos(a)), ("<small>" + sebaris(k) + "</small>") if k else "", "".join(langkah)))
        return '<div class="peta">' + "".join(out) + "</div>"
    if jenis == "POTONG":
        tb = next((x for x in dalam if x["t"] == "tabel"), None)
        if tb:
            return '<div class="judul-bedah">' + "".join("<div><b>%s</b><span>%s</span><p>%s</p></div>" % tuple(sebaris(c) for c in (r + ["", "", ""])[:3]) for r in tb["baris"][1:]) + "</div>"
    if jenis == "BANDING":
        sisi = []
        for x in dalam:
            if x["t"] == "p" and re.match(r"^\*\*[^*]+\*\*$", x["teks"]):
                sisi.append([x["teks"], []])
            elif sisi:
                sisi[-1][1].append(x)
        out = []
        for i, (kepala, isi) in enumerate(sisi):
            if i:
                out.append('<div class="vs">' + sebaris(judul) + "</div>")
            out.append("<div><h4>" + sebaris(polos(kepala)) + "</h4>" + h_blok(isi, ctx) + "</div>")
        return '<div class="timbang">' + "".join(out) + "</div>"
    if jenis == "CEKLIS" and daftar and ctx.get("cetak"):
        out = []
        for it in daftar["butir"]:
            a, k = dua(re.sub(r"^\[[ xX]\]\s*", "", it["teks"]))
            out.append('<li><span class="kotak"></span><span>%s%s</span></li>' % (sebaris(a), ("<small>" + sebaris(k) + "</small>") if k else ""))
        return '<ul class="cek-c">' + "".join(out) + "</ul>"
    if jenis == "CEKLIS" and daftar:
        out = []
        for it in daftar["butir"]:
            t = re.sub(r"^\[[ xX]\]\s*", "", it["teks"])
            a, k = dua(t)
            out.append('<li><label><input type="checkbox" data-k="%s"><span>%s%s</span></label></li>' % (kunci(a), sebaris(a), ("<small>" + sebaris(k) + "</small>") if k else ""))
        return '<ul class="cek">' + "".join(out) + "</ul>"
    if jenis == "WIDGET":
        if judul not in ctx["widget"]:
            gagal("%s: WIDGET '%s' tidak dikenal. Yang ada: %s" % (ctx["berkas"], judul, ", ".join(sorted(ctx["widget"]))))
        if ctx.get("cetak"):
            return ctx["widget_cetak"].get(judul, "")
        return ctx["widget"][judul]
    peringatan.append("%s: kotak [!%s] tidak dikenal atau isinya tidak sesuai; ditampilkan sebagai kartu biasa" % (ctx["berkas"], jenis))
    return '<div class="card">' + (("<h4>" + sebaris(judul) + "</h4>") if judul else "") + h_blok(dalam, ctx) + "</div>"


def h_blok(blok, ctx):
    out, i = [], 0
    while i < len(blok):
        b = blok[i]
        if b["t"] == "h":
            if b["tingkat"] >= 2:
                out.append("<h%d>%s</h%d>" % (b["tingkat"] + 1, sebaris(b["teks"]), b["tingkat"] + 1))
        elif b["t"] == "p":
            out.append("<p>" + sebaris(b["teks"]) + "</p>")
        elif b["t"] == "tabel":
            out.append(h_tabel(b["baris"]))
        elif b["t"] == "daftar":
            out.append(h_daftar(b))
        elif b["t"] == "kotak":
            if b["jenis"] in ("AKADEMIK", "SEDERHANA"):
                pasangan = [h_kotak(b, ctx)]
                while i + 1 < len(blok) and blok[i + 1]["t"] == "kotak" and blok[i + 1]["jenis"] in ("AKADEMIK", "SEDERHANA"):
                    i += 1; pasangan.append(h_kotak(blok[i], ctx))
                out.append('<div class="duo">' + "".join(pasangan) + "</div>")
            else:
                out.append(h_kotak(b, ctx))
        i += 1
    return "\n".join(out)


# --------------------------------------------------------------------------
# Bagian data: tanya-jawab, kuis, kartu, latihan, contoh diagram
# --------------------------------------------------------------------------
def potong_h3(baris, awalan=""):
    """Memecah baris menjadi [(judul h3, baris isi)]."""
    hasil = []
    for b in baris:
        m = re.match(r"^###\s+(.*)$", b)
        if m:
            j = m.group(1).strip()
            if awalan:
                if not j.startswith(awalan):
                    gagal("judul '### %s' seharusnya diawali '%s'" % (j, awalan))
                j = j[len(awalan):].strip()
            hasil.append((j, []))
        elif hasil:
            hasil[-1][1].append(b)
    return hasil


def data_qa(baris, modul, berkas):
    out = []
    for q, isi in potong_h3(baris, "T:"):
        jawab, dasar, mode = [], [], "a"
        for bl in pecah(isi):
            if bl["t"] != "p":
                gagal("%s: jawaban untuk '%s' hanya boleh berupa paragraf" % (berkas, q))
            if bl["teks"].startswith("Dasar:"):
                mode = "d"; dasar.append(bl["teks"][len("Dasar:"):].strip())
            elif mode == "d":
                dasar.append(bl["teks"])
            else:
                jawab.append(bl["teks"])
        if not jawab:
            gagal("%s: pertanyaan '%s' belum punya jawaban" % (berkas, q))
        if not dasar:
            peringatan.append("%s: pertanyaan '%s' belum punya baris 'Dasar:'" % (berkas, q))
        out.append({"id": "q-" + kunci(q), "m": modul, "q": sebaris(q),
                    "a": "</p><p>".join(sebaris(x) for x in jawab), "d": sebaris(" ".join(dasar))})
    return out


KODE = {"C": "c", "D": "d", "W": "w", "B": "b", "Q": "q", "R": "r", "ARGUMEN BARU": "x"}


def data_lain(nama, baris, berkas, data):
    if nama == "contoh diagram":
        for j, isi in potong_h3(baris):
            tb = next((x for x in pecah(isi) if x["t"] == "tabel"), None)
            if not tb:
                gagal("%s: contoh diagram '%s' harus berupa tabel Elemen | Isi" % (berkas, j))
            d = {r[0].strip().lower(): r[1] for r in tb["baris"][1:] if len(r) > 1}
            for e in "dqcwbr":
                if e not in d:
                    gagal("%s: contoh diagram '%s' belum punya baris %s" % (berkas, j, e.upper()))
            data["contoh"].append({"nama": j, **{e: sebaris(d[e]) for e in "dqcwbr"}, "kal": sebaris(d.get("kalimat", "")), "cat": sebaris(d.get("catatan", ""))})
    elif nama == "latihan":
        tb = next((x for x in pecah(baris) if x["t"] == "tabel"), None)
        if not tb:
            gagal("%s: 'Data: latihan' harus berupa tabel enam kolom" % berkas)
        for r in tb["baris"][1:]:
            r = (r + [""] * 6)[:6]
            kode = KODE.get(r[3].strip().upper())
            if not kode:
                gagal("%s: kolom Kode di latihan harus C, D, W, B, Q, R, atau 'Argumen baru' (ditemukan: %s)" % (berkas, r[3]))
            data["latihan"].append({"v": sebaris(r[0]), "k": sebaris(r[1]), "ctx": sebaris(r[2]), "j": kode, "s": sebaris(r[4]), "u": sebaris(r[5])})
    elif nama == "kuis":
        for q, isi in potong_h3(baris, "S:"):
            pilihan, benar, jelas = [], None, ""
            for bl in pecah(isi):
                if bl["t"] == "daftar":
                    for it in bl["butir"]:
                        m = re.match(r"^\[([ xX])\]\s*(.*)$", it["teks"])
                        if not m:
                            gagal("%s: pilihan kuis '%s' harus diawali [ ] atau [x]" % (berkas, q))
                        if m.group(1).lower() == "x":
                            if benar is not None:
                                gagal("%s: soal '%s' punya lebih dari satu jawaban benar" % (berkas, q))
                            benar = len(pilihan)
                        pilihan.append(sebaris(m.group(2)))
                elif bl["t"] == "p" and bl["teks"].startswith("Penjelasan:"):
                    jelas = sebaris(bl["teks"][len("Penjelasan:"):])
            if benar is None or len(pilihan) < 2:
                gagal("%s: soal '%s' harus punya minimal dua pilihan dan tepat satu [x]" % (berkas, q))
            data["kuis"].append({"q": sebaris(q), "o": pilihan, "j": benar, "u": jelas})
    elif nama == "kartu":
        for j, isi in potong_h3(baris):
            tb = next((x for x in pecah(isi) if x["t"] == "tabel"), None)
            if not tb:
                gagal("%s: tumpukan kartu '%s' harus berupa tabel Depan | Belakang" % (berkas, j))
            data["kartu"].append({"nama": j, "kartu": [[sebaris(r[0]), sebaris(r[1])] for r in tb["baris"][1:] if len(r) > 1]})
    elif nama == "pertanyaan umum":
        data["qa"] += data_qa(baris, "umum", berkas)
    else:
        peringatan.append("%s: bagian '## Data: %s' tidak dikenal dan dilewati" % (berkas, nama))


# --------------------------------------------------------------------------
# Versi cetak: alat interaktif diganti bentuk yang bisa dibaca di kertas
# --------------------------------------------------------------------------
NAMA_ELEMEN = {"d": "Data", "q": "Modalitas", "c": "Klaim", "w": "Pembenaran", "b": "Dukungan", "r": "Sanggahan", "x": "Argumen baru, bukan sanggahan"}


def cip(e):
    return '<span class="el el-%s">%s</span>' % (e, e.upper())


def h_qa_cetak(qa):
    return "".join('<div class="qa-c"><p class="q">%s</p><p>%s</p><p class="dasar"><b>Dasar:</b> %s</p></div>' % (x["q"], x["a"], x["d"]) for x in qa)


def widget_cetak(data):
    w = {}
    out = []
    for c in data["contoh"]:
        out.append("<h4>%s</h4>" % c["nama"])
        out.append('<div class="tw"><table><tr><th>Elemen</th><th>Isi</th></tr>' + "".join(
            "<tr><td>%s %s</td><td>%s</td></tr>" % (cip(e), NAMA_ELEMEN[e], c[e]) for e in "dwbqcr") + "</table></div>")
        if c["kal"]:
            out.append('<p class="kalimat">%s</p>' % c["kal"])
        if c["cat"]:
            out.append('<p class="note">%s</p>' % c["cat"])
    w["diagram-toulmin"] = "\n".join(out)

    soal = "".join("<li><b>%s.</b> %s<br><span class=\"note\">%s</span></li>" % (x["v"], x["k"], x["ctx"]) for x in data["latihan"])
    kunci = "".join("<tr><td class=\"num\">%d</td><td>%s</td><td>%s <span class=\"note\">(sumber jawaban: %s)</span></td></tr>" % (
        i, (cip(x["j"]) + " " if x["j"] != "x" else "") + NAMA_ELEMEN[x["j"]], x["u"], x["s"]) for i, x in enumerate(data["latihan"], 1))
    w["latihan"] = ('<p>Tutup kuncinya dulu. Tentukan kode tiap kalimat: C, D, W, B, Q, R, atau argumen baru.</p><ol class="soal-c">%s</ol>'
                    '<h4>Kunci latihan</h4><div class="tw"><table><tr><th>No</th><th>Kode</th><th>Penjelasan</th></tr>%s</table></div>') % (soal, kunci)

    umum = [x for x in data["qa"] if x["m"] == "umum"]
    w["simulasi"] = ('<p>Di kertas, simulasi dilakukan begini: minta teman membacakan pertanyaan secara acak dari bagian "Kalau ditanya dosen" di tiap bagian. '
                     'Jawab dengan suara keras, baru cocokkan dengan kerangka jawabannya. Tandai dengan pensil pertanyaan yang masih ragu.</p>'
                     + ("<h4>Pertanyaan umum</h4>" + h_qa_cetak(umum) if umum else ""))

    huruf = "abcdefgh"
    soal = "".join("<li>%s<ol type=\"a\">%s</ol></li>" % (x["q"], "".join("<li>%s</li>" % o for o in x["o"])) for x in data["kuis"])
    kunci = "".join("<li><b>%s.</b> %s</li>" % (huruf[x["j"]], x["u"]) for x in data["kuis"])
    w["kuis"] = '<ol class="soal-c">%s</ol><h4>Kunci jawaban kuis</h4><ol class="kunci-c">%s</ol>' % (soal, kunci)

    out = []
    for t in data["kartu"]:
        out.append("<h4>%s</h4>" % t["nama"])
        out.append('<div class="tw"><table><tr><th>Depan</th><th>Belakang</th></tr>' + "".join("<tr><td><b>%s</b></td><td>%s</td></tr>" % (a, b) for a, b in t["kartu"]) + "</table></div>")
    w["kartu-hafalan"] = '<p>Tutup kolom kanan dengan kertas, lalu coba ingat isinya.</p>' + "\n".join(out)
    return w


# --------------------------------------------------------------------------
# Merakit halaman
# --------------------------------------------------------------------------
def rakit(daftar, ctx_dasar, cetak):
    bagian, nav, kelompok_terakhir = [], [], None
    for d in daftar:
        meta, sid, qa = d["meta"], d["meta"]["id"], d["qa"]
        ctx = dict(ctx_dasar, berkas=d["nama"], cetak=cetak)
        h = ['<!-- BAGIAN: %s | BERKAS ISI: isi/%s | BAHAN: %s -->' % (sid, d["nama"], html.escape(meta.get("bahan", "-")))]
        h.append('<section class="modul" id="%s">' % sid)
        if meta.get("jenis") == "pembuka":
            versi = "".join("<span>" + sebaris(v) + "</span>" for v in meta.get("versi", "").split("|") if v.strip())
            h.append('<div class="hero"><h1>%s</h1><p>%s</p><div class="ver">%s</div></div>' % (sebaris(meta["judul"]), sebaris(meta.get("pengantar", "")), versi))
        else:
            h.append('<div class="mhead"><span class="no">%s</span><h2>%s</h2>%s</div>' % (
                sebaris(meta.get("nomor", "")), sebaris(meta["judul"]),
                ('<span class="src">' + sebaris(meta["sumber-naskah"]) + "</span>") if meta.get("sumber-naskah") else ""))
        h.append(h_blok(pecah(d["isi"]), ctx))
        if qa and cetak:
            h.append("<h3>Kalau ditanya dosen</h3>" + h_qa_cetak(qa))
        elif qa:
            h.append('<div class="qa-h"><h3>Kalau ditanya dosen</h3><span class="note">%d pertanyaan. Jawab dulu, baru buka.</span></div><div class="qa">' % len(qa))
            for x in qa:
                h.append('<details><summary><span>%s</span></summary><div class="ans"><p>%s</p><p class="dasar"><b>Dasar:</b> %s</p></div></details>' % (x["q"], x["a"], x["d"]))
            h.append("</div>")
        if meta.get("tugas"):
            t = html.escape(meta["tugas"])
            if cetak:
                h.append('<div class="tulis"><b>Dengan bahasaku sendiri.</b> %s<div class="ruang"></div></div>' % t)
            else:
                h.append('<div class="bahasaku"><label for="tulis-%s">Dengan bahasaku sendiri</label><textarea id="tulis-%s" placeholder="Tulis di sini dengan kalimatmu sendiri."></textarea><p class="note">%s</p></div>' % (sid, sid, t))
        h.append("</section>")
        bagian.append("\n".join(h))

        kel = meta.get("kelompok", "")
        if cetak:
            if meta.get("jenis") != "pembuka":
                nav.append("<li>%s</li>" % html.escape(re.sub(r"^\d+\.\s*", "", meta["menu"])))
        else:
            if kel and kel != kelompok_terakhir:
                nav.append('<div class="grp">%s</div>' % html.escape(kel))
            centang = '<span class="tk"%s>✓</span>' % (' style="visibility:hidden"' if meta.get("jenis") == "pembuka" else "")
            nav.append('<a class="nl" href="#%s">%s%s</a>' % (sid, centang, html.escape(meta["menu"])))
        kelompok_terakhir = kel or kelompok_terakhir
    return bagian, nav


def isi_kerangka(kerangka, ganti, nama):
    for k, v in ganti.items():
        if k not in kerangka:
            gagal("%s tidak memuat penanda %s" % (nama, k))
        kerangka = kerangka.replace(k, v)
    return kerangka


def cari_peramban():
    """Mencari Edge atau Chrome untuk membuat PDF. Boleh tidak ketemu."""
    calon = []
    for dasar in (os.environ.get("ProgramFiles(x86)"), os.environ.get("ProgramFiles"), os.environ.get("LocalAppData")):
        if dasar:
            calon += [os.path.join(dasar, "Microsoft", "Edge", "Application", "msedge.exe"),
                      os.path.join(dasar, "Google", "Chrome", "Application", "chrome.exe")]
    calon += ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "/Applications/Microsoft Edge.app/Contents/MacOS/Microsoft Edge"]
    for c in calon:
        if os.path.isfile(c):
            return c
    for nama in ("msedge", "google-chrome", "google-chrome-stable", "chromium", "chromium-browser", "chrome"):
        c = shutil.which(nama)
        if c:
            return c
    return None


def buat_pdf():
    peramban = cari_peramban()
    if not peramban:
        return "PDF tidak dibuat: Edge atau Chrome tidak ditemukan. Buka %s lalu tekan Ctrl+P." % KELUARAN_CETAK.name
    sementara = tempfile.mkdtemp(prefix="belajar_pdf_")
    tujuan = pathlib.Path(sementara) / "hasil.pdf"
    perintah = [peramban, "--headless", "--disable-gpu", "--no-first-run", "--no-pdf-header-footer", "--print-to-pdf-no-header",
                "--virtual-time-budget=8000", "--user-data-dir=" + os.path.join(sementara, "profil"),
                "--print-to-pdf=" + str(tujuan), KELUARAN_CETAK.as_uri()]
    if hasattr(os, "geteuid") and os.geteuid() == 0:
        perintah.insert(1, "--no-sandbox")
    try:
        subprocess.run(perintah, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=120)
        if not tujuan.exists() or tujuan.stat().st_size < 1000:
            return "PDF tidak dibuat: peramban tidak menghasilkan berkas. Buka %s lalu tekan Ctrl+P." % KELUARAN_CETAK.name
        shutil.copyfile(str(tujuan), str(KELUARAN_PDF))
        return "Selesai: %s (%d KB)" % (KELUARAN_PDF.name, KELUARAN_PDF.stat().st_size // 1024)
    except PermissionError:
        return "PDF tidak diganti: %s sedang terbuka di aplikasi lain. Tutup dulu, lalu jalankan lagi." % KELUARAN_PDF.name
    except Exception as e:
        return "PDF tidak dibuat (%s). Buka %s lalu tekan Ctrl+P." % (type(e).__name__, KELUARAN_CETAK.name)
    finally:
        shutil.rmtree(sementara, ignore_errors=True)


def bangun():
    if not KERANGKA.exists():
        gagal("mesin/kerangka.html tidak ditemukan")
    berkas = sorted(ISI.glob("*.md"))
    if not berkas:
        gagal("tidak ada berkas .md di folder isi/")
    kerangka = KERANGKA.read_text(encoding="utf-8")
    widget = {}

    def ambil(m):
        widget[m.group(1)] = m.group(2).strip(); return ""

    kerangka = re.sub(r'<template data-widget="([\w-]+)">(.*?)</template>\s*', ambil, kerangka, flags=re.S)

    # langkah 1: baca semua berkas, kumpulkan data
    data = {"namaModul": {}, "qa": [], "contoh": [], "latihan": [], "kuis": [], "kartu": []}
    daftar, id_terpakai, pembuka = [], set(), None
    for path in berkas:
        meta, baris = baca(path)
        sid = meta["id"]
        if not re.match(r"^[a-z][a-z0-9-]*$", sid):
            gagal("%s: id hanya boleh huruf kecil, angka, dan tanda hubung" % path.name)
        if sid in id_terpakai:
            gagal("%s: id '%s' sudah dipakai berkas lain" % (path.name, sid))
        id_terpakai.add(sid)
        isi, wadah, qa_baris, lain = [], None, [], {}
        for b in baris:
            m = re.match(r"^##\s+(.*)$", b)
            if m:
                j = m.group(1).strip()
                if j == "Kalau ditanya dosen":
                    wadah = qa_baris; continue
                if j.startswith("Data:"):
                    wadah = lain.setdefault(j[5:].strip().lower(), []); continue
                wadah = None
            (isi if wadah is None else wadah).append(b)
        qa = data_qa(qa_baris, sid, path.name)
        data["qa"] += qa
        for nama, br in lain.items():
            data_lain(nama, br, path.name, data)
        data["namaModul"][sid] = re.sub(r"^\d+\.\s*", "", meta["menu"])
        if meta.get("jenis") == "pembuka":
            pembuka = meta
        daftar.append({"meta": meta, "isi": isi, "qa": qa, "nama": path.name})
    if pembuka is None:
        gagal("harus ada satu berkas dengan keterangan  jenis: pembuka  (biasanya 00_mulai.md)")
    data["namaModul"]["umum"] = "Pertanyaan umum"
    for wajib, nama in (("contoh", "contoh diagram"), ("latihan", "latihan"), ("kuis", "kuis"), ("kartu", "kartu")):
        if not data[wajib]:
            peringatan.append("bagian '## Data: %s' tidak ditemukan di berkas mana pun" % nama)
    ctx = {"widget": widget, "widget_cetak": widget_cetak(data)}

    # langkah 2: halaman layar
    bagian, nav = rakit(daftar, ctx, False)
    KELUARAN.write_text(isi_kerangka(kerangka, {
        "{{JUDUL_HALAMAN}}": html.escape(pembuka["judul"]),
        "{{SUBJUDUL}}": sebaris(pembuka.get("subjudul", "")),
        "{{DAFTAR_ISI}}": "\n".join(nav),
        "{{ISI}}": "\n\n".join(bagian),
        "{{PENUTUP}}": sebaris(pembuka.get("penutup", "")),
        "{{DATA_JSON}}": json.dumps(data, ensure_ascii=False).replace("</", "<\\/"),
    }, "mesin/kerangka.html"), encoding="utf-8", newline="\n")
    print("Selesai: " + KELUARAN.name)
    print("  %d bagian, %d tanya-jawab, %d soal kuis, %d kartu, %d kalimat latihan, %d contoh diagram" % (
        len(bagian), len(data["qa"]), len(data["kuis"]), sum(len(k["kartu"]) for k in data["kartu"]), len(data["latihan"]), len(data["contoh"])))

    # langkah 3: versi cetak dan PDF
    if KERANGKA_CETAK.exists():
        bagian, nav = rakit(daftar, ctx, True)
        KELUARAN_CETAK.write_text(isi_kerangka(KERANGKA_CETAK.read_text(encoding="utf-8"), {
            "{{JUDUL_HALAMAN}}": html.escape(pembuka["judul"]),
            "{{DAFTAR_ISI}}": "\n".join(nav),
            "{{ISI}}": "\n\n".join(bagian),
            "{{PENUTUP}}": sebaris(pembuka.get("penutup", "")),
        }, "mesin/kerangka_cetak.html"), encoding="utf-8", newline="\n")
        print("Selesai: " + KELUARAN_CETAK.name + " (versi cetak)")
        print(buat_pdf())
    else:
        peringatan.append("mesin/kerangka_cetak.html tidak ditemukan; versi cetak tidak dibuat")
    for p in peringatan:
        print("  PERINGATAN: " + p)


if __name__ == "__main__":
    try:
        sys.stdout.reconfigure(encoding="utf-8")
    except Exception:
        pass
    bangun()
