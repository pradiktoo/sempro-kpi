# 44 — LOG SESI 11 DESEMBER 2026 — AUDIT SELURUH SKILL DAN EMPAT PERBAIKAN KECIL

**Agen:** Claude (sesi chat, tanpa terminal; berkas ditulis lewat jembatan Claude Desktop). Ruang Git: `kerja/claude`, disimpan Dito dengan `SIMPAN_KE_GITHUB.bat` (nama AI: `claude`), sesuai `ATURAN_GIT_DAN_RUANG_KERJA_AI.md` Bagian 6.
**Dasar pekerjaan:** Arahan Dito (11 Desember 2026, 11.47 WIB): cek ulang folder, audit seluruh proposal dengan skill yang terdaftar, rapikan hal kecil di naskah, lalu laporkan apa yang perlu diubah dan apa yang diubah.
**Keadaan awal:** naskah `04` versi log `43` (11 Des 11.00), `16` dan `riset_toulmin\ensiklopedia_littlejohn_foss.md` versi 11.43.

---

## 1. Audit yang Dijalankan (atas `04` sebelum diubah)

| Alat / skill | Hasil |
| :--- | :--- |
| `tools/cek_tabel_1_4.py` (termasuk cek ke suara video V1) | **LULUS, nol temuan** |
| `unslop-academic-writing` (`slop_check.py`) | **Slop index 0.0 (clean)**; 6.327 kata, 375 kalimat, rerata 19,4 kata per kalimat |
| `humanizer-id` (`audit.py --preset akademik`) | 47 pemicu. Ditinjau satu per satu: 46 positif palsu (judul karya, nama diri dalam judul, terjemahan ayat "kamu", kode `V2/D2/C2`, Tujuan Khusus berpola daftar). **1 temuan nyata:** `TBBX-001` baris 152, pronomina "ia" taksa (Arkan atau Gus Iqdam). |
| `uinjkt-fdikom-kpi-style` + Pedoman FDIKOM 2024 | Komponen A–K lengkap; lima blok Latar Belakang dan kalimat judul penutup ada; tidak ada bilangan satu–dua angka yang ditulis dengan angka di prosa (pedoman h. 892); istilah asing tercetak miring. |
| Pencocokan mekanis | Rujukan `[^1]`–`[^63]` di badan teks berurutan tanpa celah; semua 49 pustaka dikutip di catatan kaki; urutan alfabetis pustaka benar; jumlah tayangan (15.703.879 → "melampaui 15,7 juta") dan pembulatan tiap video benar. |
| Cek sumber daring | DataReportal *Digital 2026: Indonesia* terbit 5 Nov 2025 oleh Simon Kemp; angka 151 juta dan 65,5 persen sesuai. Tahun "2025" di `[^8]` dan pustaka no. 22 **benar**. |
| `academic-paper-reviewer` (sudut pandang penguji) | Tidak ada kesalahan yang bisa ditunjuk di luar butir di Bagian 2. Hal yang bisa ditanya penguji dicatat di Bagian 4 dan tidak mengubah naskah (sesuai `16` H.15). |

---

## 2. Perbandingan Sebelum–Sesudah pada `04_NASKAH_PROPOSAL_BARU.md` (Tepat 4 Baris)

Cadangan: `arsip_proposal_lama\04_NASKAH_PROPOSAL_BARU_sebelum_log44.md` dan `arsip_proposal_lama\Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru_sebelum_log44.docx`.

| No | Lokasi | Sebelum | Sesudah | Alasan |
| :-: | :--- | :--- | :--- | :--- |
| 1 | G butir 6 (Arkan) | "…semiotika Saussure, **ia** menguraikan gaya bahasa, suara, dan gerak tubuh sang pendakwah." | "…semiotika Saussure, **Arkan** menguraikan…" | "Ia" bisa dibaca Arkan atau Gus Iqdam (`humanizer-id` `TBBX-001`; TBBBI h. 366). |
| 2 | G butir 8 (Hatta) | "**Kajian ini** paling dekat dengan penelitian ini…" | "**Kajian Hatta** paling dekat dengan penelitian ini…" | Dua kali "ini" dengan rujukan berbeda dalam satu kalimat. |
| 3 | H.1.b (Saputra) | "ceramah **KH.** Zainuddin MZ" | "ceramah **K.H.** Zainuddin MZ" | Singkatan gelar ditulis bertitik tiap huruf (KBBI: K.H.; pedoman h. 888). Judul artikel Saputra di pustaka no. 34 dan `[^46]` tetap "KH." sesuai judul terbitannya. |
| 4 | Catatan kaki `[^54]` (Khoiri & Sulthoni) | "…8, no. 1 (2024), abstrak." | "…8, no. 1 (2024): 26–43, abstrak." | Diseragamkan dengan `[^10]`, `[^50]`, `[^56]` dan dengan halaman di pustaka no. 23. |

