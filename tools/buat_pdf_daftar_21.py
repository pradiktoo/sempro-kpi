# -*- coding: utf-8 -*-
"""Membangun 21_DAFTAR_59_CATATAN_KAKI_DAN_TAUTAN_UNDUH.pdf dari berkas .md-nya.

Cara pakai (dari folder SEMPRO YUK):
    python tools/buat_pdf_daftar_21.py

Butuh pustaka reportlab (pip install reportlab).
Isi PDF sepenuhnya berasal dari berkas .md; skrip ini tidak menambah isi.
Urutan di PDF: Bagian B (yang perlu Dito verifikasi), lalu A, lalu C.
Tiap tabel di Bagian A dan B diberi kolom "Cek" berisi kotak centang.
"""
import os
import re
import sys

from reportlab.lib import colors
from reportlab.lib.pagesizes import A4, landscape
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import CondPageBreak, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

AKAR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
NAMA = "21_DAFTAR_59_CATATAN_KAKI_DAN_TAUTAN_UNDUH"
SUMBER = sys.argv[1] if len(sys.argv) > 1 else os.path.join(AKAR, NAMA + ".md")
HASIL = sys.argv[2] if len(sys.argv) > 2 else os.path.join(AKAR, NAMA + ".pdf")

# Huruf yang punya kotak centang (U+2610). Dicoba berurutan.
CALON_HURUF = [
    ("/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf", "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"),
    (r"C:\Windows\Fonts\DejaVuSans.ttf", r"C:\Windows\Fonts\DejaVuSans-Bold.ttf"),
    (r"C:\Windows\Fonts\seguisym.ttf", r"C:\Windows\Fonts\seguisym.ttf"),
    (r"C:\Windows\Fonts\arial.ttf", r"C:\Windows\Fonts\arialbd.ttf"),
]
HURUF, TEBAL, KOTAK = "Helvetica", "Helvetica-Bold", "[  ]"
for biasa, tebal in CALON_HURUF:
    if os.path.exists(biasa) and os.path.exists(tebal):
        pdfmetrics.registerFont(TTFont("Isi", biasa))
        pdfmetrics.registerFont(TTFont("IsiTebal", tebal))
        HURUF, TEBAL = "Isi", "IsiTebal"
        if "arial" not in biasa.lower():
            KOTAK = "\u2610"
        break

S_JUDUL = ParagraphStyle("judul", fontName=TEBAL, fontSize=14, leading=18, spaceAfter=3)
S_SUB = ParagraphStyle("sub", fontName=HURUF, fontSize=8.5, leading=11.5, textColor=colors.HexColor("#444444"), spaceAfter=3)
S_H2 = ParagraphStyle("h2", fontName=TEBAL, fontSize=11.5, leading=15, spaceBefore=8, spaceAfter=4)
S_H3 = ParagraphStyle("h3", fontName=TEBAL, fontSize=9.5, leading=13, spaceBefore=6, spaceAfter=3)
S_ISI = ParagraphStyle("isi", fontName=HURUF, fontSize=8.5, leading=11.5, spaceAfter=3)
S_SEL = ParagraphStyle("sel", fontName=HURUF, fontSize=7.6, leading=9.8)
S_KEPALA = ParagraphStyle("kepala", fontName=TEBAL, fontSize=7.6, leading=9.8, textColor=colors.white)
S_KOTAK = ParagraphStyle("kotak", fontName=HURUF, fontSize=11, leading=12, alignment=1)

BIRU = "#1a4f8b"
MERAH = "#a32d2d"


def rapikan(teks):
    """Markdown sebaris -> tanda reportlab; tautan dijadikan bisa diklik."""
    teks = teks.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    teks = re.sub(r"`([^`]+)`", r"\1", teks)
    teks = re.sub(r"\*\*([^*]+)\*\*", lambda m: '<font name="%s">%s</font>' % (TEBAL, m.group(1)), teks)
    teks = re.sub(r"(?<![\w*])\*([^*]+)\*(?![\w*])", r"\1", teks)

    def tautan(m):
        url = m.group(0).rstrip(".,;")
        sisa = m.group(0)[len(url):]
        return '<link href="%s"><font color="%s">%s</font></link>%s' % (url, BIRU, url, sisa)

    return re.sub(r"https?://[^\s|]+", tautan, teks)


