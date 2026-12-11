import os
import re
import sys
import zipfile
import subprocess
from xml.sax.saxutils import escape

# Portable paths relative to the SEMPRO YUK project root
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
ASSETS_DIR = os.path.join(BASE_DIR, "assets")
TOOLS_DIR = os.path.join(BASE_DIR, "tools")
MD_PATH = os.path.join(BASE_DIR, "04_NASKAH_PROPOSAL_BARU.md")
OUT_DOCX = sys.argv[1] if len(sys.argv) > 1 else os.path.join(BASE_DIR, "Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx")
LOGO_PATH = os.path.join(ASSETS_DIR, "uin_logo.jpg")
OBS_PATH = os.path.join(ASSETS_DIR, "observasi_awal_shorts.png")
TOULMIN_PATH = os.path.join(ASSETS_DIR, "skema_toulmin.png")
DIAGRAM_PATH = os.path.join(ASSETS_DIR, "kerangka_pemikiran_baru.png")

os.makedirs(ASSETS_DIR, exist_ok=True)

# 1. Ensure all 3 diagrams are generated via tools/make_diagram.ps1
ps_file = os.path.join(TOOLS_DIR, "make_diagram.ps1")
if os.path.exists(ps_file) and (not os.path.exists(DIAGRAM_PATH) or not os.path.exists(OBS_PATH) or not os.path.exists(TOULMIN_PATH)):
    subprocess.run(["powershell", "-NoProfile", "-ExecutionPolicy", "Bypass", "-File", ps_file], check=True)

# 2. Parse 04_NASKAH_PROPOSAL_BARU.md
with open(MD_PATH, "r", encoding="utf-8") as f:
    md_text = f.read()

footnotes_dict = {}
fn_pattern = re.compile(r"^\[\^(\d+)\]:\s*(.+)$", re.MULTILINE)
for m in fn_pattern.finditer(md_text):
    footnotes_dict[int(m.group(1))] = m.group(2).strip()

body_md = md_text.split("### Catatan Kaki (*Footnotes*)")[0].strip()

# Extract fallback page numbers from the markdown DAFTAR ISI / TABEL / GAMBAR tables
page_lookup = {}
for line in body_md.split("## A. Latar Belakang")[0].splitlines():
    s = line.strip()
    if s.startswith("|") and s.endswith("|"):
        cols = [c.strip().replace("**", "") for c in s[1:-1].split("|")]
        if len(cols) == 2 and cols[0] not in ("Komponen Proposal Penelitian", ":---"):
            page_lookup[cols[0].replace("*", "")] = cols[1]
        elif len(cols) == 3 and cols[0] not in ("Nomor Tabel", "Nomor Gambar", ":---"):
            key = f"{cols[0]} {cols[1]}".replace("*", "")
            page_lookup[cols[0].replace("*", "")] = cols[2]
            page_lookup[key] = cols[2]

# Nomor halaman daftar isi hasil hitung tools/perbarui_daftar_isi.py (bila ada).
# Tanpa berkas ini, angka di daftar isi hanya angka sementara sampai Word memperbarui field.
import json
TOC_PAGES_PATH = os.path.join(TOOLS_DIR, "toc_pages.json")
if os.path.exists(TOC_PAGES_PATH):
    with open(TOC_PAGES_PATH, "r", encoding="utf-8") as f:
        page_lookup.update(json.load(f))

def parse_inline_runs(text, font_size_half_pts=24, force_bold=False, force_italic=False, font_name="Times New Roman", rtl=False):
    # tanda * di dalam `...` (mis. nama akun yang disamarkan) dijaga agar tidak terbaca sebagai tebal/miring
    text = re.sub(r"`([^`]+)`", lambda m: "*" + m.group(1).replace("*", "\ue000") + "*", text)
    fn_split_re = re.compile(r"(\[\^\d+\])")
    bold_re = re.compile(r"(\*\*(?:(?!\*\*).)+\*\*)")
    italic_re = re.compile(r"(\*[^*]+\*)")

    def emit_run(txt, is_b, is_i):
        if not txt:
            return ""
        txt = txt.replace("\ue000", "*")
        # Pastikan simbol salawat (U+FDFA) dalam teks Latin memakai font Arab agar tidak menjadi kotak
        if not rtl and "\ufdfa" in txt:
            parts = re.split(r"(\ufdfa)", txt)
            out = []
            for p in parts:
                if not p:
                    continue
                if p == "\ufdfa":
                    rpr_ar = f'<w:rFonts w:ascii="Traditional Arabic" w:hAnsi="Traditional Arabic" w:cs="Traditional Arabic"/><w:sz w:val="{font_size_half_pts}"/><w:szCs w:val="{font_size_half_pts}"/><w:rtl/><w:lang w:bidi="ar-SA"/>'
                    out.append(f'<w:r><w:rPr>{rpr_ar}</w:rPr><w:t xml:space="preserve">{escape(p)}</w:t></w:r>')
                else:
                    out.append(emit_run(p, is_b, is_i))
            return "".join(out)
        rpr = f'<w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:cs="{font_name}"/><w:sz w:val="{font_size_half_pts}"/><w:szCs w:val="{font_size_half_pts}"/>'
        if rtl:
            rpr += '<w:rtl/><w:lang w:bidi="ar-SA"/>'
        if is_b:
            rpr += "<w:b/><w:bCs/>"
        if is_i:
            rpr += "<w:i/><w:iCs/>"
        return f'<w:r><w:rPr>{rpr}</w:rPr><w:t xml:space="preserve">{escape(txt)}</w:t></w:r>'

    xml_runs = []
    for chunk in fn_split_re.split(text):
        if not chunk:
            continue
        if chunk.startswith("[^") and chunk.endswith("]"):
            fn_id = int(chunk[2:-1])
            xml_runs.append(
                f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/>'
                f'<w:rFonts w:ascii="{font_name}" w:hAnsi="{font_name}" w:cs="{font_name}"/>'
                f'<w:sz w:val="{font_size_half_pts}"/><w:szCs w:val="{font_size_half_pts}"/><w:vertAlign w:val="superscript"/></w:rPr>'
                f'<w:footnoteReference w:id="{fn_id}"/></w:r>'
            )
            continue
        for b_part in bold_re.split(chunk):
            if not b_part:
                continue
            is_b = force_bold
            inner = b_part
            if b_part.startswith("**") and b_part.endswith("**") and len(b_part) > 4:
                is_b = True
                inner = b_part[2:-2]
            for i_part in italic_re.split(inner):
                if not i_part:
                    continue
                is_i = force_italic
                leaf = i_part
                if i_part.startswith("*") and i_part.endswith("*") and len(i_part) > 2:
                    is_i = True
                    leaf = i_part[1:-1]
                xml_runs.append(emit_run(leaf, is_b, is_i))
    return "".join(xml_runs)

