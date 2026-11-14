# 18 — Log Sesi 13 November 2026 (01.47–02.20 WIB): Tujuh Penanda, Sitasi, Tabel 1.4, Gambar, dan Podcast

Lanjutan langsung dari `17` (sesi yang sama). Arahan Dito 01.42: tutup tujuh penanda, catatan kaki ayat merujuk situs Kemenag, "yang lain-lainnya juga perbaiki", Tabel 1.4 dikerjakan agen dari transkrip, lalu "langsung jalan". Dito tidak mendampingi (pukul 02.00).

Keadaan naskah `04`: **59 catatan kaki, 45 pustaka (33 terbit 2021–2026 = 73,3%), 5 tabel, 3 gambar, 41 halaman B5 (LibreOffice), 18 penanda `[PERLU VERIFIKASI]`**. Versi sebelum putaran ini: `arsip_proposal_lama/04_NASKAH_versi_13Nov_0145_sebelum_log18.md`. Tidak ada berkas yang dihapus.

## 1. Perubahan pada naskah

| No | Letak | Perubahan | Dasar |
|---|---|---|---|
| 1 | A; catatan kaki 3 dan 6; pustaka | Terjemahan QS. An-Nahl 125 diganti redaksi Qur'an Kemenag; tanda waqaf Al-Ahzab 70 dilengkapi; rujukan menjadi *Qur'an Kemenag*, `quran.kemenag.go.id`, diakses 13 Nov 2026 | Dibaca langsung di situsnya; arahan Dito |
| 2 | Pappas | *Communication Teacher* 38, no. 2 (2024): 105–110 + DOI | Crossref |
| 3 | Marwantika | Tiga penulis ditulis lengkap; *Interdisciplinary Social Studies* 5, no. 2 (2026): 721–739 + DOI; catatan kaki diberi "abstrak" | Crossref + laman jurnal |
| 4 | Băiaș | 24, no. 1 (2025): 17–26 (pustaka); 23–25 (catatan kaki) | PDF situs jurnal lewat alat pengambil web, dua kali |
| 5 | Sharma | 85, no. 3 (2022): 293–315 → **86, no. 2 (2023): 146–166** + DOI | Crossref (`published-print` Juni 2023) |
| 6 | Khoiri | "dkk." → **Khoiri dan Sulthoni** (badan teks, catatan kaki, pustaka) + DOI; catatan kaki diberi "abstrak" | Laman jurnal Al Karima |
| 7 | Guilfoyle | Nama lengkap Judith Hillier dan Nigel Fancourt; tahun 2021 → **2023**; catatan kaki diberi "abstrak" | Crossref (`published-print` April 2023) |
| 8 | Uswatusolihah | → **Uswatussolihah** (4 tempat) | Laman jurnal Dakwah Risalah |
| 9 | H.1.b | "Penelitian ini tidak meninggalkan retorika Aristoteles." dihapus | Audit `17` butir 3 |
| 10 | H.1.a butir 5; Tabel 1.3 | Contoh modalitas diganti yang ada di transkrip: "belum", "tidak sepenuhnya" (V1), "menurut sains modern" (V2) | Audit `17` butir 10 |
| 11 | I | "…paling jarang muncul" → "…lebih jarang muncul daripada klaim dan buktinya" | Abstrak Al-Farobi dan abstrak Guilfoyle dkk. dibaca langsung |
| 12 | G butir 8; H.2.c | "penelitian peneliti" → "penelitian ini"; "antara … hingga" → "antara … dan" | Audit `17` butir 15 dan 17 |
| 13 | J.6 aturan | "tiga aturan" → "empat aturan"; ditambah: "*Warrant* yang tidak diucapkan dirumuskan peneliti hanya dari data dan klaim yang ada dalam transkrip, lalu ditandai sebagai tersirat." | Saran ChatGPT yang lolos cek |
| 14 | J.6 Tabel 1.4 | Ditulis ulang (Bagian 2) | Temuan `17` + masukan Gemini |
| 15 | J.8 | Triangulasi teori diperjelas: "membaca bagian video yang sama dengan dua kerangka. Model Toulmin menandai fungsi kalimatnya, sedangkan retorika mencatat penekanan lisan dan visualnya." | Agar benar-benar satu data dibaca dua kerangka; istilahnya dipertahankan (`16` E.6) |
| 16 | J.8 | Pengodean ulang "tanpa melihat hasil pertama" | Saran ChatGPT |

Catatan kaki tidak bertambah dan tidak berkurang. Pemeriksaan skill: `audit.py --preset akademik` 19 → 17 temuan; `slop_check.py` 0,0; tidak ada kalimat di atas 25 kata.

## 2. Tabel 1.4 yang baru

Judul: "Contoh Pengodean Dua Argumen pada Video V1". Kode diberi angka argumen.