**Yang tidak berubah:** seluruh isi lain A–K, nomor catatan kaki (tetap 1–63), Daftar Pustaka (49 entri), Tabel 1.1–1.5, Gambar 1.1–1.2, Bagan 1.1, dan 2 penanda `[PERLU VERIFIKASI]` (`[^45]`, `[^49]` Hendrikus).

---

## 3. Bangun Ulang `.docx` dan Audit Ulang

1. `python tools/build_docx.py` (dijalankan di ruang kerja Claude dengan salinan `tools\`, `assets\`, dan `04`). Sebelum naskah diubah, hasil bangunnya **identik** dengan docx di laptop (`document.xml`, `footnotes.xml`, `styles.xml` sama persis), jadi alur bangunnya sama. Hasil baru: 63 catatan kaki Word, 39 butir daftar isi, 5 tabel, 3 gambar.
2. Ekspor PDF lewat LibreOffice: **44 halaman** (sama). Teks hanya berbeda di halaman PDF 17, 24, dan 26 (lokasi keempat perbaikan); tidak ada halaman yang bergeser, sehingga `tools/toc_pages.json` tidak perlu diubah. Halaman ayat Arab (h. 1 isi) dicek visual: tampil kanan-ke-kiri dan bersih.
3. Audit ulang: `cek_tabel_1_4.py` **LULUS**; `slop_check.py` **0.0**; `humanizer-id` **46** pemicu (turun 1; semuanya positif palsu); penanda `[PERLU VERIFIKASI]` tetap 2 di naskah dan 2 di `footnotes.xml`.

---

## 4. Catatan untuk Dito (tidak mengubah naskah)

1. **"Ustadz/Ustadzah"** di G butir 1 dan 3 ditandai `humanizer-id` (baku: *ustaz*, *ustazah*). Dibiarkan karena mengikuti nama dan judul skripsi yang dirujuk; boleh diseragamkan bila Pak Fanshoby meminta.
2. **Kriteria "monolog argumentatif yang utuh"** di C belum diberi ukuran (masih menunggu keputusan Dito, `39` Bagian 7).
3. **Pengodean ulang hanya oleh peneliti sendiri.** Penguji bisa menanyakan pembanding kedua; jawabannya sudah ada: kode yang berbeda didiskusikan dengan dosen pembimbing (J.8).
4. **Bahan belajar:** `BELAJAR_SEMPRO\isi\07_retorika.md` baris 27 dan `13_rujukan.md` baris 48 masih menulis "KH. Zainuddin MZ". Tidak diubah karena hanya ejaan gelar; boleh diseragamkan saat halaman belajar dibangun ulang berikutnya.
5. **Pekerjaan terbuka tetap:** foto Hendrikus h. 14–16 dan 61–65; kolofon Munawwir dan Aristoteles bila sempat; cek docx di Microsoft Word; slide Sempro.

---

## 5. Berkas yang Ditulis Sesi Ini

- `04_NASKAH_PROPOSAL_BARU.md` (4 baris)
- `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx` (dibangun ulang)
- `arsip_proposal_lama\04_NASKAH_PROPOSAL_BARU_sebelum_log44.md` dan `arsip_proposal_lama\Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru_sebelum_log44.docx` (cadangan)
- `44_LOG_SESI_11DES2026_AUDIT_SKILL_DAN_EMPAT_PERBAIKAN_KECIL.md` (berkas ini)
- `00_MULAI_DI_AGEN_BARU.md` (status terkini dan baris tabel 44) dan `16_ARAHAN_DITO_WAJIB_DIBACA.md` (Bagian P)

Tidak ada berkas yang dihapus. Perubahan ini belum tercatat di Git sampai Dito menjalankan `SIMPAN_KE_GITHUB.bat` dengan nama AI `claude`.