def make_p(runs_xml, align="both", line_spacing=360, space_before=0, space_after=120, first_line=0, left=0, right=0, hanging=0, page_break_before=False, keep_next=False, p_style=None, outline_lvl=None, extra_ppr="", line_rule="auto"):
    ppr = []
    if p_style:
        ppr.append(f'<w:pStyle w:val="{p_style}"/>')
    if page_break_before:
        ppr.append("<w:pageBreakBefore/>")
    if keep_next:
        ppr.append("<w:keepNext/>")
    if outline_lvl is not None:
        ppr.append(f'<w:outlineLvl w:val="{outline_lvl}"/>')
    if extra_ppr:
        ppr.append(extra_ppr)
    ppr.append(f'<w:spacing w:before="{space_before}" w:after="{space_after}" w:line="{line_spacing}" w:lineRule="{line_rule}"/>')
    ind = []
    if left:
        ind.append(f'w:left="{left}"')
    if right:
        ind.append(f'w:right="{right}"')
    if first_line:
        ind.append(f'w:firstLine="{first_line}"')
    if hanging:
        ind.append(f'w:hanging="{hanging}"')
    if ind:
        ppr.append(f'<w:ind {" ".join(ind)}/>')
    ppr.append(f'<w:jc w:val="{align}"/>')
    return f'<w:p><w:pPr>{"".join(ppr)}</w:pPr>{runs_xml}</w:p>'

# Bidang teks B5 JIS: 182 mm - 40 mm (kiri) - 30 mm (kanan) = 112 mm = 4.032.000 EMU
TEXT_WIDTH_EMU = 4000000

def png_size(path):
    """Baca lebar/tinggi PNG dari header IHDR (tanpa PIL)."""
    import struct
    with open(path, "rb") as f:
        head = f.read(24)
    if head[:8] == b"\x89PNG\r\n\x1a\n" and head[12:16] == b"IHDR":
        w, h = struct.unpack(">II", head[16:24])
        return w, h
    return None

def cy_for(path, cx_emu, fallback_cy):
    """Tinggi EMU proporsional terhadap ukuran PNG asli, agar bagan tidak gepeng bila tingginya berubah."""
    sz = png_size(path)
    if not sz: return fallback_cy
    return int(cx_emu * sz[1] / sz[0])

def make_drawing_inline(rel_id, doc_pr_id, name, cx_emu, cy_emu):
    return f'''<w:r>
      <w:drawing>
        <wp:inline distT="0" distB="0" distL="0" distR="0">
          <wp:extent cx="{cx_emu}" cy="{cy_emu}"/>
          <wp:effectExtent l="0" t="0" r="0" b="0"/>
          <wp:docPr id="{doc_pr_id}" name="{escape(name)}"/>
          <wp:cNvGraphicFramePr>
            <a:graphicFrameLocks xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main" noChangeAspect="1"/>
          </wp:cNvGraphicFramePr>
          <a:graphic xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main">
            <a:graphicData uri="http://schemas.openxmlformats.org/drawingml/2006/picture">
              <pic:pic xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
                <pic:nvPicPr>
                  <pic:cNvPr id="{doc_pr_id}" name="{escape(name)}"/>
                  <pic:cNvPicPr/>
                </pic:nvPicPr>
                <pic:blipFill>
                  <a:blip r:embed="{rel_id}"/>
                  <a:stretch><a:fillRect/></a:stretch>
                </pic:blipFill>
                <pic:spPr>
                  <a:xfrm><a:off x="0" y="0"/><a:ext cx="{cx_emu}" cy="{cy_emu}"/></a:xfrm>
                  <a:prstGeom prst="rect"><a:avLst/></a:prstGeom>
                </pic:spPr>
              </pic:pic>
            </a:graphicData>
          </a:graphic>
        </wp:inline>
      </w:drawing>
    </w:r>'''