| Kode | Isi | Waktu |
|---|---|---|
| C1 | "Jadi, apakah ada alasan ilmiah konkret…? Jawabannya belum ada." | 00:55 |
| D1 | "Karena teknologi modern bisa mensterilkan bakteri patogen, menghilangkan cacing pita." | 00:46 |
| W1 | Tidak diucapkan; rumusan peneliti | – |
| Q1 | Kata "belum", ditegaskan "Perlu digarisbawahi kata belum." | 01:00 |
| C2 | "Sains adalah proses memahami sunatullah… tapi tidak selalu menjadi dasar utama ketaatan." | 01:45 |
| D2 | Klaim argumen pertama (C1) | 00:55 |
| W2 | "Karena iman tidak membutuhkan pembuktian laboratorium." | 01:52 |
| B2 | "Setiap aturan… *maqasid syariah*." | 00:13 |
| Q2 | Frasa "tidak selalu" | 01:49 |

Alasan pilihan: (a) kata penghubung "Jadi" dan "Karena" di transkrip menandai klaim dan pembenarannya; (b) "belum" menempel pada klaimnya sendiri (C1), bukan pada klaim ketaatan; ini kritik Gemini atas draf sebelumnya dan kritik itu benar; (c) "Bisa jadi dengan riset lebih lanjut…" tidak dikode R karena hanya menjelaskan "belum" (kritik ChatGPT, benar); (d) Toulmin mengenal argumen pendahulu (*lemma*) yang kesimpulannya dipakai argumen berikutnya (berkas teks Toulmin baris 4690–4693). Penanda waktu berasal dari awal baris teks transkrip, jadi bisa meleset 1–3 detik. **Dito harus mencocokkan dengan videonya.** Contoh R yang jelas ada di V5 ("…menjadi haram jika berpotensi memabukkan").

Versi empat kolom (dengan kolom "Argumen") sempat dicoba dan dibuang karena kolom Kode dan Waktu menjadi terlalu sempit di B5.

## 3. Gambar 1.2 dan Bagan 1.1 digambar ulang

Isi kotak kini sama dengan naskah: Gambar 1.2 memakai enam definisi dari H.1.a; Bagan 1.1 mengikuti blok mermaid di H.3. Yang hilang: "Model Toulmin lahir dari filsafat…", "Audience Design", "kaidah ushul fiqh", "QS. An-Nisa': 63", "Das Sollen & Das Sein", daftar lima video dengan "Nabi Muhammad??", "Jaminan Penalaran", "Penjamin Warrant", "Demarkasi Proporsional…", "(Entri Ensiklopedia… Reservation)". Huruf diperbesar sehingga terbaca saat dicetak.

- Pembuat: `tools/buat_gambar_teori.py` (Python + Pillow).
- PNG lama: `arsip_proposal_lama/skema_toulmin_versi_12Nov.png` dan `kerangka_pemikiran_baru_versi_12Nov.png`.
- **Jangan jalankan `tools/make_diagram.ps1`** untuk dua gambar ini; skrip itu masih memuat isi lama dan akan menimpanya. Gambar 1.1 (`observasi_awal_shorts.png`) tidak diubah.

## 4. Podcast YNTV

Panel transkrip YouTube berhasil dibuka lewat browser (767 potongan, teks otomatis). Yang disimpan hanya kutipan tersaring: `referensi_fulltext/Kutipan_Podcast_YNTV_untuk_Triangulasi_Sumber_13Nov.md`. Hasil: podcast menyinggung Isra' Mi'raj (23:40), khamar (21:41), pola "sainsnya belum nyampai" (22:03), dan tujuan *Behind the Science* (53:32); **tidak** menyinggung babi, tinggi Nabi Adam, dan Bulan terbelah. Transkrip utuh belum disimpan.

## 5. Tanggapan atas penilaian Gemini putaran kedua

| Klaim Gemini | Sikap | Alasan |
|---|---|---|
| Q "belum" tidak boleh ditempel ke klaim ketaatan | Diterima | Sesuai definisi modalitas; Tabel 1.4 disusun ulang |
| R kosong membuat tabel "bolong"; ganti judul | Diterima sebagian | Judul diganti; R tetap "tidak ditemukan" karena memang tidak ada di V1 |
| Hapus triangulasi teori | Tidak diikuti | Itu keputusan Dito (`16` E.6). Kalimatnya diperjelas agar satu data dibaca dua kerangka. Tetap ditandai untuk ditanyakan ke dosen |
| Ayat lebih rapi merujuk cetakan 2019 | Ditolak | Arahan Dito: situs Kemenag. Tidak ada entri pustaka yang bertambah; entri lama diganti |
| Sandarkan dugaan *warrant* pada Al-Farobi saja, buang Guilfoyle | Tidak diikuti | Abstrak Guilfoyle dkk. sudah dibaca dan mendukung kalimatnya; catatan kaki kini jujur menulis "abstrak" |
| "Sanggahan" → "Pengecualian" | Belum diubah | Pilihan istilah; ada dasarnya (abstrak Uswatussolihah dkk. menulis "Exception/Rebuttal"). Tanyakan dosen |

## 6. Delapan belas penanda yang tersisa dan foto yang dibutuhkan

Setiap foto: halaman yang memuat kalimatnya dengan nomor halaman terlihat, ditambah halaman hak cipta buku.

