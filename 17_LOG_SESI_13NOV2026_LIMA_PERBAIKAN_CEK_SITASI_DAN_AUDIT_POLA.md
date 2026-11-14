# 17 — Log Sesi 13 November 2026 (00.41–01.45 WIB): Lima Perbaikan, Cek Sitasi, dan Audit Pola Protes Dito

Lanjutan dari `15`. Arahan Dito yang berlaku ada di `16` (Bagian H ditambah pada sesi ini).

Keadaan naskah `04` sesudah sesi ini: **59 catatan kaki, 45 pustaka (33 terbit 2021–2026 = 73,3%), 5 tabel, 3 gambar, 40 halaman B5 (hitungan LibreOffice), 25 penanda `[PERLU VERIFIKASI]`**. Versi sebelum sesi ini disimpan di `arsip_proposal_lama/04_NASKAH_versi_13Nov_0034_sebelum_log17.md`. Tidak ada berkas yang dihapus.

## 1. Status alat (dicek, bukan ditebak)

| Alat | Hasil |
|---|---|
| Folder `SEMPRO YUK` | Bisa dibaca dan ditulis setelah Dito memberi izin di sesi ini |
| Consensus | Jalan (menemukan Pappas 2024 dan Băiaș 2025) |
| Browser bawaan Claude Desktop | Membuka `repository.uinjkt.ac.id`, `quran.kemenag.go.id`, `api.crossref.org`, `doi.org`, `digilib.uin-suka.ac.id`, `ittishal.org`, laman jurnal ISS. Server `sc.upt.ro` dan `dspace.upt.ro` ditolak, jadi PDF Băiaș dibaca lewat alat pengambil web |
| Skrip build | `tools/perbarui_daftar_isi.py` dijalankan di ruang kerja agen (LibreOffice + pdftotext tersedia), bukan di laptop |

## 2. Bahan baru yang dicari tetapi tidak ada

- `assets/bukti/` **tidak ada**. Tangkapan layar *subscriber* belum tersimpan, walau `16` butir E.4 lama menulis seolah sudah ada.
- Tidak ada foto ensiklopedia dan tidak ada foto halaman buku di `referensi_fulltext/`, `assets/`, `Claude outputs/`, `riset_toulmin/`, maupun `arsip_proposal_lama/`.

## 3. Lima perbaikan yang diterapkan (arahan Dito 01.20: "langsung eksekusi", tanpa mengubah yang lain)

| No | Letak | Sebelum | Sesudah | Alasan |
|---|---|---|---|---|
| 1a | A. Latar Belakang | "Padahal, pedoman fakultas mengamanatkan agar skripsi mengintegrasikan keilmuan, keislaman, dan keindonesiaan." + catatan kaki | dihapus | Tidak ada di 6 skripsi KPI sampel; melanggar `16` D.2; tidak nyambung dengan kalimat sebelumnya |
| 1b | I. Pernyataan Penelitian | "Penelitian kualitatif tidak memakai hipotesis, melainkan pernyataan penelitian." + catatan kaki | dihapus | Pola yang sama: membenarkan bentuk dengan pedoman |
| 1c | J.9 | "Sesuai pedoman fakultas, skripsi kualitatif disusun dalam enam bab." | "Skripsi ini akan disusun dalam enam bab." | Idem. Catatan kaki ke pedoman hlm. 28 tetap, kini ditulis lengkap karena menjadi rujukan pertama |
| 2 | G, paragraf penutup | "Di repositori UIN Jakarta, model ini sudah dipakai mahasiswa FITK, tetapi belum oleh mahasiswa FDIKOM." + catatan kaki; "…model ini juga belum…" | dihapus; "…model ini belum…" | Tidak ada skripsi sampel yang membandingkan fakultas. Data 17 karya FITK disimpan untuk jawaban lisan |
| 3 | H.1.a | "…memakai model Toulmin sebagai pisau analisis untuk argumen sebagai produk. Unit analisisnya adalah satuan argumen dalam monolog singkat, bukan proses perdebatan atau efeknya pada penonton." | "Oleh karena itu, model Toulmin dalam penelitian ini dipakai untuk memetakan susunan argumen dalam monolog singkat." | Istilah "argumen sebagai produk" tanpa sumber; bagian "bukan…" mengulang Fokus Penelitian dan bernada membela diri. Efek samping yang baik: tidak ada lagi dua "unit analisis" yang berbeda (H.1.a dan J.2) |
| 4 | H.1.a | "Pembedaan ini penting bagi penelitian peneliti, sebab dakwah sains-Islam memakai dua jenis dukungan sekaligus. Dukungan pertama berasal dari… Dukungan kedua berasal dari…" | "Dalam dakwah sains-Islam, dukungan itu berasal dari dua bidang, yaitu sains dan syariat. Dukungan pertama berupa hukum alam dan hasil riset. Dukungan kedua berupa Al-Qur'an, hadis, dan *maqasid syariah*." | Frasa "penelitian peneliti" janggal |
| 5 | J.8 dan pustaka | "Wahidin Saputra juga memakai triangulasi sumber dan teori ketika menganalisis video ceramah di *YouTube*." + catatan kaki; DOI Saputra | kalimat dihapus; DOI diganti `https://journal.uinjkt.ac.id/interaksi/article/view/49090` | Kalimat itu hanya pembenaran. DOI `10.15408/interaksi.v5i2.49090` tertulis di laman jurnal tetapi belum terdaftar (doi.org: "DOI Not Found"; Crossref: tidak ada) |