def make_table(rows):
    tbl_pr = '''<w:tblPr>
      <w:tblW w:w="5000" w:type="pct"/>
      <w:tblBorders>
        <w:top w:val="single" w:sz="6" w:space="0" w:color="000000"/>
        <w:left w:val="single" w:sz="6" w:space="0" w:color="000000"/>
        <w:bottom w:val="single" w:sz="6" w:space="0" w:color="000000"/>
        <w:right w:val="single" w:sz="6" w:space="0" w:color="000000"/>
        <w:insideH w:val="single" w:sz="4" w:space="0" w:color="000000"/>
        <w:insideV w:val="single" w:sz="4" w:space="0" w:color="000000"/>
      </w:tblBorders>
      <w:tblCellMar>
        <w:top w:w="80" w:type="dxa"/>
        <w:left w:w="60" w:type="dxa"/>
        <w:bottom w:w="80" w:type="dxa"/>
        <w:right w:w="60" w:type="dxa"/>
      </w:tblCellMar>
    </w:tblPr>'''
    # Lebar kolom proporsional terhadap panjang isi (bidang teks B5 = 6350 twips),
    # supaya kolom judul panjang tidak sesempit kolom angka.
    TABLE_WIDTH = 6350
    ncol = max(len(r) for r in rows)
    weights = []
    for c in range(ncol):
        lens = [len(re.sub(r"[*`_]", "", r[c])) for r in rows if c < len(r)]
        body_max = max(lens[1:]) if len(lens) > 1 else lens[0]
        weights.append(max(6, min(60, body_max)) ** 0.75)
    tot = sum(weights)
    # Tabel berkolom banyak (tujuh atau lebih) memakai huruf 9 pt agar muat di B5.
    cell_sz = 18 if ncol >= 7 else 20
    # Lebar minimum tiap kolom = kata terpanjang di kolom itu (huruf 10 pt), supaya
    # kata dan angka tidak terpotong di tengah. Sisa lebar dibagi menurut bobot isi.
    def _word_w(word, bold):
        w = 0
        for ch in word:
            if ch.isdigit(): w += 100
            elif ch in ".,:;'`!|": w += 55
            elif ch.isupper(): w += 140
            else: w += 96
        return int(w * (1.1 if bold else 1.0) * cell_sz / 20)
    mins = []
    for c in range(ncol):
        best = 0
        for r_i, r in enumerate(rows):
            if c < len(r):
                for word in re.sub(r"[*`_“”\"]", "", r[c]).replace("–", " ").replace("-", " ").split():
                    best = max(best, _word_w(word, r_i == 0))
        mins.append(best + 118)
    if sum(mins) >= TABLE_WIDTH:
        # Tidak muat: kolom terlebar (biasanya judul) mengalah, kolom lain tetap utuh.
        big = max(range(ncol), key=lambda i: weights[i])
        rest = sum(m for i, m in enumerate(mins) if i != big)
        if TABLE_WIDTH - rest >= 1500:
            widths = [m for m in mins]
            widths[big] = TABLE_WIDTH - rest
        else:
            widths = [max(520, int(TABLE_WIDTH * w / tot)) for w in weights]
    else:
        spare = TABLE_WIDTH - sum(mins)
        widths = [m + int(spare * w / tot) for m, w in zip(mins, weights)]
    scale = TABLE_WIDTH / sum(widths)
    widths = [int(w * scale) for w in widths]
    # Tabel pendek dijaga utuh dalam satu halaman bersama judulnya.
    keep_together = len(rows) <= 8
    grid = "<w:tblGrid>" + "".join(f'<w:gridCol w:w="{w}"/>' for w in widths) + "</w:tblGrid>"
    tbl_pr = tbl_pr.replace('<w:tblW w:w="5000" w:type="pct"/>', f'<w:tblW w:w="{TABLE_WIDTH}" w:type="dxa"/><w:tblLayout w:type="fixed"/>')
    tbl_pr = tbl_pr + grid
    tr_xmls = []
    for r_idx, row in enumerate(rows):
        is_header = (r_idx == 0)
        tc_xmls = []
        for c_idx, cell_txt in enumerate(row):
            shd = '<w:shd w:val="clear" w:color="auto" w:fill="E2E8F0"/>' if is_header else ''
            align = "center" if (is_header or c_idx == 0) else "left"
            runs = parse_inline_runs(cell_txt.strip(), font_size_half_pts=cell_sz, force_bold=is_header)
            p = make_p(runs, align=align, line_spacing=240, space_before=20, space_after=20,
                       keep_next=(keep_together and r_idx < len(rows) - 1))
            tcw = f'<w:tcW w:w="{widths[c_idx]}" w:type="dxa"/>'
            tc_xmls.append(f'<w:tc><w:tcPr>{tcw}{shd}<w:vAlign w:val="center"/></w:tcPr>{p}</w:tc>')
        tr_pr = "<w:trPr><w:cantSplit/><w:tblHeader/></w:trPr>" if is_header else "<w:trPr><w:cantSplit/></w:trPr>"
        tr_xmls.append(f'<w:tr>{tr_pr}{"".join(tc_xmls)}</w:tr>')
    return f'<w:tbl>{tbl_pr}{"".join(tr_xmls)}</w:tbl>'

def wrap_bookmark(runs_xml, bm_id, bm_name):
    return f'<w:bookmarkStart w:id="{bm_id}" w:name="{bm_name}"/>{runs_xml}<w:bookmarkEnd w:id="{bm_id}"/>'