| Buku | Yang difoto | Menutup catatan kaki |
|---|---|---|
| *Ensiklopedia Teori Komunikasi* Jilid 1 | Halaman hak cipta (kota terbit) | 35 dan pustaka |
| idem | Awal entri "Argumentation Theories" sampai sebelum hlm. 54: paragraf Brockriede–Ehninger dan kalimat tentang batas diagram | 36, 38 |
| Munawwir, *Kamus Al-Munawwir* | Entri *da'a* | 1 |
| Aziz, *Ilmu Dakwah* (Edisi Revisi 2019) | Definisi dakwah; uraian *bil-hikmah* dan *mujadalah* | 2, 5, 48 |
| Arbi, *Psikologi Komunikasi dan Tabligh* | *Qaulan sadida* dan *qaulan baligha* | 7, 45 |
| Aristoteles, *Retorika* (Basabasi 2018) | Definisi retorika | 41 |
| Hendrikus, *Retorika* | Definisi retorika dan *monologika*; teknik penyampaian | 42, 46 |
| Ilaihi, *Komunikasi Dakwah* | Unsur-unsur dakwah | 49 |
| Jumroni, *Metode-Metode Penelitian Komunikasi* | Paradigma konstruktivisme | 54 |
| Sugiyono (2015) | Peneliti sebagai instrumen; meningkatkan ketekunan | 55, 57 |
| Abdussamad (2021) | Model Miles dan Huberman | 56 |

Ditambah tangkapan layar halaman kanal (jumlah *subscriber*) ke `assets/bukti/`.

## 7. Yang belum dikerjakan dan menunggu Dito

1. Mencocokkan Tabel 1.4 dengan video V1.
2. Istilah "Sanggahan" atau "Pengecualian"; boleh tidaknya "triangulasi teori"; dasar jeda dua minggu (tanyakan dosen).
3. Butir audit `17` nomor 6, 7, 11, 12, 13, 14, 16, 18 (belum diubah).
4. Foto buku dan tangkapan layar (Bagian 6).
5. Bila mau, transkrip podcast utuh disimpan ke folder.

## 8. Berkas yang berubah

`04` · docx (41 hlm.) · `tools/toc_pages.json` · `assets/skema_toulmin.png` · `assets/kerangka_pemikiran_baru.png` · baru: `tools/buat_gambar_teori.py`, `CATATAN_BELAJAR_PENGODEAN_DAN_KEABSAHAN_DATA.md`, `referensi_fulltext/Kutipan_Podcast_YNTV_untuk_Triangulasi_Sumber_13Nov.md`, tiga cadangan di `arsip_proposal_lama/`, `18` (berkas ini) · `00` · `16`.

## 9. Tambahan 02.09–02.25: ulasan ketiga Gemini/ChatGPT, aturan berhenti, skrip lama

Naskah `04` dan docx **tidak diubah** pada putaran ini.

- **Gemini: "Tabel 1.2 baris 11 masih Uswatusolihah".** Keliru. Di `04` dan di `document.xml` docx tidak ada lagi ejaan satu "s"; di Tabel 1.2 kata itu hanya terpotong baris karena kolomnya sempit ("Uswatussolih-ah").
- **ChatGPT: hubungan D2–C2 dan B2 "perlu diperiksa".** Bukan kesalahan yang bisa ditunjuk; ChatGPT sendiri menulis "aku tidak menyatakan pengodeannya salah". D2–C2 adalah soal kuat-lemahnya argumen penutur, yang memang tidak dinilai penelitian ini. Untuk B2 ada dua calon (00:13 *maqasid syariah*; 01:54 "Kita taat karena yakin Allah Maha Tahu"); Dito memilih saat menonton V1. Keduanya dijadikan bahan tanya-jawab di `CATATAN_BELAJAR…` Bagian 6.
- **ChatGPT: tambah kalimat "tanpa menambahkan premis baru".** Ditolak; mengulang isi aturan keempat.
- **ChatGPT: 42 halaman di Word vs 41.** Wajar; hitungan log memakai LibreOffice. Buka di Word, jawab Yes saat diminta memperbarui field.
- **Pola ulasan ChatGPT** (lima putaran): mengakui perbaikan lalu mencari satu celah pada bagian yang paling baru ditambahkan; rumusannya "perlu diperkuat/dibatasi/diperiksa", jarang "salah"; usulnya hampir selalu menambah satu kalimat pengaman. Tiap kalimat baru menjadi permukaan baru untuk putaran berikutnya, jadi tidak akan pernah habis. Aturan berhenti dicatat di `16` H.15.
- **`tools/make_diagram.ps1` dipangkas**: sekarang hanya membuat Gambar 1.1 (baris 1–83 skrip lama, kurung seimbang; tidak dijalankan karena agen tidak punya PowerShell). Bagian Gambar 1.2 dan Bagan 1.1 dibuang dari skrip ini supaya agen lain tidak menimpa gambar baru. Versi lengkap disimpan di `arsip_proposal_lama/make_diagram_versi_lengkap_12Nov.ps1`. Tidak ada berkas yang dihapus (agen memang tidak bisa menghapus berkas di laptop).
