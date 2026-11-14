# 22 — Log Sesi 14 November 2026 (13.22–13.55 WIB): Baca Penuh, Cek Alat, dan Dua Perbaikan

Lanjutan dari `20` dan `21`. Arahan Dito sesi ini dicatat di `16` Bagian I. Tidak ada bahan baru dari Dito sejak 13 Nov 11.42 (tidak ada foto buku; `assets/bukti/` belum ada).

## 1. Keadaan naskah

`04`: **59 catatan kaki, 44 pustaka (33 terbit 2021–2026 = 75%), 5 tabel, 3 gambar, 15 penanda `[PERLU VERIFIKASI]`**, tidak ada kalimat di atas 25 kata. Docx: B5, margin 4/3/3/3, 41 halaman (LibreOffice), daftar isi tidak bergeser. Versi sebelum perubahan sesi ini: `arsip_proposal_lama/04_NASKAH_versi_14Nov_sebelum_log22.md`. Tidak ada berkas yang dihapus.

## 2. Status alat (dicek, bukan ditebak)

| Alat | Hasil |
|---|---|
| Consensus | 13.32 tidak tersambung; 13.46 tersambung setelah Dito menyambungkannya (alatnya terlihat di sesi; belum dipakai mencari pada sesi ini) |
| Mendeley | Tidak tersambung; tidak ditemukan di direktori konektor. Pakai `Referensi_Sempro_Mendeley.ris` |
| `uinjkt-repo-fetcher` | Tidak terlihat; Claude Desktop melaporkan tidak ada MCP lokal yang berjalan (sama dengan `12` Bagian 1) |
| Claude in Chrome | Ekstensi tidak terhubung |
| Browser bawaan Claude Desktop | Jalan. Membuka `repository.uinjkt.ac.id`; lima handle dicek: 83193, 93402, 75104, 74860, 88990, semua judul cocok. Abstrak 93402 (Al-Farobi) cocok dengan naskah: 21 skripsi, *claim* dan *data* dominan, *warrant* dan *qualifier* lebih jarang |
| Terminal di laptop | Tidak ada. Skrip dan build docx dijalankan di ruang kerja agen, lalu hasilnya disalin ke folder |
| Build docx | `tools/perbarui_daftar_isi.py` di ruang kerja agen menghasilkan `document.xml` dan `footnotes.xml` yang identik dengan docx di folder sebelum naskah diubah. Artinya lingkungan build sama dengan sesi `20` |

Arahan Dito 13.46: repositori UIN Jakarta diakses lewat Claude Desktop.

## 3. Yang dibaca

- **Penuh:** `00`–`21`, `DRAF3`, `CATATAN_BELAJAR…`, transkrip lima video, katalog komentar dan kutipan podcast, buku pedoman Bab I–VI (prakata dan daftar isi tidak), skill `uinjkt-fdikom-kpi-style`, `humanizer-id`, `humanizer-id-jurnal`, `unslop`, `unslop-academic-writing`, dua diagram, tiga gambar panduan.
- **Belum penuh:** empat berkas `riset_toulmin/`, teks lengkap Toulmin, enam skripsi sampel, PDF rujukan, arsip, draf di `Claude outputs`, `.ris`, isi skrip `tools/`; skill `academic-paper`, `academic-pipeline`, `deep-research`, `sr-screener`, `humanize-academic-writing`, `scientific-schematics`, `scientific-visualization` (deskripsi saja); `academic-paper-reviewer` (sepertiga awal). Folder ini 623 berkas (38 MB) dan tidak muat dibaca habis dalam satu sesi.

## 4. Tiga temuan dan hasil cek ulang (arahan Dito: cek dulu, baru ubah)