def make_toc_entry_p(label_md, bm_name, default_pg, level=1, bold_entry=False, include_fld_begin=False, fld_instr=None, include_fld_end=False):
    left_indent = {1: 0, 2: 360, 3: 720}.get(level, 0)
    p_style = f"TOC{level}"
    tabs_xml = '<w:tabs><w:tab w:val="right" w:leader="dot" w:pos="6340"/></w:tabs>'
    prefix_xml = ""
    if include_fld_begin and fld_instr:
        prefix_xml = (
            '<w:r><w:fldChar w:fldCharType="begin"/></w:r>'
            f'<w:r><w:instrText xml:space="preserve"> {fld_instr} </w:instrText></w:r>'
            '<w:r><w:fldChar w:fldCharType="separate"/></w:r>'
        )
    suffix_xml = '<w:r><w:fldChar w:fldCharType="end"/></w:r>' if include_fld_end else ""

    label_runs = parse_inline_runs(label_md, 24, force_bold=bold_entry)
    tab_run = '<w:r><w:rPr><w:noProof/></w:rPr><w:tab/></w:r>'
    pageref_runs = (
        '<w:r><w:rPr><w:noProof/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>'
        f'<w:r><w:rPr><w:noProof/></w:rPr><w:instrText xml:space="preserve"> PAGEREF {bm_name} \\h </w:instrText></w:r>'
        '<w:r><w:rPr><w:noProof/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>'
        + parse_inline_runs(str(default_pg), 24, force_bold=bold_entry) +
        '<w:r><w:rPr><w:noProof/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>'
    )
    hyperlink_xml = f'<w:hyperlink w:anchor="{bm_name}" w:history="1">{label_runs}{tab_run}{pageref_runs}</w:hyperlink>'
    return make_p(
        prefix_xml + hyperlink_xml + suffix_xml,
        align="both",
        line_spacing=300,
        space_before=0,
        space_after=60,
        left=left_indent,
        p_style=p_style,
        extra_ppr=tabs_xml
    )

# 3. Parse main body from "## A. Latar Belakang" onwards to build body elements and collect TOC items
main_md_part = body_md.split("## A. Latar Belakang Masalah Penelitian", 1)[1]
main_lines = ["## A. Latar Belakang Masalah Penelitian"] + main_md_part.splitlines()

bm_counter = 10
toc_items = [
    ("HALAMAN SAMPUL", "_TocCover", "i", 1, True),
    ("DAFTAR ISI", "_TocDaftarIsi", "ii", 1, True),
    ("DAFTAR TABEL", "_TocDaftarTabel", "iv", 1, True),
    ("DAFTAR GAMBAR", "_TocDaftarGambar", "v", 1, True),
]
table_toc_items = []
figure_toc_items = []
main_body_elements = []

in_mermaid = False
in_table = False
table_rows = []
in_daftar_pustaka = False

