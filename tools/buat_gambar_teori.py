"""Menggambar ulang Gambar 1.2 (skema Toulmin) dan Bagan 1.1 (kerangka pemikiran).

Isi kotak diambil dari naskah 04 (daftar enam elemen di H.1.a dan blok mermaid di H.3),
supaya gambar tidak memuat istilah yang tidak ada di naskah.

Cara pakai (dari folder SEMPRO YUK):
    python tools/buat_gambar_teori.py
Butuh pustaka Pillow (pip install pillow). Hasil: assets/skema_toulmin.png dan
assets/kerangka_pemikiran_baru.png. JANGAN menjalankan tools/make_diagram.ps1 sesudahnya
untuk dua gambar ini, karena skrip lama itu masih memuat isi versi lama.
"""
import os
from PIL import Image, ImageDraw, ImageFont

BASE = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS = os.path.join(BASE, "assets")

def _font(bold, size):
    names = (["LiberationSerif-Bold.ttf", "timesbd.ttf", "DejaVuSerif-Bold.ttf"] if bold
             else ["LiberationSerif-Regular.ttf", "times.ttf", "DejaVuSerif.ttf"])
    dirs = ["/usr/share/fonts/truetype/liberation", "/usr/share/fonts/truetype/dejavu",
            r"C:\Windows\Fonts", ""]
    for n in names:
        for d in dirs:
            try:
                return ImageFont.truetype(os.path.join(d, n) if d else n, size)
            except OSError:
                pass
    return ImageFont.load_default()

INK = (17, 24, 39)
LINE = (30, 58, 138)
W = 1400

def wrap(draw, text, font, maxw):
    out, cur = [], ""
    for word in text.split():
        t = (cur + " " + word).strip()
        if draw.textlength(t, font=font) <= maxw:
            cur = t
        else:
            out.append(cur)
            cur = word
    if cur:
        out.append(cur)
    return out

def box(draw, xy, title, body, fill, ft, fb):
    x0, y0, x1, y1 = xy
    draw.rectangle(xy, fill=fill, outline=LINE, width=4)
    pad = 18
    lines_t = wrap(draw, title, ft, x1 - x0 - 2 * pad)
    lines_b = wrap(draw, body, fb, x1 - x0 - 2 * pad) if body else []
    ht, hb = ft.size + 8, fb.size + 8
    total = len(lines_t) * ht + (10 if lines_b else 0) + len(lines_b) * hb
    y = y0 + ((y1 - y0) - total) / 2
    for ln in lines_t:
        draw.text(((x0 + x1) / 2, y), ln, font=ft, fill=INK, anchor="ma")
        y += ht
    y += 10 if lines_b else 0
    for ln in lines_b:
        draw.text(((x0 + x1) / 2, y), ln, font=fb, fill=INK, anchor="ma")
        y += hb

def arrow(draw, p0, p1):
    draw.line([p0, p1], fill=INK, width=5)
    (x0, y0), (x1, y1) = p0, p1
    s = 16
    if abs(x1 - x0) >= abs(y1 - y0):
        d = 1 if x1 > x0 else -1
        tri = [(x1, y1), (x1 - d * s * 1.6, y1 - s), (x1 - d * s * 1.6, y1 + s)]
    else:
        d = 1 if y1 > y0 else -1
        tri = [(x1, y1), (x1 - s, y1 - d * s * 1.6), (x1 + s, y1 - d * s * 1.6)]
    draw.polygon(tri, fill=INK)

