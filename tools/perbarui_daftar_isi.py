"""Menghitung nomor halaman daftar isi, lalu membangun ulang docx.

Cara pakai (dari folder SEMPRO YUK):
    python tools/perbarui_daftar_isi.py

Butuh LibreOffice (soffice) dan pdftotext. Bila keduanya tidak ada, pakai
python tools/build_docx.py seperti biasa; angka terakhir di tools/toc_pages.json
tetap dipakai, dan Word akan menawarkan pembaruan field saat berkas dibuka.
"""
import json, os, re, shutil, subprocess, sys, tempfile

TOOLS = os.path.dirname(os.path.abspath(__file__))
BASE = os.path.dirname(TOOLS)
MD = os.path.join(BASE, "04_NASKAH_PROPOSAL_BARU.md")
OUT_JSON = os.path.join(TOOLS, "toc_pages.json")
BUILD = [sys.executable, os.path.join(TOOLS, "build_docx.py")]

def norm(t):
    return re.sub(r"[^0-9a-z]", "", t.lower())

def headings():
    body = open(MD, encoding="utf-8").read().split("### Catatan Kaki (*Footnotes*)")[0]
    body = "## A. Latar Belakang" + body.split("## A. Latar Belakang", 1)[1]
    out = []
    for line in body.splitlines():
        m = re.match(r"^(#{2,4}) (.+)$", line.rstrip())
        if m:
            out.append(m.group(2).strip().replace("*", ""))
    return out

def main():
    soffice = shutil.which("soffice") or shutil.which("libreoffice")
    pdftotext = shutil.which("pdftotext")
    if not soffice or not pdftotext:
        print("LibreOffice/pdftotext tidak ditemukan; nomor halaman tidak dihitung ulang.")
        subprocess.run(BUILD, check=True)
        return
    tmp = tempfile.mkdtemp()
    docx = os.path.join(tmp, "naskah.docx")
    if os.path.exists(OUT_JSON):
        os.remove(OUT_JSON)
    subprocess.run(BUILD + [docx], check=True, stdout=subprocess.DEVNULL)
    subprocess.run([soffice, "--headless", "--convert-to", "pdf", "--outdir", tmp, docx],
                   check=True, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL)
    txt = subprocess.run([pdftotext, "-layout", os.path.join(tmp, "naskah.pdf"), "-"],
                         check=True, capture_output=True, text=True).stdout
    pages = txt.split("\f")
    # halaman isi pertama = halaman sesudah halaman terakhir yang bertitik-titik (daftar isi)
    start = max(i for i, p in enumerate(pages) if re.search(r"\.{8,}", p)) + 1
    result, cur = {}, start
    for h in headings():
        key = norm(h)[:28]
        found = None
        for i in range(cur, len(pages)):
            if any(norm(l).startswith(key) for l in pages[i].splitlines()):
                found = i
                break
        if found is None:
            print("TIDAK KETEMU:", h)
            continue
        cur = found
        result[h] = str(found - start + 1)
    with open(OUT_JSON, "w", encoding="utf-8") as f:
        json.dump(result, f, ensure_ascii=False, indent=1)
    subprocess.run(BUILD, check=True)
    print(f"{len(result)} judul diberi nomor halaman; halaman isi = {len(pages) - 1 - start}")

if __name__ == "__main__":
    main()