for raw_line in main_lines:
    line = raw_line.rstrip()
    if line.strip().startswith("```mermaid"):
        in_mermaid = True
        continue
    if in_mermaid:
        if line.strip().startswith("```"):
            in_mermaid = False
            bm_counter += 1
            bm_name = f"_TocFig{bm_counter}"
            cap_txt = "Bagan 1.1 Kerangka Pemikiran Penelitian Struktur Argumentasi Pesan Dakwah"
            pg_val = page_lookup.get("Bagan 1.1", "21")
            figure_toc_items.append((f"**Bagan 1.1** Kerangka Pemikiran Penelitian Struktur Argumentasi Pesan Dakwah", bm_name, pg_val))
            runs = wrap_bookmark(parse_inline_runs(f"**{cap_txt}**", 22, True), bm_counter, bm_name)
            main_body_elements.append(make_p(runs, align="center", line_spacing=240, space_before=160, space_after=60, keep_next=True))
            main_body_elements.append(make_p(make_drawing_inline("rIdDiagram", 104, "Bagan 1.1 Kerangka Pemikiran", TEXT_WIDTH_EMU, cy_for(DIAGRAM_PATH, TEXT_WIDTH_EMU, 3228000)), align="center", line_spacing=240, space_before=60, space_after=60))
            main_body_elements.append(make_p(parse_inline_runs("*Sumber: Olahan Peneliti (2026).*", 20, False, True), align="center", line_spacing=240, space_before=0, space_after=180))
        continue

    if line.strip().startswith("![Gambar 1.1"):
        bm_counter += 1
        bm_name = f"_TocFig{bm_counter}"
        pg_val = page_lookup.get("Gambar 1.1", "4")
        figure_toc_items.append(("**Gambar 1.1** Dokumentasi Pengamatan Awal Konten *YouTube Shorts* Profesor Agustino Zulys", bm_name, pg_val))
        runs = wrap_bookmark(parse_inline_runs("**Gambar 1.1 Dokumentasi Pengamatan Awal Konten *YouTube Shorts* Profesor Agustino Zulys**", 22, True), bm_counter, bm_name)
        main_body_elements.append(make_p(runs, align="center", line_spacing=240, space_before=160, space_after=60, keep_next=True))
        main_body_elements.append(make_p(make_drawing_inline("rIdObs", 102, "Gambar 1.1 Observasi Awal", TEXT_WIDTH_EMU, cy_for(OBS_PATH, TEXT_WIDTH_EMU, 1920000)), align="center", line_spacing=240, space_before=60, space_after=60))
        continue

    if line.strip().startswith("![Gambar 1.2") or line.strip().startswith("![Gambar 2.1"):
        bm_counter += 1
        bm_name = f"_TocFig{bm_counter}"
        pg_val = page_lookup.get("Gambar 1.2", "15")
        figure_toc_items.append(("**Gambar 1.2** Skema Anatomi Enam Elemen Argumentasi Stephen E. Toulmin", bm_name, pg_val))
        runs = wrap_bookmark(parse_inline_runs("**Gambar 1.2 Skema Anatomi Enam Elemen Argumentasi Stephen E. Toulmin**", 22, True), bm_counter, bm_name)
        main_body_elements.append(make_p(runs, align="center", line_spacing=240, space_before=160, space_after=60, keep_next=True))
        main_body_elements.append(make_p(make_drawing_inline("rIdToulmin", 103, "Gambar 1.2 Skema Toulmin", TEXT_WIDTH_EMU, cy_for(TOULMIN_PATH, TEXT_WIDTH_EMU, 1943000)), align="center", line_spacing=240, space_before=60, space_after=60))
        continue

    if line.strip().startswith("|") and line.strip().endswith("|"):
        cells = [c.strip() for c in line.strip()[1:-1].split("|")]
        if all(re.match(r"^:?-+:?$", c) for c in cells):  # pemisah Markdown, termasuk ":-:"
            continue
        in_table = True
        table_rows.append(cells)
        continue
    else:
        if in_table and table_rows:
            main_body_elements.append(make_table(table_rows))
            table_rows = []
            in_table = False

    if not line.strip() or line.strip() == "---":
        continue

    if line.startswith("## "):
        h_txt = line[3:].strip()
        if "Daftar Pustaka" in h_txt or "DAFTAR PUSTAKA" in h_txt:
            in_daftar_pustaka = True
        bm_counter += 1
        bm_name = f"_TocH{bm_counter}"
        clean_key = h_txt.replace("*", "")
        pg_val = page_lookup.get(clean_key, "1")
        toc_items.append((h_txt, bm_name, pg_val, 1, True))
        runs = wrap_bookmark(parse_inline_runs(h_txt, 24, True), bm_counter, bm_name)
        main_body_elements.append(make_p(runs, align="both", line_spacing=360, space_before=240, space_after=140, page_break_before=in_daftar_pustaka, keep_next=True, p_style="Heading1", outline_lvl=0))
    elif line.startswith("### "):
        h_txt = line[4:].strip()
        bm_counter += 1
        bm_name = f"_TocH{bm_counter}"
        clean_key = h_txt.replace("*", "")
        pg_val = page_lookup.get(clean_key, "7")
        toc_items.append((h_txt, bm_name, pg_val, 2, False))
        runs = wrap_bookmark(parse_inline_runs(h_txt, 24, True), bm_counter, bm_name)
        main_body_elements.append(make_p(runs, align="both", line_spacing=360, space_before=180, space_after=80, left=360, keep_next=True, p_style="Heading2", outline_lvl=1))
    elif line.startswith("#### "):
        h_txt = line[5:].strip()
        bm_counter += 1
        bm_name = f"_TocH{bm_counter}"
        clean_key = h_txt.replace("*", "")
        pg_val = page_lookup.get(clean_key, "14")
        toc_items.append((h_txt, bm_name, pg_val, 3, False))
        runs = wrap_bookmark(parse_inline_runs(h_txt, 24, True), bm_counter, bm_name)
        main_body_elements.append(make_p(runs, align="both", line_spacing=360, space_before=140, space_after=60, left=540, keep_next=True, p_style="Heading3", outline_lvl=2))
    elif line.startswith("**Tabel "):
        bm_counter += 1
        bm_name = f"_TocTbl{bm_counter}"
        clean_cap = line.strip().strip("*")
        m_tbl = re.match(r"^(Tabel\s+\d+\.\d+)\s+(.+)$", clean_cap)
        if m_tbl:
            t_num = m_tbl.group(1)
            t_title = m_tbl.group(2)
            pg_val = page_lookup.get(t_num, "6")
            table_toc_items.append((f"**{t_num}** {t_title}", bm_name, pg_val))
        runs = wrap_bookmark(parse_inline_runs(line, 22, True), bm_counter, bm_name)
        main_body_elements.append(make_p(runs, align="center", line_spacing=240, space_before=160, space_after=80, keep_next=True))
    elif line.startswith("*Sumber:"):
        main_body_elements.append(make_p(parse_inline_runs(line, 20, False, True), align="center", line_spacing=240, space_before=60, space_after=160))
    elif re.search(r"[\u0600-\u06FF]", line):
        main_body_elements.append(make_p(parse_inline_runs(line.strip(), 32, False, False, "Traditional Arabic", rtl=True), align="start", line_spacing=560, line_rule="exact", space_before=140, space_after=120, left=120, right=120, extra_ppr="<w:bidi/>"))  # tinggi baris ayat dikunci 28 pt agar halaman tidak bergeser bila huruf Arab di komputer lain berbeda (log 45)
    elif line.startswith("> "):
        q_txt = line[2:].strip()
        main_body_elements.append(make_p(parse_inline_runs(q_txt, 22), align="both", line_spacing=240, space_before=60, space_after=140, left=720, right=360))
    else:
        m_num = re.match(r"^(\s*)(\d+\.)\s*(.+)$", line)
        m_bul = re.match(r"^(\s*)[\*\-]\s+(.+)$", line)
        if in_daftar_pustaka and m_num:
            bib_txt = m_num.group(3).strip()
            main_body_elements.append(make_p(parse_inline_runs(bib_txt, 24), align="left", line_spacing=360, space_before=0, space_after=120, left=720, hanging=720))  # rata kiri agar tautan panjang tidak merenggangkan baris
        elif m_num:
            indent_spaces = len(m_num.group(1))
            left_twips = 540 if indent_spaces == 0 else 900
            num_str = m_num.group(2) + " " + m_num.group(3)
            main_body_elements.append(make_p(parse_inline_runs(num_str, 24), align="both", line_spacing=360, space_before=0, space_after=60, left=left_twips, hanging=360))
        elif m_bul:
            indent_spaces = len(m_bul.group(1))
            left_twips = 540 if indent_spaces == 0 else 900
            bul_str = "• " + m_bul.group(2)
            main_body_elements.append(make_p(parse_inline_runs(bul_str, 24), align="both", line_spacing=360, space_before=0, space_after=60, left=left_twips, hanging=280))
        else:
            main_body_elements.append(make_p(parse_inline_runs(line.strip(), 24), align="both", line_spacing=360, space_before=0, space_after=120, first_line=720))

if in_table and table_rows:
    main_body_elements.append(make_table(table_rows))