| No | Temuan | Dicek ke | Hasil |
|---|---|---|---|
| 1 | G butir 5 menulis "21 skripsi" | `04` baris 148; pedoman Bab IV D.6, hlm. 41: bilangan satu atau dua angka dalam teks ditulis dengan huruf | Benar. Pemindaian seluruh badan teks hanya menemukan satu tempat ini (tanggal, persen, desimal, nomor tabel, dan ayat dikecualikan butir D.7) |
| 2 | Skill `uinjkt-fdikom-kpi-style` Bagian 4 butir 1 dan 3 memuat aturan lama | Skill baris 131 dan 133; `16` D.3; `10` Bagian 5; pedoman hlm. 42 dan 59–60 | Benar. Tambahan: rujukan "hlm. 41" di skill juga keliru; aturan nomor catatan kaki per bab ada di hlm. 42 |
| 3 | Catatan `15` Bagian 8 menyimpulkan sitasi dosen FDIKOM "dianjurkan, tidak diwajibkan" | Pedoman hlm. 13 ("Mahasiwa diwajibkan mencari terlebih dahulu karya akademik atau penelitian dosen … dan di sitasi") dan hlm. 31 ("Diwajibkan mahasiswa mengutip dan mensitasi karya akademik dosen …"); hlm. 15 memang "dianjurkan" untuk butir Daftar Pustaka | Benar untuk `15`. `16` B.5 mengutip kalimat hlm. 15 dengan tepat, tetapi belum menyebut dua kalimat "diwajibkan". Naskah sudah memenuhinya (Arbi, Jumroni, Nasution dan Musyarrofah, Saputra) |

## 5. Perubahan (ACC Dito 13.46)

| No | Berkas | Sebelum | Sesudah |
|---|---|---|---|
| 1 | `04` G butir 5 | "…pada bagian pembahasan 21 skripsi berbahasa Inggris." | "…pada bagian pembahasan dua puluh satu skripsi berbahasa Inggris." |
| 2 | Skill, Bagian 4 butir 1 | Kalimat naratif "maksimal 15 kata" | Paragraf 3–5 kalimat; kalimat umumnya 10–20 kata, tidak lebih dari 25; pengecualian lama (kalimat judul, terjemahan ayat, judul karya) tetap; diberi catatan tanggal dan rujukan ke `16` D.3 |
| 3 | Skill, Bagian 4 butir 3 | "Chicago 17th Full Note … (Pedoman FDIKOM 2024 hlm. 41)" | Catatan kaki penuh gaya Chicago adalah praktik skripsi KPI, bukan bunyi pedoman; pedoman menyebut APA dan MLA (hlm. 42) dan meminta konsistensi (hlm. 59–60); konfirmasi ke dosen; nomor catatan kaki per bab (hlm. 42) |
| 4 | `16` | – | Bagian I (arahan 14 Nov) dan satu catatan bertanggal di B.5 tentang kata "diwajibkan". Teks lama tidak diubah |

Tabel 1.2 tetap menulis "21 skripsi" karena aturan pedoman menyebut bilangan "dalam teks". Catatan `15` tidak diubah (riwayat).

**Bukti tidak ada yang lain berubah:** `diff` `04` hanya baris 148. `diff` skill hanya baris 131 dan 133. Teks `document.xml` docx berbeda di satu kalimat itu saja; `footnotes.xml` identik; `tools/toc_pages.json` tidak berubah. Kalimat yang diubah 22 kata.

**Pemeriksaan skill:** `slop_check.py` 0,0. `audit.py --preset akademik` 41 temuan, sama dengan sebelum perubahan; semuanya di judul karya orang, terjemahan ayat, URL, angka tabel, atau kalimat tujuan yang memang diawali verba.

## 6. Berkas yang berubah

`04_NASKAH_PROPOSAL_BARU.md` · `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx` · `.agents/skills/uinjkt-fdikom-kpi-style/SKILL.md` · `16` · `00` · baru: `22` (berkas ini), `arsip_proposal_lama/04_NASKAH_versi_14Nov_sebelum_log22.md`, `arsip_proposal_lama/SKILL_uinjkt-fdikom-kpi-style_versi_sebelum_14Nov.md`.

## 7. Yang belum dan menunggu

- 15 penanda butuh foto buku (`21` Bagian B). Docx belum siap cetak selama penanda masih ada (`16` C.4).
- Tangkapan layar jumlah *subscriber* ke `assets/bukti/`.
- Dito menonton V1: cocokkan Tabel 1.4 dan pilih B2 (00:13 atau 01:54).
- Tanya Pak Fanshoby: "Sanggahan" atau "Pengecualian"; triangulasi teori; dasar jeda dua minggu; ejaan nama di sampul; tafsir aturan 70%; gaya sitasi; aturan slide Sempro (pedoman hanya mengatur sidang skripsi: PPT maksimal 10 halaman, presentasi 7–10 menit, hlm. 76 dan 78).
- Belum disentuh: slide PPT Sempro dan simulasi tanya-jawab.