Akibat teknis: empat catatan kaki hilang (lama: 13, 34, 55, 62), sisanya dinomori ulang berurutan 1–59. Pembuktian "tidak ada yang lain berubah": `diff` naskah lama dan baru dengan nomor catatan kaki dinetralkan hanya menghasilkan 7 baris badan teks, 4 baris catatan kaki terhapus, 1 catatan kaki dilengkapi, dan 1 baris pustaka (Saputra).

Pemeriksaan skill: `humanizer-id/scripts/audit.py --preset akademik` 20 → 19 temuan (tidak ada temuan baru dari perbaikan; sisanya positif palsu atau temuan lama di Bagian 6); `unslop-academic-writing/scripts/slop_check.py` indeks 0,0; kalimat pada paragraf yang diubah 5–21 kata.

## 4. Tujuh penanda yang BISA ditutup tetapi BELUM diterapkan (menunggu ACC Dito)

| Entri | Data yang sudah dibaca | Sumber |
|---|---|---|
| Pappas 2024 | *Communication Teacher* 38, no. 2 (2024): 105–110, DOI 10.1080/17404622.2023.2300702 | Crossref |
| Marwantika, Akbarani, Dauda 2026 | *Interdisciplinary Social Studies* 5, no. 2 (2026): 721–739, DOI 10.55324/iss.v5i2.1053; abstrak mendukung kalimat naskah | Crossref + laman jurnal |
| Băiaș 2025 | Vol. 24, Issue 1 (2025): 17–26; kritik atas model di hlm. 23–25 | PDF situs jurnal, dibaca lewat alat pengambil web dua kali (bukan per halaman) |
| QS. An-Nahl 125 | Redaksi Kemenag sekarang: "Serulah (manusia) ke jalan Tuhanmu dengan hikmah dan pengajaran yang baik serta debatlah mereka dengan cara yang lebih baik. Sesungguhnya Tuhanmu Dialah yang paling tahu siapa yang tersesat dari jalan-Nya dan Dia (pula) yang paling tahu siapa yang mendapat petunjuk." Naskah masih memakai redaksi lama | quran.kemenag.go.id |
| QS. Al-Ahzab 70 | Sudah cocok kata per kata | quran.kemenag.go.id |

Catatan: situs Kemenag tidak mencantumkan "edisi 2019". Dito perlu memilih: catatan kaki merujuk situs, atau tetap "2019" setelah mencocokkan mushaf cetak.

## 5. Hasil cek semua sitasi (belum diubah di naskah kecuali Saputra)

Cocok dengan Crossref: Aida & Putri; Harianto; Hatta; Prayogi & Yulianto; Rosfiani dkk.; Susanto dkk.; Demirel Ucan & Henderson; Nasution & Musyarrofah (DOI hidup). Tautan hidup dan judul cocok: lima handle repositori UIN Jakarta (93402, 83193, 74860, 88990, 75104), dua eprint UIN Sunan Kalijaga (70059, 60117), Ittishal artikel 103.

Yang bermasalah:

| Entri | Di naskah | Menurut Crossref | Tingkat |
|---|---|---|---|
| **Sharma** | *BPCQ* 85, no. 3 (2022): 293–315 | **86, no. 2: 146–166**, terbit daring 14 Nov 2022, DOI 10.1177/23294906221133066 | Salah; harus dibetulkan |
| Khoiri | "Khoiri dkk." | Hanya dua penulis: Shohib Khoiri dan Akhmad Sulthoni; mulai hlm. 26; DOI 10.58438/alkarima.v8i1.195 | "dkk." keliru bila memang dua penulis; cek PDF |
| Guilfoyle dkk. | 41, no. 2 (**2021**) ; "J. Hillier, N. Fancourt" | Vol. 41 no. 2 hlm. 759–776; terbit daring 2021 (nomor cetaknya kemungkinan 2023); nama: Judith Hillier, Nigel Fancourt | Cek tahun nomor cetak; nama depan ditulis lengkap agar seragam |
| Uswatusolihah | "Uswatusolihah" | "Uswatussolihah" | Cek ejaan di PDF |
| Saputra | DOI | DOI belum aktif | Sudah diganti URL jurnal |

Belum dicek ulang di sesi ini: DataReportal (situsnya tidak terjangkau alat; angka sudah dicek pada audit `13`), tautan YouTube.

## 6. Audit pola (yang berpotensi dipertanyakan Dito atau penguji) — BELUM diubah

Pola protes Dito yang dipakai sebagai saringan: (a) kalimat yang membenarkan diri atau membawa otoritas; (b) klaim yang tidak punya padanan di skripsi KPI; (c) istilah tanpa sumber; (d) frasa janggal; (e) angka atau prosedur tanpa dasar; (f) hal yang Dito sendiri belum bisa jelaskan.

**Prioritas tinggi**

1. **Gambar 1.2 dan Bagan 1.1 (berkas PNG) memuat isi yang tidak ada di naskah.** Bagan 1.1: "Model Toulmin lahir dari filsafat, diadopsi sarjana Speech Communication" (melanggar `16` D.2), "Audience Design", "kaidah ushul fiqh", "QS. An-Nisa': 63", "Das Sollen & Das Sein", serta "Nabi Muhammad??" (huruf ﷺ gagal tampil). Gambar 1.2: "Jaminan Penalaran", "Penjamin Warrant", "Kondisi Pengecualian" (naskah: Pembenaran, Dukungan, Sanggahan), "Demarkasi Proporsional…", "(Entri Ensiklopedia… menyebutnya Reservation)", dan contoh modalitas "Sejauh bukti fosil yang ditemukan…" yang tidak ada di transkrip.
2. **Tabel 1.4 mencampur dua argumen** (C, D, W dari argumen "alasan populer lemah"; B, Q, R dari argumen "taat tidak menunggu sains"). Contoh R ("Bisa jadi dengan riset lebih lanjut…") lebih tepat dibaca sebagai penjelasan modalitas "belum" daripada kondisi pengecualian. Draf pengganti ada di laporan sesi; menunggu keputusan Dito.
3. **"Penelitian ini tidak meninggalkan retorika Aristoteles."** (H.1.b) — kalimat pembelaan, sejenis dengan yang dihapus.
4. **Istilah "Sanggahan" untuk *rebuttal*** padahal definisinya "kondisi pengecualian, bukan bantahan" (`16` E.3). Terjemahan keenam elemen tidak mengikuti satu sumber berbahasa Indonesia.
5. **Sharma** (lihat Bagian 5).

**Prioritas sedang**

6. "Kerangka tersebut belum merinci bagaimana sebuah klaim ditopang bukti…" (A) — klaim tentang retorika Aristoteles tanpa sumber.
7. "Entri itu memuat buku Toulmin dalam daftar bacaannya…" dan "sebutan 'model Toulmin' lahir di kalangan sarjana komunikasi" (H.1.a) — kalimat pembuktian di badan teks; bagian dari keputusan `16` E.1, jadi hanya ditandai.
8. Dasar dugaan *warrant* (I): G butir 5 menulis *warrant* "lebih jarang", bagian I menulis "paling jarang"; Guilfoyle dkk. baru dibaca abstraknya; konteks keduanya (skripsi bahasa Inggris, siswa sekolah) jauh dari dakwah.
9. J.8: pengodean ulang tidak punya sumber; "dua minggu" tidak punya dasar tertulis; triangulasi teori bisa ditanya ("dua teori dengan tugas berbeda, apa yang ditriangulasi?"); podcast hanya tersedia lima potongan kutipan.
10. Contoh modalitas "sejauh ini" dan "secara sains modern" (daftar elemen dan Tabel 1.3) tidak ditemukan di transkrip kelima video.
11. Kriteria "tayangan tertinggi pada segmen itu" (C) — pastikan benar lima teratas.
12. "Dakwah bertema sains berangkat dari keyakinan bahwa wahyu dan alam tidak bertentangan." (H.2.b) dan "Di Indonesia gejala ini populer disebut cocokologi." (A) — tanpa sumber.
13. Catatan kaki jurnal merujuk rentang seluruh artikel (Bigliardi 146–171, Rosfiani 175–185, dst.), bukan halaman kalimat yang dirujuk.
14. Miles dan Huberman dirujuk lewat Abdussamad (sumber kedua).