def skema_toulmin(path):
    H = 1020
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    ft, fb = _font(True, 34), _font(False, 32)
    biru, kuning, hijau, merah = (239, 246, 255), (254, 249, 195), (240, 253, 244), (254, 242, 242)
    D = (20, 30, 440, 300); Q = (500, 60, 900, 270); C = (960, 30, 1380, 300)
    Wb = (150, 400, 640, 620); B = (150, 720, 640, 990); R = (760, 400, 1380, 680)
    box(d, D, "DATA (D)", "Fakta, hasil pengamatan, atau dalil yang dipakai langsung sebagai landasan klaim", biru, ft, fb)
    box(d, Q, "MODALITAS / QUALIFIER (Q)", "Penanda derajat kepastian klaim", kuning, ft, fb)
    box(d, C, "KLAIM / CLAIM (C)", "Pernyataan atau kesimpulan yang diajukan agar diterima khalayak", biru, ft, fb)
    box(d, Wb, "PEMBENARAN / WARRANT (W)", "Alasan yang menghubungkan data dengan klaim", hijau, ft, fb)
    box(d, B, "DUKUNGAN / BACKING (B)", "Landasan yang menopang pembenaran ketika pembenaran itu diragukan", hijau, ft, fb)
    box(d, R, "SANGGAHAN / REBUTTAL (R)", "Kondisi pengecualian yang membatasi berlakunya klaim penutur sendiri", merah, ft, fb)
    arrow(d, (440, 165), (500, 165))
    arrow(d, (900, 165), (960, 165))
    arrow(d, (470, 400), (470, 172))
    arrow(d, (395, 720), (395, 620))
    arrow(d, (930, 400), (930, 172))
    im.save(path, dpi=(300, 300))

def kerangka(path):
    H = 1560
    im = Image.new("RGB", (W, H), "white")
    d = ImageDraw.Draw(im)
    ft, fb = _font(True, 34), _font(False, 32)
    biru, ungu, hijau, kuning = (239, 246, 255), (237, 233, 254), (240, 253, 244), (254, 249, 195)
    cx = W // 2
    rows = [
        ((200, 20, 1200, 170), "Realitas Dakwah Sains", "Nalar sains penonton dan fenomena cocokologi", biru),
        ((200, 230, 1200, 380), "Kanal @agustinozulys730", "Profesor Agustino Zulys", biru),
        ((200, 440, 1200, 590), "Lima Video Terpilih", "Segmen #BehindTheScience", biru),
        ((200, 650, 1200, 800), "Payung Keilmuan: Ilmu Komunikasi", "Teori argumentasi dan retorika", ungu),
    ]
    for xy, t, b, f in rows:
        box(d, xy, t, b, f, ft, fb)
    for y0, y1 in [(170, 230), (380, 440), (590, 650)]:
        arrow(d, (cx, y0), (cx, y1))
    D1 = (40, 870, 660, 1050); D2 = (740, 870, 1360, 1050)
    box(d, D1, "Pisau Analisis", "Model argumentasi Toulmin", hijau, ft, fb)
    box(d, D2, "Konsep Pendukung", "Retorika public speaking (pronuntiatio) dan penyajian visual", hijau, ft, fb)
    arrow(d, (350, 800), (350, 870)); arrow(d, (1050, 800), (1050, 870))
    E = (20, 1120, 440, 1300); F = (490, 1120, 910, 1300); G = (960, 1120, 1380, 1300)
    box(d, E, "Rumusan Masalah 1", "Claim, data, warrant", kuning, ft, fb)
    box(d, F, "Rumusan Masalah 2", "Backing, qualifier, rebuttal", kuning, ft, fb)
    box(d, G, "Rumusan Masalah 3", "Penyampaian lisan dan visual", kuning, ft, fb)
    arrow(d, (230, 1050), (230, 1120)); arrow(d, (575, 1050), (575, 1120)); arrow(d, (1170, 1050), (1170, 1120))
    Hh = (120, 1370, 1280, 1540)
    box(d, Hh, "Pemetaan Struktur Argumentasi", "Dakwah sains-Islam di YouTube Shorts", biru, ft, fb)
    arrow(d, (230, 1300), (230, 1370)); arrow(d, (700, 1300), (700, 1370)); arrow(d, (1170, 1300), (1170, 1370))
    im.save(path, dpi=(300, 300))

if __name__ == "__main__":
    skema_toulmin(os.path.join(ASSETS, "skema_toulmin.png"))
    kerangka(os.path.join(ASSETS, "kerangka_pemikiran_baru.png"))
    print("Selesai: skema_toulmin.png dan kerangka_pemikiran_baru.png")
