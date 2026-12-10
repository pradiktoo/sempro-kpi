# 41 — LOG SESI 10 DESEMBER 2026 — REVISI HURUF ARAB, IDEALITA–REALITA, IDENTIFIKASI MASALAH, DAN AUDIT PENUH

**Agen:** Antigravity (cabang `kerja/antigravity`).
**Dasar pekerjaan:** Masukan bimbingan Pak Muhammad Fanshoby, M.Sos. (naskah dinilai sudah bagus; catatan perbaikan pada kejelasan idealita–realita di Latar Belakang Masalah dan kesalahan huruf Arab) serta pendalaman kritis Dito atas 4 butir Identifikasi Masalah Penelitian (8–10 Desember 2026). Dito menyetujui eksekusi revisi pada 10 Desember 2026, 13.07 WIB.

---

## 1. Cadangan Sebelum Perubahan
Tiga berkas dicadangkan ke `arsip_proposal_lama\` tanpa menghapus apa pun:
- `arsip_proposal_lama\04_NASKAH_PROPOSAL_BARU_sebelum_log41.md`
- `arsip_proposal_lama\build_docx_sebelum_log41.py`
- `arsip_proposal_lama\Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru_sebelum_log41.docx`

---

## 2. Perbandingan Sebelum–Sesudah pada `04_NASKAH_PROPOSAL_BARU.md` dan `tools/build_docx.py`

| No | Bagian | Sebelum (Log 40) | Sesudah (Log 41) | Alasan |
| :-: | :--- | :--- | :--- | :--- |
| 1 | A — QS. An-Nahl [16]: 125 & QS. Al-Ahzab [33]: 70 | Sandi LPMQ (`اِلٰى`, `اَحْسَنُۗ`, `اِنَّ`, `اَعْلَمُ`, `سَبِيْلِهٖ`, `يٰٓاَيُّهَا`, `اٰمَنُوا`, `سَدِيْدًاۙ`) dicetak dengan `Traditional Arabic` tanpa `<w:bidi/>` / `<w:rtl/>` → semua hamzah *qatha'* hilang, `يٰٓاَيُّهَا` dan `اٰمَنُوا` bertumpuk rusak, tanda waqaf menindih harakat. | Teks Arab bersih standar (`اُدْعُ إِلَى سَبِيلِ رَبِّكَ... أَحْسَنُ إِنَّ رَبَّكَ هُوَ أَعْلَمُ...` dan `يَا أَيُّهَا الَّذِينَ آمَنُوا اتَّقُوا اللَّهَ وَقُولُوا قَوْلًا سَدِيدًا`) + penambahan `<w:bidi/>`, `<w:rtl/>`, `<w:lang w:bidi="ar-SA"/>`, dan `align="start"` di `tools/build_docx.py`, serta penanganan font Arab untuk simbol `ﷺ` (`U+FDFA`) di Tabel 1.1 & Daftar Pustaka. | Menutup catatan kesalahan huruf Arab dari Pak Fanshoby; diverifikasi visual pada PNG hasil ekspor LibreOffice (`v2_p04.png`, `v2_p05.png`, `v2_p12.png`). |
| 2 | A — Idealita (*Das Sollen*) | Paragraf 5 berakhir pada definisi *qaulan baligha* tanpa kalimat penegasan idealita. | Ditambah 1 kalimat penutup blok idealita: *"Secara ideal, pesan dakwah menuntut dalil yang sahih, kejujuran terhadap batas fakta, serta susunan argumen yang runtut dan mudah dipahami."* | Mempertegas batas Idealita sesuai catatan Pak Fanshoby. |
| 3 | A — Transisi & Realita (*Das Sein*) | Paragraf 6–8 mengalir datar tanpa kontras eksplisit dengan idealita; contoh cocokologi hanya 1 (klaim emas dari *podcast* YNTV). | Ditambah jembatan kontras eksplisit (*"Namun, realitas dakwah di media sosial belum sepenuhnya sejalan dengan prinsip ideal tersebut."* dan *"Kesenjangan antara idealitas dan realitas itu makin tampak pada dakwah bertema sains."*), dilengkapi 2 rujukan mutakhir terverifikasi: **Todd Sherman / YouTube Official Blog (3 Okt 2024)** (`[^9]`, batas 3 menit *Shorts*) dan **Tim Cek Fakta Kompas.com (10 Mei 2022)** (`[^13]`, hoaks foto NASA bukti Bulan terbelah di *YouTube*). | Memperjelas benturan idealita–realita dengan bukti empiris nyata di Indonesia dan platform *YouTube Shorts*. |
| 4 | A — Netralitas & Prapengamatan | Memakai pronomina `beliau`/`ia` bergantian (terdeteksi `humanizer-id` `TBBX-001` & catatan bias `28_AUDIT` B2); paragraf penutup terlalu panjang (6 kalimat) dan belum menyebut urgensi membedah argumen di luar gelar akademis penutur. | Diseragamkan menjadi `penutur` (0 kemunculan `beliau`); komentar & gambaran V1 ditulis netral tanpa menyimpulkan hasil; paragraf penutup dipecah menjadi dua paragraf pendek (3 + 3 kalimat) dengan pembuka eksplisit bahwa tingginya penerimaan publik menjadikan susunan argumennya penting dibedah secara ilmiah, bukan dinilai dari gelar akademis penuturnya. | Menghilangkan bias prapenelitian dan mematuhi `humanizer-id` + aturan paragraf 3–5 kalimat (`16` D.3). |
| 5 | B — Identifikasi Masalah (Butir 1–4) | Butir 1–2 sangat singkat tanpa ikatan ke idealita; butir 3 abstrak (*"Format YouTube Shorts menuntut..."*); butir 4 klise (*"...belum dikaji secara ilmiah"*). | Keempat butir dipertajam (masing-masing 22–24 kata): (1) cocokologi menyimpang dari kejujuran pesan dakwah; (2) ketegangan bukti empiris vs dalil keimanan di kalangan penonton; (3) **siapa/apa yang menuntut** jelas: batas durasi maksimal tiga menit dan perilaku penonton yang mudah menggeser tayangan; (4) **kenapa perlu** jelas & netral: tingginya penerimaan publik belum diikuti pemetaan ilmiah atas cara argumen dan penyampaian lisannya menata bukti sains serta dalil syariat. | Menjawab langsung 4 pertanyaan kritis Dito dan menyambungkan B secara ketat ke Idealita–Realita pada A. |
| 6 | F.3 — Manfaat Praktis | *"gambaran cara menyusun argumen dakwah yang jujur terhadap batas pengetahuan"* (mengesankan hasil sudah disimpulkan). | *"gambaran pemetaan argumen dakwah bertema sains yang terstruktur dan proporsional"* (netral, tidak mendahului Bab IV). | Menutup catatan bias `28_AUDIT` B2. |
| 7 | J.1 & J.6 — Tanda koma | Dua kesalahan koma sebelum konjungsi intrakalimat `, sehingga` (terdeteksi `humanizer-id` `KJK-004`). | Koma dihapus (`sehingga` tanpa koma sebelumnya). | Kepatuhan kaidah EYD V / `humanizer-id`. |

**Yang tidak diubah:** Judul (15 kata), Fokus & Tabel 1.1, Rumusan Masalah Mayor & Minor, Tujuan, Kajian Terdahulu (12 kajian & Tabel 1.2), Landasan Teori (H.1), Kajian Konseptual (H.2), Kerangka Pemikiran & Bagan 1.1, Pernyataan Penelitian, Tabel 1.3, Tabel 1.4 (terkunci), dan seluruh isi Metodologi inti.

---

## 3. Pergeseran Nomor Catatan Kaki & Angka Naskah Terkini
- **Catatan kaki:** `61` → **`63`** (berurutan 1–63, 0 celah, 0 duplikat). Tambahan `[^9]` (Sherman, *YouTube Official Blog*, 2024) dan `[^13]` (Tim Cek Fakta *Kompas.com*, 2022). Nomor lama `9–11` bergeser ke `10–12`; nomor lama `12–61` bergeser ke `14–63`.
- **Daftar Pustaka:** `47` → **`49`** entri (urutan alfabetis terverifikasi; `38/49` = **77,6%** terbit 2022–2026 atau `39/49` = **79,6%** bila situs Qur'an Kemenag dihitung; tetap 8 buku teks).
- **Penanda `[PERLU VERIFIKASI]` tersisa:** tetap **8** pada 4 buku fisik yang sama — catatan kaki **`1, 38, 39, 41, 44, 45, 49`** dan pustaka no. **`35`** (Schuetz).
- **Berkas `.docx` resmi:** `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx` dibangun ulang — **44 halaman B5** (3 halaman awal + 41 halaman isi), margin 4-3-3-3 cm, **63 catatan kaki Word asli**, `tools/toc_pages.json` diperbarui untuk 37 subjudul.

---

## 4. Hasil Audit Seluruh Skill & Verifikasi Visual
1. **`unslop-academic-writing` (`slop_check.py`):** **`Slop index 0.0 (clean)`** (6.371 kata, 373 kalimat, `em_dashes=0.0`, `transition_start_share=0.0`).
2. **`humanizer-id` (`audit.py --preset akademik`):** **0 kesalahan prosa asli** (48 pemicu yang tampil seluruhnya *false positive* pada judul Inggris/skripsi, terjemahan ayat, kode `V2/C2/D2`, dan regex lintas kalimat).
3. **`uinjkt-fdikom-kpi-style` & `16` D.3:** **0 kalimat naratif > 25 kata** pada A & B (di luar pengecualian ayat/judul); semua paragraf baru 3–5 kalimat; alur 5 blok Latar Belakang KPI terpenuhi dengan batas Idealita–Realita eksplisit.
4. **`tools/cek_tabel_1_4.py`:** **`HASIL: LULUS, nol temuan`**.
5. **Audit Visual PNG (LibreOffice → PDF → PyMuPDF 150 DPI):** Halaman 4 (QS. An-Nahl: 125), Halaman 5 (QS. Al-Ahzab: 70), Halaman 7 (Realita cocokologi), Halaman 11 (Identifikasi Masalah 1–4), dan Halaman 12 (Tabel 1.1 termasuk simbol `ﷺ`) diverifikasi langsung — seluruh huruf Arab, hamzah, *maddah*, harakat, dan perataan kanan RTL tampil bersih tanpa tumpang tindih maupun kotak rusak.

---

## 5. Penyelarasan Berkas Pendukung
- `21_DAFTAR_59_CATATAN_KAKI_DAN_TAUTAN_UNDUH.md` (dan PDF-nya bila tersedia `reportlab`) diselaraskan ke 63 catatan kaki.
- `BELAJAR_SEMPRO\isi\*.md` diselaraskan (teks Arab di `02_idealita.md`, realita di `03_realita.md`, Identifikasi Masalah & Manfaat di `04_masalah.md`, peta rujukan di `13_rujukan.md`, terbuka di `14_terbuka.md`, serta pergeseran nomor catatan kaki di 12 berkas), lalu `RUANG_BELAJAR_SEMPRO.html` dan `CETAK_BELAJAR_SEMPRO.html` dibangun ulang.
- `00_MULAI_DI_AGEN_BARU.md` dan `16_ARAHAN_DITO_WAJIB_DIBACA.md` (Bagian M) diperbarui.
- Catatan penting: berkas sementara `Proposal_Skripsi_Bimbingan_Siap_Cetak_B5_02Des2026.docx` adalah salinan khusus bimbingan 2 Desember (tidak diubah dan tidak dipakai sebagai naskah final).