def baca_blok(baris):
    """Pecah .md menjadi blok: ('h1'|'h2'|'h3'|'p'|'li', teks) atau ('tabel', [baris])."""
    blok, i = [], 0
    while i < len(baris):
        b = baris[i].rstrip()
        if not b:
            i += 1
        elif b.startswith("|"):
            isi = []
            while i < len(baris) and baris[i].startswith("|"):
                sel = [s.strip() for s in baris[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{2,}:?", s) for s in sel):
                    isi.append(sel)
                i += 1
            blok.append(("tabel", isi))
        else:
            m = re.match(r"(#{1,3}) (.*)", b)
            if m:
                blok.append(("h%d" % len(m.group(1)), m.group(2)))
            elif b.startswith("- "):
                blok.append(("li", b[2:]))
            else:
                blok.append(("p", b))
            i += 1
    return blok


def lebar_kolom(kepala, lebar, cek):
    """Lebar kolom menurut judul kolom; sisanya dibagi rata."""
    tetap = {"No": 9, "Status": 15, "Menutup": 24}
    sisa_lebar = lebar - (11 * mm if cek else 0)
    hasil = [tetap.get(k, 0) * mm for k in kepala]
    bebas = [j for j, w in enumerate(hasil) if w == 0]
    bobot = {"Sumber": 1.25, "Tautan": 1.5, "Catatan": 1.25, "Buku": 0.95, "Caranya": 1.6}
    total = sum(bobot.get(kepala[j], 1.0) for j in bebas)
    ruang = sisa_lebar - sum(hasil)
    for j in bebas:
        hasil[j] = ruang * bobot.get(kepala[j], 1.0) / total
    return hasil + ([11 * mm] if cek else [])


def buat_tabel(isi, lebar, cek):
    kepala = isi[0]
    data = [[Paragraph(rapikan(k), S_KEPALA) for k in kepala] + ([Paragraph("Cek", S_KEPALA)] if cek else [])]
    gaya = [
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#2c2c2a")),
        ("GRID", (0, 0), (-1, -1), 0.4, colors.HexColor("#b4b2a9")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("TOPPADDING", (0, 0), (-1, -1), 3),
        ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
        ("LEFTPADDING", (0, 0), (-1, -1), 3.5),
        ("RIGHTPADDING", (0, 0), (-1, -1), 3.5),
    ]
    for n, sel in enumerate(isi[1:], 1):
        sel = (sel + [""] * len(kepala))[: len(kepala)]
        belum = any("BELUM" in s for s in sel)
        baris = []
        for s in sel:
            teks = "<br/>".join(rapikan(bagian_sel) for bagian_sel in s.split(" · "))
            if "BELUM" in s and len(s) < 12:
                teks = '<font name="%s" color="%s">BELUM</font>' % (TEBAL, MERAH)
            baris.append(Paragraph(teks, S_SEL))
        if cek:
            baris.append(Paragraph(KOTAK, S_KOTAK))
        data.append(baris)
        if belum:
            gaya.append(("BACKGROUND", (0, n), (-1, n), colors.HexColor("#fcebeb")))
    t = Table(data, colWidths=lebar_kolom(kepala, lebar, cek), repeatRows=1)
    t.setStyle(TableStyle(gaya))
    return t


def main():
    baris = open(SUMBER, encoding="utf-8").read().split("\n")
    blok = baca_blok(baris)

    # Pisahkan pembuka dan bagian-bagian bertanda "## X."
    pembuka, bagian, kini = [], {}, None
    for b in blok:
        if b[0] == "h2":
            kini = b[1][:1]
            bagian[kini] = [b]
        elif kini is None:
            pembuka.append(b)
        else:
            bagian[kini].append(b)
    urutan = [k for k in ("B", "A", "C") if k in bagian] + [k for k in bagian if k not in ("B", "A", "C")]

    halaman = landscape(A4)
    tepi = 12 * mm
    lebar = halaman[0] - 2 * tepi
    alur = []

    def tambah(b, cek):
        jenis = b[0]
        if jenis == "h1":
            alur.append(Paragraph(rapikan(re.sub(r"^\d+ — ", "", b[1])), S_JUDUL))
        elif jenis == "h2":
            alur.append(Paragraph(rapikan(b[1]), S_H2))
        elif jenis == "h3":
            alur.append(CondPageBreak(45 * mm))  # judul tidak tertinggal sendirian di kaki halaman
            alur.append(Paragraph(rapikan(b[1]), S_H3))
        elif jenis == "p":
            alur.append(Paragraph(rapikan(b[1]), S_ISI))
        elif jenis == "li":
            alur.append(Paragraph("• " + rapikan(b[1]), S_ISI))
        elif jenis == "tabel":
            alur.append(buat_tabel(b[1], lebar, cek))
            alur.append(Spacer(1, 4))

    for b in pembuka:
        if b[0] == "h1":
            tambah(b, False)
        else:
            alur.append(Paragraph(("• " if b[0] == "li" else "") + rapikan(b[1]), S_SUB))
    for k in urutan:
        for b in bagian[k]:
            tambah(b, cek=k in ("A", "B"))

    def kaki(kanvas, dok):
        kanvas.setFont(HURUF, 7)
        kanvas.setFillColor(colors.HexColor("#666666"))
        kanvas.drawString(tepi, 6 * mm, "Proposal Sempro Dito · dibangun dari %s.md" % NAMA)
        kanvas.drawRightString(halaman[0] - tepi, 6 * mm, "Halaman %d" % dok.page)

    dok = SimpleDocTemplate(
        HASIL, pagesize=halaman, leftMargin=tepi, rightMargin=tepi, topMargin=11 * mm, bottomMargin=12 * mm,
        title="Daftar 59 Catatan Kaki: Status dan Tautan Unduh", author="Proyek Sempro Dito",
    )
    dok.build(alur, onFirstPage=kaki, onLaterPages=kaki)
    print("Selesai:", HASIL)


if __name__ == "__main__":
    main()