# 4. Build Front Matter (Section 1: Cover Page, Native Word DAFTAR ISI, DAFTAR TABEL, DAFTAR GAMBAR)
front_elements = []

# Cover Page — Pedoman FDIKOM 2024 (Bab III A.1): judul, keterangan tujuan, logo, nama, NIM,
# peminatan/prodi/fakultas/universitas, tahun; Times New Roman 12, spasi 1, rata tengah.
DOSEN_PEMBIMBING = "Muhammad Fanshoby, M.Sos."
def _c(txt, bold=False, before=0, after=0):
    return make_p(parse_inline_runs(txt, 24, bold), align="center", line_spacing=240, space_before=before, space_after=after)
front_elements.append(make_p(wrap_bookmark(parse_inline_runs("ANALISIS STRUKTUR ARGUMENTASI PESAN DAKWAH PROFESOR AGUSTINO ZULYS TENTANG SAINS DAN ISLAM DI *YOUTUBE SHORTS*", 24, True), 1, "_TocCover"), align="center", line_spacing=240, space_before=240, space_after=480))
front_elements.append(_c("PROPOSAL SKRIPSI", True, 0, 240))
front_elements.append(_c("Diajukan untuk Memenuhi Salah Satu Syarat", False, 0, 0))
front_elements.append(_c("Seminar Proposal Skripsi", False, 0, 600))
front_elements.append(make_p(make_drawing_inline("rIdLogo", 101, "Logo UIN Jakarta", 1250000, 1210000), align="center", line_spacing=240, space_before=0, space_after=600))
front_elements.append(_c("Dosen Pembimbing:", False, 0, 0))
front_elements.append(_c(DOSEN_PEMBIMBING, True, 0, 480))
front_elements.append(_c("Disusun Oleh:", False, 0, 0))
front_elements.append(_c("MOCH. PRADIKTO SATRIA RAMADHAN", True, 0, 0))
front_elements.append(_c("NIM: 11230510000108", True, 0, 900))
front_elements.append(_c("PEMINATAN *PUBLIC SPEAKING*", True, 0, 0))
front_elements.append(_c("PROGRAM STUDI", True, 0, 0))
front_elements.append(_c("KOMUNIKASI DAN PENYIARAN ISLAM", True, 0, 0))
front_elements.append(_c("FAKULTAS DAKWAH DAN ILMU KOMUNIKASI", True, 0, 0))
front_elements.append(_c("UNIVERSITAS ISLAM NEGERI", True, 0, 0))
front_elements.append(_c("SYARIF HIDAYATULLAH JAKARTA", True, 0, 0))
front_elements.append(_c("1448 H / 2026 M", True, 0, 0))

# DAFTAR ISI (Native Word Table of Contents SDT + TOC field + dot leaders)
front_elements.append(make_p(wrap_bookmark(parse_inline_runs("DAFTAR ISI", 24, True), 2, "_TocDaftarIsi"), align="center", line_spacing=360, space_before=0, space_after=240, page_break_before=True, keep_next=True, p_style="TOCHeading"))

if len(table_toc_items) <= 5:
    toc_items = [t for t in toc_items if t[1] != "_TocDaftarTabel"]
if len(figure_toc_items) <= 5:
    toc_items = [t for t in toc_items if t[1] != "_TocDaftarGambar"]

toc_p_list = []
for idx, (lbl, bm, pg, lvl, is_b) in enumerate(toc_items):
    is_first = (idx == 0)
    is_last = (idx == len(toc_items) - 1)
    toc_p_list.append(make_toc_entry_p(
        lbl, bm, pg, level=lvl, bold_entry=is_b,
        include_fld_begin=is_first,
        fld_instr='TOC \\o "1-3" \\h \\z \\u',
        include_fld_end=is_last
    ))

toc_sdt = f'''<w:sdt>
  <w:sdtPr>
    <w:docPartObj>
      <w:docPartGallery w:val="Table of Contents"/>
      <w:docPartUnique/>
    </w:docPartObj>
  </w:sdtPr>
  <w:sdtContent>
    {"".join(toc_p_list)}
  </w:sdtContent>
</w:sdt>'''
front_elements.append(toc_sdt)

# DAFTAR TABEL & DAFTAR GAMBAR: pedoman hanya memintanya bila tabel/gambar lebih dari lima.
if len(table_toc_items) > 5:
  front_elements.append(make_p(wrap_bookmark(parse_inline_runs("DAFTAR TABEL", 24, True), 3, "_TocDaftarTabel"), align="center", line_spacing=360, space_before=0, space_after=240, page_break_before=True, keep_next=True, p_style="TOCHeading"))
  for lbl, bm, pg in table_toc_items:
    front_elements.append(make_toc_entry_p(lbl, bm, pg, level=1, bold_entry=False))

# DAFTAR GAMBAR (Native dot-leader paragraphs with hyperlinks & PAGEREF)
if len(figure_toc_items) > 5:
  front_elements.append(make_p(wrap_bookmark(parse_inline_runs("DAFTAR GAMBAR", 24, True), 4, "_TocDaftarGambar"), align="center", line_spacing=360, space_before=0, space_after=240, page_break_before=True, keep_next=True, p_style="TOCHeading"))
  for lbl, bm, pg in figure_toc_items:
    front_elements.append(make_toc_entry_p(lbl, bm, pg, level=1, bold_entry=False))