**Prioritas rendah**

15. "penelitian peneliti" masih ada satu di G butir 8.
16. Tayangan dipotong, bukan dibulatkan (5.548.106 ditulis 5,54 juta; seharusnya 5,55 atau "lebih dari 5,54").
17. "antara satu setengah hingga dua menit" → "antara … dan …" (temuan `audit.py`).
18. Judul V5 di Gambar 1.1 ("Tape Mengandung Alkohol") berbeda dengan Tabel 1.1 ("alkoho [sic]").

## 7. Tanggapan atas penilaian Gemini dan ChatGPT (dicek ke berkas, bukan dipakai sebagai juri)

| Klaim | Hasil cek | Sikap |
|---|---|---|
| Gemini: naskah "siap cetak" setelah 4 penanda pustaka | Penanda ada 25, bukan 4; ditambah temuan Bagian 5 dan 6 | Ditolak |
| Gemini: isi "Jakarta: Kencana, 2016" | Tebakan; tunggu foto halaman hak cipta | Ditolak (sama dengan `15`) |
| Gemini: tiga entri pustaka belum disebut namanya di badan teks | Ketiganya disitasi di catatan kaki; semua 45 entri punya catatan kaki | Bukan kesalahan pada sistem catatan kaki |
| Gemini: C dan Q/R di Tabel 1.4 berasal dari sub-argumen berbeda | Benar, sama dengan temuan sesi ini | Diterima; tetapi "kalimat pengaman" saja tidak cukup, tabelnya perlu dibetulkan |
| Gemini: *warrant* tak terucap "membuktikan" pernyataan penelitian | Melingkar: tabel itu rumusan peneliti; pada argumen utama V1 *warrant* justru diucapkan | Ditolak |
| Gemini: pujian atas kalimat Saputra di triangulasi | Artikel Saputra tidak merinci teorinya; kalimat sudah dihapus atas arahan Dito | Tidak dikembalikan |
| ChatGPT: contoh R lebih mirip modalitas | Sesuai definisi naskah sendiri | Diterima |
| ChatGPT: kriteria penarikan *warrant* tersirat | Naskah belum punya | Layak, satu kalimat; menunggu Dito |
| ChatGPT: pengodean ulang tanpa membuka hasil pertama | Naskah belum menyebut | Layak, satu frasa; menunggu Dito |
| ChatGPT: bedakan fungsi Toulmin dan retorika | Sudah dibedakan (RM 1–2 dan RM 3); justru memunculkan pertanyaan pada butir 9 Bagian 6 | Dicatat |

## 8. Berkas yang berubah

`04_NASKAH_PROPOSAL_BARU.md` · `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx` (40 hlm.) · `tools/toc_pages.json` · `arsip_proposal_lama/04_NASKAH_versi_13Nov_0034_sebelum_log17.md` (baru, cadangan) · `00` · `16` · `17` (berkas ini).

## 9. Menunggu keputusan Dito

1. ACC tujuh penanda di Bagian 4 dan bentuk catatan kaki ayat.
2. Betulkan Sharma, Khoiri, Guilfoyle, Uswatusolihah (Bagian 5).
3. Tabel 1.4: pakai draf satu argumen, atau Dito menonton V1 dulu.
4. Triangulasi sumber: dipertahankan; apakah agen perlu mengambil transkrip podcast utuh dan menandai menit yang relevan.
5. Gambar 1.2 dan Bagan 1.1: disederhanakan agar sama dengan naskah (perlu `tools/make_diagram.ps1` di laptop, atau digambar ulang oleh agen).
6. Butir-butir Bagian 6 yang mau dibetulkan.
7. Bahan dari Dito: foto ensiklopedia, foto halaman buku, tangkapan layar *subscriber* ke `assets/bukti/`.