# Section 1 break (Roman numerals i, ii, iii, iv; TitlePage enabled so Cover has no number)
sect1_pr = '''<w:p><w:pPr>
  <w:sectPr>
    <w:footerReference w:type="default" r:id="rIdFooter1"/>
    <w:pgSz w:w="10319" w:h="14571"/>
    <w:pgMar w:top="1701" w:right="1701" w:bottom="1701" w:left="2268" w:header="720" w:footer="720" w:gutter="0"/>
    <w:pgNumType w:fmt="lowerRoman" w:start="1"/>
    <w:titlePg/>
  </w:sectPr>
</w:pPr></w:p>'''
front_elements.append(sect1_pr)

# Section 2 (Main body: Arabic numerals starting at 1)
sect2_pr = '''<w:sectPr>
  <w:footerReference w:type="default" r:id="rIdFooter2"/>
  <w:pgSz w:w="10319" w:h="14571"/>
  <w:pgMar w:top="1701" w:right="1701" w:bottom="1701" w:left="2268" w:header="720" w:footer="720" w:gutter="0"/>
  <w:pgNumType w:fmt="decimal" w:start="1"/>
</w:sectPr>'''

document_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:document xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
            xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships"
            xmlns:wp="http://schemas.openxmlformats.org/drawingml/2006/wordprocessingDrawing"
            xmlns:a="http://schemas.openxmlformats.org/drawingml/2006/main"
            xmlns:pic="http://schemas.openxmlformats.org/drawingml/2006/picture">
  <w:body>
    {"".join(front_elements)}
    {"".join(main_body_elements)}
    {sect2_pr}
  </w:body>
</w:document>'''

fn_items = [
    '''<w:footnote w:type="separator" w:id="-1">
      <w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:separator/></w:r></w:p>
    </w:footnote>''',
    '''<w:footnote w:type="continuationSeparator" w:id="0">
      <w:p><w:pPr><w:spacing w:after="0" w:line="240" w:lineRule="auto"/></w:pPr><w:r><w:continuationSeparator/></w:r></w:p>
    </w:footnote>'''
]
for fn_id in sorted(footnotes_dict.keys()):
    fn_txt = footnotes_dict[fn_id]
    fn_runs = (
        f'<w:r><w:rPr><w:rStyle w:val="FootnoteReference"/>'
        f'<w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        f'<w:sz w:val="20"/><w:szCs w:val="20"/><w:vertAlign w:val="superscript"/></w:rPr><w:footnoteRef/></w:r>'
        f'<w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>'
        f'<w:sz w:val="20"/><w:szCs w:val="20"/></w:rPr><w:t xml:space="preserve"> </w:t></w:r>'
        + parse_inline_runs(fn_txt, font_size_half_pts=20)
    )
    fn_items.append(
        f'<w:footnote w:id="{fn_id}">'
        f'<w:p><w:pPr><w:pStyle w:val="FootnoteText"/><w:spacing w:before="0" w:after="40" w:line="240" w:lineRule="auto"/><w:ind w:firstLine="720"/><w:jc w:val="both"/></w:pPr>{fn_runs}</w:p>'
        f'</w:footnote>'
    )

footnotes_xml = f'''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:footnotes xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main"
             xmlns:r="http://schemas.openxmlformats.org/officeDocument/2006/relationships">
  {"".join(fn_items)}
</w:footnotes>'''

footer_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:ftr xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:p>
    <w:pPr><w:jc w:val="center"/></w:pPr>
    <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:fldChar w:fldCharType="begin"/></w:r>
    <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:instrText xml:space="preserve"> PAGE </w:instrText></w:r>
    <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:fldChar w:fldCharType="separate"/></w:r>
    <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:t>1</w:t></w:r>
    <w:r><w:rPr><w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/><w:sz w:val="24"/><w:szCs w:val="24"/></w:rPr><w:fldChar w:fldCharType="end"/></w:r>
  </w:p>
</w:ftr>'''

styles_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:styles xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:docDefaults>
    <w:rPrDefault>
      <w:rPr>
        <w:rFonts w:ascii="Times New Roman" w:hAnsi="Times New Roman" w:cs="Times New Roman"/>
        <w:sz w:val="24"/>
        <w:szCs w:val="24"/>
        <w:lang w:val="id-ID" w:eastAsia="en-US" w:bidi="ar-SA"/>
      </w:rPr>
    </w:rPrDefault>
    <w:pPrDefault>
      <w:pPr>
        <w:spacing w:after="120" w:line="360" w:lineRule="auto"/>
        <w:jc w:val="both"/>
      </w:pPr>
    </w:pPrDefault>
  </w:docDefaults>
  <w:style w:type="paragraph" w:default="1" w:styleId="Normal">
    <w:name w:val="Normal"/>
    <w:qFormat/>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading1">
    <w:name w:val="heading 1"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:qFormat/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="240" w:after="140" w:line="360" w:lineRule="auto"/>
      <w:outlineLvl w:val="0"/>
    </w:pPr>
    <w:rPr>
      <w:b/><w:bCs/>
      <w:sz w:val="24"/><w:szCs w:val="24"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading2">
    <w:name w:val="heading 2"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:qFormat/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="180" w:after="80" w:line="360" w:lineRule="auto"/>
      <w:ind w:left="360"/>
      <w:outlineLvl w:val="1"/>
    </w:pPr>
    <w:rPr>
      <w:b/><w:bCs/>
      <w:sz w:val="24"/><w:szCs w:val="24"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="Heading3">
    <w:name w:val="heading 3"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:qFormat/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="140" w:after="60" w:line="360" w:lineRule="auto"/>
      <w:ind w:left="540"/>
      <w:outlineLvl w:val="2"/>
    </w:pPr>
    <w:rPr>
      <w:b/><w:bCs/>
      <w:sz w:val="24"/><w:szCs w:val="24"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TOCHeading">
    <w:name w:val="TOC Heading"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:keepNext/>
      <w:spacing w:before="0" w:after="240" w:line="360" w:lineRule="auto"/>
      <w:jc w:val="center"/>
    </w:pPr>
    <w:rPr>
      <w:b/><w:bCs/>
      <w:sz w:val="24"/><w:szCs w:val="24"/>
    </w:rPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TOC1">
    <w:name w:val="toc 1"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="6340"/></w:tabs>
      <w:spacing w:before="0" w:after="60" w:line="300" w:lineRule="auto"/>
    </w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TOC2">
    <w:name w:val="toc 2"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="6340"/></w:tabs>
      <w:spacing w:before="0" w:after="60" w:line="300" w:lineRule="auto"/>
      <w:ind w:left="360"/>
    </w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="TOC3">
    <w:name w:val="toc 3"/>
    <w:basedOn w:val="Normal"/>
    <w:next w:val="Normal"/>
    <w:pPr>
      <w:tabs><w:tab w:val="right" w:leader="dot" w:pos="6340"/></w:tabs>
      <w:spacing w:before="0" w:after="60" w:line="300" w:lineRule="auto"/>
      <w:ind w:left="720"/>
    </w:pPr>
  </w:style>
  <w:style w:type="paragraph" w:styleId="FootnoteText">
    <w:name w:val="footnote text"/>
    <w:basedOn w:val="Normal"/>
    <w:pPr>
      <w:spacing w:before="0" w:after="40" w:line="240" w:lineRule="auto"/>
      <w:ind w:firstLine="720"/>
      <w:jc w:val="both"/>
    </w:pPr>
    <w:rPr>
      <w:sz w:val="20"/><w:szCs w:val="20"/>
    </w:rPr>
  </w:style>
  <w:style w:type="character" w:styleId="FootnoteReference">
    <w:name w:val="footnote reference"/>
    <w:rPr>
      <w:vertAlign w:val="superscript"/>
    </w:rPr>
  </w:style>
</w:styles>'''

settings_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<w:settings xmlns:w="http://schemas.openxmlformats.org/wordprocessingml/2006/main">
  <w:updateFields w:val="true"/>
  <w:footnotePr>
    <w:footnote w:id="-1"/>
    <w:footnote w:id="0"/>
  </w:footnotePr>
</w:settings>'''

content_types_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Types xmlns="http://schemas.openxmlformats.org/package/2006/content-types">
  <Default Extension="rels" ContentType="application/vnd.openxmlformats-package.relationships+xml"/>
  <Default Extension="xml" ContentType="application/xml"/>
  <Default Extension="jpg" ContentType="image/jpeg"/>
  <Default Extension="png" ContentType="image/png"/>
  <Override PartName="/word/document.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.document.main+xml"/>
  <Override PartName="/word/styles.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.styles+xml"/>
  <Override PartName="/word/settings.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.settings+xml"/>
  <Override PartName="/word/footnotes.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footnotes+xml"/>
  <Override PartName="/word/footer1.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
  <Override PartName="/word/footer2.xml" ContentType="application/vnd.openxmlformats-officedocument.wordprocessingml.footer+xml"/>
</Types>'''

root_rels_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rId1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/officeDocument" Target="word/document.xml"/>
</Relationships>'''

doc_rels_xml = '''<?xml version="1.0" encoding="UTF-8" standalone="yes"?>
<Relationships xmlns="http://schemas.openxmlformats.org/package/2006/relationships">
  <Relationship Id="rIdStyles" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/styles" Target="styles.xml"/>
  <Relationship Id="rIdSettings" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/settings" Target="settings.xml"/>
  <Relationship Id="rIdFootnotes" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footnotes" Target="footnotes.xml"/>
  <Relationship Id="rIdFooter1" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer1.xml"/>
  <Relationship Id="rIdFooter2" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/footer" Target="footer2.xml"/>
  <Relationship Id="rIdLogo" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/uin_logo.jpg"/>
  <Relationship Id="rIdObs" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/observasi_awal_shorts.png"/>
  <Relationship Id="rIdToulmin" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/skema_toulmin.png"/>
  <Relationship Id="rIdDiagram" Type="http://schemas.openxmlformats.org/officeDocument/2006/relationships/image" Target="media/kerangka_pemikiran_baru.png"/>
</Relationships>'''

with zipfile.ZipFile(OUT_DOCX, "w", zipfile.ZIP_DEFLATED) as zf:
    zf.writestr("[Content_Types].xml", content_types_xml)
    zf.writestr("_rels/.rels", root_rels_xml)
    zf.writestr("word/document.xml", document_xml)
    zf.writestr("word/styles.xml", styles_xml)
    zf.writestr("word/settings.xml", settings_xml)
    zf.writestr("word/footnotes.xml", footnotes_xml)
    zf.writestr("word/footer1.xml", footer_xml)
    zf.writestr("word/footer2.xml", footer_xml)
    # CRITICAL FIX: OpenXML requires word/_rels/document.xml.rels (NOT document.rels)
    zf.writestr("word/_rels/document.xml.rels", doc_rels_xml)
    zf.write(LOGO_PATH, "word/media/uin_logo.jpg")
    zf.write(OBS_PATH, "word/media/observasi_awal_shorts.png")
    zf.write(TOULMIN_PATH, "word/media/skema_toulmin.png")
    zf.write(DIAGRAM_PATH, "word/media/kerangka_pemikiran_baru.png")

print("SUCCESSFULLY BUILT DOCX:", OUT_DOCX)
print("Total Footnotes Embedded:", len(footnotes_dict))
print("Total TOC Items:", len(toc_items), "| Tables:", len(table_toc_items), "| Figures:", len(figure_toc_items))
print("File Size (bytes):", os.path.getsize(OUT_DOCX))
