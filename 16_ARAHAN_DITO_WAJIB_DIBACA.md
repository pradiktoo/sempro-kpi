# 16 — Arahan Dito (Kumpulan dari Semua Sesi) — WAJIB DIBACA SEBELUM MENYENTUH NASKAH

Berkas ini mengumpulkan semua arahan Dito agar tidak perlu diulang. Bila ada arahan baru, **tambahkan di sini** dengan tanggalnya. Bila dua arahan bertentangan, yang bertanggal lebih baru yang berlaku.

Terakhir diperbarui: 13 Desember 2026.

## A. Lingkup dan cara kerja

1. Fokus **Sempro**, bukan skripsi utuh. Jangan menulis Bab IV–VI.
2. Sumber kebenaran naskah hanya `04_NASKAH_PROPOSAL_BARU.md`. Docx dibangun dengan `python tools/build_docx.py` (atau `python tools/perbarui_daftar_isi.py`). Docx tidak disunting langsung.
3. Tunjukkan draf dulu sebelum menulis ke naskah, **kecuali** Dito berkata "langsung eksekusi" (seperti 13 Nov 00.22).
4. Sebelum membuat apa pun, telusuri dulu seluruh bahan di folder. Jangan asal buat, jangan pasrah bila bahan tidak ada: sebutkan apa yang dibutuhkan, Dito yang mencarikan.
5. Bila ada yang janggal atau meragukan, **tanya Dito**.
6. Jangan menghapus berkas apa pun tanpa bertanya.
7. Setiap sesi dicatat ke log bernomor lanjut, dan `00_MULAI_DI_AGEN_BARU.md` diperbarui.
8. Berkas dikirim sebagai **.docx, bukan PDF**.
9. Pakai skill di `.agents\skills` **tanpa disuruh**: `uinjkt-fdikom-kpi-style`, `humanizer-id` (`scripts/audit.py --preset akademik`), `unslop-academic-writing` (`scripts/slop_check.py`), `academic-paper-reviewer`. `thesis-debugger` dipakai bila Dito sudah menaruhnya di folder (belum ada per 13 Nov).
10. Dito harus menguasai skripsinya sendiri: jelaskan alasan tiap perubahan, jangan hanya mengubah.
11. Jangan memakai penilaian AI lain (atau AI ini) sebagai juri. Yang dipegang hanya temuan yang bisa dicek ke berkas, pedoman, atau sumber.

## B. Dasar aturan

1. Dasar format dan isi: **Buku Pedoman FDIKOM 2024** (`buku-pedoman-skripsi-1.md`) dan **skripsi KPI UIN Jakarta yang sudah terbit** di repositori. Repositori dilihat **langsung** lewat browser, bukan dari catatan di folder.
2. Proposal teman (Awan, Dalhas) **bukan rujukan**. "Cukup tahu saja."
3. Kertas **B5**; margin kiri 4 cm, atas/bawah/kanan 3 cm; Times New Roman 12 (pedoman hlm. 39–40).
4. Rujukan: **70% terbit lima tahun terakhir** wajib dipenuhi (pedoman, butir Daftar Pustaka). Jangan menerima angka di bawah itu.
5. **Buku/karya dosen FDIKOM dianjurkan pedoman** (kalimat pedoman: "dianjurkan untuk menggunakan referensi artikel jurnal ilmiah, buku dosen di lingkungan Fakultas Dakwah dan Ilmu Komunikasi ... yang relevan"). Arahan Dito 13 Nov: kalau pedoman menyebutnya, berarti harus ada. Syaratnya tetap: relevan, dibaca langsung, berhalaman. *(Catatan agen 14 Nov: kalimat yang dikutip itu ada di butir Daftar Pustaka, hlm. 15. Dua butir Tinjauan Kajian Terdahulu di pedoman, hlm. 13 dan 31, memakai kata "diwajibkan". Naskah sudah memenuhinya.)*
6. Daftar Tabel/Gambar hanya dibuat bila jumlahnya lebih dari lima (pedoman).

## C. Sitasi

1. Jangan mengarang sitasi, nomor halaman, DOI, atau kutipan. Yang belum terbukti diberi tanda `[PERLU VERIFIKASI]`.
2. Jangan meminjam nomor halaman dari catatan kaki skripsi orang lain.
3. Catatan kaki tidak boleh ratusan. Versi 115 catatan kaki dinilai "too much".
4. Penanda verifikasi tidak boleh terbawa ke naskah yang dicetak untuk Sempro.

## D. Gaya penulisan

1. Seperti skripsi KPI UIN Jakarta yang sudah terbit: tidak terlalu eksplisit, tidak defensif.
2. Jangan menyebut "pedoman" di badan teks untuk membenarkan pilihan. Jangan menulis "Toulmin bukan ilmu komunikasi melainkan filsafat".
3. Paragraf pendek (3–5 kalimat). Kalimat wajar seperti ditulis manusia, umumnya 10–20 kata, tidak lebih dari 25. Aturan lama "maksimal 15 kata" **dicabut** 12 Nov 21.25.
4. Tidak perlu kutipan langsung Toulmin yang panjang di landasan teori.

## E. Keputusan isi yang sudah diambil

1. Teori utama tetap **model Toulmin** sebagai pisau analisis; posisinya di ilmu komunikasi dijelaskan lewat entri Janice Schuetz (“Argumentation Theories”, h. 40–45) dalam *Encyclopedia of Communication Theory*, Vol. 1, ed. Stephen W. Littlejohn dan Karen A. Foss (Thousand Oaks, CA: SAGE Publications, 2009) *(diperbarui dari edisi Indonesia pada 11 Des 2026, log `42`)*. Retorika sebagai teori pendukung. Jangan kembali ke van Dijk.
2. Rencana cadangan bila dosen menolak Toulmin ("Skenario B"): subbab menjadi "Teori Retorika", Toulmin sebagai alat analisis *logos*. Rumusan masalah dan data tidak berubah.
3. *Rebuttal* = kondisi pengecualian atas klaim penutur sendiri, bukan bantahan terhadap pihak lain.
4. *Subscriber*: **sekitar 191 ribu per 12 November 2026** (angka ">150 ribu" dari Antigravity salah). Bukti: tangkapan layar halaman kanal **harus** disimpan di `assets/bukti/` (lihat G.3). Per 13 Nov 01.45 folder itu belum ada.
5. Sampul: **"Dosen Pembimbing"**, bukan "Dosen Pengampu" (arahan 13 Nov 00.22; pengampu adalah dosen mata kuliah). Nama: Muhammad Fanshoby, M.Sos.
6. Keabsahan data **memakai istilah triangulasi** (sumber dan teori), ditambah ketekunan pengamatan dan pengodean ulang. Yang tidak boleh kembali: kalimat "memeriksa silang klaim ilmiah terhadap literatur kimia-fisika serta tafsir", karena penelitian ini memetakan struktur argumen, bukan menguji kebenaran isinya.
7. Nama akun komentar penonton disamarkan (protokol di `09`).
8. (14 Nov 15.51) **Unsur visual dibuang.** RM3 hanya penyampaian lisan menurut *pronuntiatio* (suara, jeda, mimik, gerak tubuh). Suntingan visual (teks layar, ilustrasi, *meme*) tidak dianalisis. Ini membalik bagian visual "Opsi B" di `09`; jangan dihidupkan lagi tanpa perintah Dito. Rincian di `26`.

## F. Hal yang masih menunggu jawaban Dito

1. Ejaan dan gelar nama dosen di sampul: "Muhammad Fanshoby, M.Sos." (teman menulis "Fanshobby" dan "Fanshoby").
2. Tabel 1.4 (contoh kalimat tiap kode dari video V1): Dito perlu mencocokkannya sendiri dengan video, karena inilah yang akan ditanya penguji.
3. Jeda pengodean ulang ditulis "dua minggu". Ubah bila Dito ingin jeda lain.

## G. Bahan yang perlu disiapkan Dito *(diperbarui 11 Des 2026; lihat `21` Bagian B)*

1. ~~Foto tiga halaman *Ensiklopedia Teori Komunikasi*~~ — **SELESAI (11 Des 2026, log `42`):** diganti ke edisi asli Inggris *Encyclopedia of Communication Theory* (SAGE, 2009), PDF lengkap diverifikasi visual dan diarsipkan di `referensi_fulltext\Littlejohn_Foss_2009_Encyclopedia_of_Communication_Theory.pdf`.
2. **Buku fisik yang masih tersisa (tinggal 1 buku):** **Dori Wuwur Hendrikus, *Retorika* (Kanisius)** untuk `[^45]` (h. 14–16) dan `[^49]` (h. 61–65) — tersedia di Perpustakaan FDIKOM (`808.5 HEN r`) dan Pusat (`808 HEN r`). *(Seluruh buku lain di daftar awal 12–13 Nov sudah selesai/diganti: Abdussamad di log `20`; Aziz, Ilaihi, pengganti Arbi/Jumroni lewat Creswell & Creswell 2023 dan Sugiyono 2022 di log `40`; Munawwir h. 406–407 dan Aristoteles Basabasi h. 19 di log `43`.)*
3. Tangkapan layar halaman kanal `@agustinozulys730` yang memperlihatkan jumlah *subscriber*, disimpan sebagai `assets/bukti/kanal_subscriber_<tanggal>.png` *(masih terbuka)*.
4. ~~Cek redaksi terjemahan QS. An-Nahl 125 dan Al-Ahzab 70 di quran.kemenag.go.id~~ — **SELESAI (log `18` & `41`)**.
5. ~~Volume dan halaman artikel Marwantika dkk. (2026), Pappas (2024), Băiaș (2025)~~ — **SELESAI (log `18`)**.

## H. Arahan 13 November 2026, 01.06–01.30 WIB

1. **Jangan membawa-bawa buku pedoman, fakultas, atau UIN di badan teks** untuk membenarkan isi atau bentuk (contoh yang dilarang: "pedoman fakultas mengamanatkan agar skripsi mengintegrasikan keilmuan, keislaman, dan keindonesiaan"). Catatan kaki ke pedoman boleh bila memang merujuk aturan.
2. **Jangan membandingkan fakultas** ("sudah dipakai FITK, belum FDIKOM") dan jangan menulis "X juga memakai…" hanya sebagai pembenaran.
3. Setiap kalimat yang tidak lazim harus bisa dijawab: **"ini mengikuti skripsi KPI siapa?"** Bila kalimat itu buatan agen sendiri, katakan terus terang; jangan dipertahankan "biar mantap".
4. Istilah teknis yang tidak dijelaskan dan tidak bersumber ("argumen sebagai produk") dan frasa janggal ("penelitian peneliti") tidak dipakai.
5. **Saat memperbaiki, ubah hanya yang disetujui.** Jangan ada bagian lain yang ikut berubah. Buktikan dengan perbandingan sebelum–sesudah.
6. Setelah perbaikan, **audit seluruh naskah dengan pola protes Dito** dan laporkan apa lagi yang berpotensi dipertanyakan, sebelum Dito yang menemukannya.
7. **Cek semua sitasi dan DOI** ke sumbernya (Crossref, laman jurnal, repositori), bukan hanya yang bertanda verifikasi.
8. Jelaskan cara kerja metode (pengodean, *warrant* tersirat, triangulasi, pengodean ulang) sampai Dito paham; Dito yang akan ditanya penguji.
9. Pendapat ChatGPT atau Gemini boleh menjadi bahan pertimbangan, tetapi tiap klaimnya dicek ke berkas dulu (sejalan dengan A.11). Agen boleh menolak dengan alasan.
10. Laporan akhir harus jelas: apa yang diubah, apa yang belum, apa yang ditunggu.
11. (01.42) **Catatan kaki ayat merujuk situs Qur'an Kemenag** (`quran.kemenag.go.id`), redaksi terbaru. Tidak lagi "edisi 2019".
12. (01.42) Dito tidak perlu mengunduh video; **agen menyusun Tabel 1.4 dari transkrip di folder**, lalu Dito mencocokkannya dengan video.
13. (01.42) Sebelum Dito memotret buku, **agen memberi daftar foto yang dibutuhkan** (ada di `18` Bagian 6).
14. (01.47) Masukan AI lain ditimbang dengan argumen yang berdasar, tidak sembarangan diikuti atau ditolak.
15. (02.09) **Aturan berhenti.** Ulasan AI lain (ChatGPT, Gemini, atau agen ini) hanya boleh mengubah naskah bila temuannya (a) bisa ditunjuk di berkas atau sumber, dan (b) memang kesalahan: fakta keliru, sitasi keliru, isi yang saling bertentangan, atau aturan pedoman/arahan yang dilanggar. Temuan berbentuk "perlu diperkuat", "bisa ditanya penguji", atau "tambahkan kalimat pengaman" **tidak masuk naskah**; tempatnya di daftar tanya-jawab (`CATATAN_BELAJAR…`). Agen tidak menawarkan putaran perbaikan baru atas dasar temuan jenis kedua.
16. (02.09) Skrip lama yang bisa menyesatkan agen lain tidak dibiarkan aktif; dipangkas atau diarsipkan (agen tidak menghapus berkas).

Keputusan isi tambahan (melengkapi Bagian E): Tabel 1.4 berisi **tiga** argumen berantai dari V1 dengan kode bernomor (C1…Q3) sejak 14 Nov 19.50 (log `33`; sebelumnya dua argumen, C1…Q2); kunci keputusannya ada di `32` Bagian 6 dan alat ceknya `python tools/cek_tabel_1_4.py`; elemen yang tidak ada ditulis "tidak ditemukan"; contoh modalitas harus berasal dari transkrip; Gambar 1.2 dan Bagan 1.1 hanya boleh memuat istilah yang ada di naskah.

Tambahan untuk Bagian F (menunggu jawaban Dito, per 13 Nov 02.20): lihat `18` Bagian 7. Riwayat: `17` Bagian 9 — ACC tujuh penanda, perbaikan sitasi Sharma dkk., Tabel 1.4, triangulasi sumber/podcast, Gambar 1.2 dan Bagan 1.1, serta butir audit pola.

## I. Arahan 14 November 2026, 13.22–13.46 WIB

1. (13.22) Di awal sesi, agen membaca semua isi folder secara berurutan dan memakai skill yang ada.
2. (13.32) Bacaan harus penuh, dan MCP serta repositori UIN Jakarta harus dicek sungguhan ("itu krusial"). Yang belum terbaca penuh dilaporkan apa adanya.
3. (13.46) Sebelum mengubah berkas, agen mengecek ulang temuannya sendiri ke berkas dan sumbernya. Perubahan baru dikerjakan bila temuannya terbukti.
4. (13.46) Repositori UIN Jakarta diakses lewat Claude Desktop (browser bawaannya).

## J. Arahan 14 November 2026, sore

1. (16.05) Cek ulang seluruh folder, lalu bersihkan yang lama dan yang sudah tidak cocok. Dikerjakan tanpa menghapus berkas (A.6): isi yang tidak cocok disesuaikan, versi sebelumnya diarsipkan. Rincian di `27`.
2. (19.28–19.43) Tabel 1.4 diganti menjadi tiga argumen berantai dan dikunci (`32`, `33`). Dito menyetujui penerapannya bersama butir 2a, 2b, 3, 4, 5, 6, dan 8 di `31` dengan jawaban "gas". Butir 2c dan 7 di `31` tidak diterapkan karena berstatus pilihan dan belum dijawab. Tabel 1.4 tidak diaudit ulang kecuali `python tools/cek_tabel_1_4.py` melaporkan temuan atau ada kesalahan yang bisa ditunjuk (H.15).
3. (19.28) Penjelasan untuk Dito ditulis sesederhana mungkin ("seperti menjelaskan ke bayi"): pakai contoh sehari-hari, baru istilahnya.
4. Singkatan halaman di naskah: "h.", bukan "hlm." (mengikuti contoh di pedoman; `30`, `33`).
5. (21.18) Contoh modalitas di Tabel 1.3 harus memenuhi dua syarat: ada di transkrip **dan** benar-benar menandai kadar kepastian. "Menurut sains modern" dikeluarkan karena hanya menyebut sudut pandang (temuan ChatGPT, dicek agen, ACC Dito).
6. Arahan 14 Nov lain dicatat di berkasnya masing-masing: aturan Git dan ruang kerja tiap AI (`ATURAN_GIT_DAN_RUANG_KERJA_AI.md`), cek katalog perpustakaan (`24`), dan keputusan visual (E.8, `26`).
6. (21.02) Semua percakapan Claude tentang proyek ini dan semua pekerjaannya dicatat ke folder, dan berkasnya dikirim juga ke chat. Rekap di `34`; hasil yang sebelumnya hanya ada di chat disalin ke `35` dan `36`.

## K. Arahan 14 November 2026, 23.43 WIB

1. Sebelum menjalankan perubahan, agen membaca dulu semua log riwayat dan isi folder, lalu melaporkan dengan jujur mana yang dibaca penuh dan mana yang belum. Tujuannya supaya isi yang masuk ke proposal benar. (Menguatkan I.1–I.3.)
2. Draf kalimat *logos* di Latar Belakang (`35` Bagian 8) dan kalimat definisi penyampaian lisan (`31` butir 2c) **disetujui** dan diterapkan (log `38`). Halaman dua skripsi yang dikutip dibuka dulu di repositori sebelum naskah diubah.
3. `31` butir 7 (Saputra 2025 sebagai kajian terdahulu ketiga belas) **belum diterapkan**; Dito menanyakan alasannya ("jadi banyak banget"). Menunggu jawaban Dito sesudah penjelasan.
4. Catatan kaki Aristoteles (nomor lama 41, kini 42): diputuskan sesudah Dito ke perpustakaan.
5. `DRAF3_GAYA_KPI_LANDASAN_TEORI.md` boleh dipindah ke arsip. Agen di sesi chat tidak bisa memindah berkas; berkasnya masih di folder utama.
6. Satu halaman jawaban "kenapa Toulmin" untuk Pak Fanshoby boleh dibuat, **tetapi tidak dimasukkan ke proposal**.
7. Nomor catatan kaki bergeser sejak log `38`: nomor lama 19–59 menjadi 20–60. Angka catatan kaki di Bagian G, H, dan log lama mengikuti penomoran saat ditulis.

## L. Arahan 1 Desember 2026, 12.53–15.00 WIB

1. Dito memotret sampul, kolofon, dan daftar isi empat buku di Perpustakaan Utama UIN Jakarta serta memindai 41 halaman isinya ke `FOTO BUKU REFERENSI\`, lalu membagikan folder Google Drive `Ebook Metopen!` untuk dipakai melengkapi referensi metodologi.
2. Atas ACC Dito (14.30 WIB), tujuh penanda `[PERLU VERIFIKASI]` ditutup: `[^2], [^5], [^49]` merujuk Aziz (cet. ke-5, 2016) h. 19, h. 390/392–393/397, dan h. 6/17–18; `[^7], [^46], [^50]` merujuk Ilaihi (2010) h. 172–173/187–188 dan h. 19–21 (kalimat enam unsur dakwah disesuaikan dengan istilah di buku Ilaihi); `[^55]` merujuk Creswell & Creswell (ed. ke-6, 2023) h. 9–10. Pada J.5 ditambahkan satu catatan kaki baru `[^56]` merujuk Sugiyono (2022) h. 106–107, 124. Arbi (2012) dan Jumroni (2006) dikeluarkan dari Daftar Pustaka karena tidak memuat istilah yang dirujuk.
3. Nomor catatan kaki lama 56–60 kini menjadi 57–61 (total 61 catatan kaki); Schuetz di Daftar Pustaka bergeser dari no. 35 menjadi no. 34; penanda `[PERLU VERIFIKASI]` tersisa 8 (7 catatan kaki: `1, 36, 37, 39, 42, 43, 47` + pustaka no. 34). Berkas catatan dan `BELAJAR_SEMPRO\` ikut diselaraskan (log `40`).

## M. Arahan 8–10 Desember 2026 (Hasil Bimbingan Pak Fanshoby & Audit Identifikasi Masalah)

1. Hasil bimbingan Pak Muhammad Fanshoby, M.Sos.: proposal secara umum dinilai sudah bagus (teori Toulmin dan kerangka aman), dengan dua catatan perbaikan pada Latar Belakang Masalah: (a) idealita dan realita diperjelas agar tidak terlalu implisit, dan (b) kesalahan tampilan huruf Arab diperbaiki.
2. Atas persetujuan Dito (10 Des 2026, 13.07 WIB), perbaikan diterapkan ke `04_NASKAH_PROPOSAL_BARU.md` dan `tools/build_docx.py` (log `41`): (a) dua ayat Al-Qur'an diperbaiki ke ejaan standar berhamzah penuh + `<w:bidi/>` / `<w:rtl/>` / `align="start"` serta font Arab untuk simbol `ﷺ`; (b) idealita–realita dipertegas secara eksplisit dengan 2 rujukan terverifikasi (`[^9]` Todd Sherman / *YouTube Official Blog* 2024; `[^13]` Tim Cek Fakta *Kompas.com* 2022) dan pronomina `beliau` dinetralkan; (c) Identifikasi Masalah 1–4 diperjelas (khususnya siapa/mekanisme yang menuntut di butir 3 dan urgensi non-bias di butir 4) serta F.3 Manfaat Praktis dinetralkan; (d) dua koma `, sehingga` diperbaiki.
3. Angka naskah terkini: **63 catatan kaki, 49 pustaka (77,6%–79,6% terbit 2022–2026; 8 buku teks), 44 halaman B5, sisa 8 penanda `[PERLU VERIFIKASI]`** (`1, 38, 39, 41, 44, 45, 49` + pustaka no. `35` Schuetz). Berkas `21`, `BELAJAR_SEMPRO\`, dan `00` ikut diselaraskan.

## N. Arahan 11 Desember 2026 (Verifikasi Edisi Asli Inggris *Encyclopedia of Communication Theory*)

1. Dito menyetujui penggunaan edisi asli bahasa Inggris ***Encyclopedia of Communication Theory*, Vol. 1, ed. Stephen W. Littlejohn & Karen A. Foss (Thousand Oaks, CA: SAGE Publications, 2009)** untuk entri Janice Schuetz ("Argumentation Theories", h. 40–45) setelah PDF lengkapnya (1.174 hlm.) diunduh dan halaman cetaknya diverifikasi visual langsung (log `42`). PDF arsip disimpan di `referensi_fulltext\Littlejohn_Foss_2009_Encyclopedia_of_Communication_Theory.pdf`.
2. Empat penanda `[PERLU VERIFIKASI]` resmi ditutup (`[^38]` h. 44–45; `[^39]` h. 41, 45; `[^41]` h. 41; Daftar Pustaka no. `35` h. 40–45, Thousand Oaks, CA: SAGE Publications, 2009), dan judul di badan teks H.1.a disesuaikan menjadi *Encyclopedia of Communication Theory*.
3. Angka naskah terkini: **63 catatan kaki, 49 pustaka (77,6%–79,6% terbit 2022–2026; 8 buku teks), 5 tabel, 3 gambar, sisa 4 penanda `[PERLU VERIFIKASI]`** pada 3 buku fisik (`[^1]` Munawwir, `[^44]` Aristoteles, `[^45]` & `[^49]` Hendrikus). Berkas `21`, `BELAJAR_SEMPRO\`, `00`, dan `.docx` ikut diselaraskan.

## O. Arahan 11 Desember 2026 (Verifikasi Munawwir & Aristoteles Basabasi; Hendrikus Tetap Jalur 3)

1. Atas arahan dan ACC Dito (10.59 WIB), dua penanda tambahan ditutup lewat verifikasi visual PDF pindaian Internet Archive yang kini diarsipkan di `referensi_fulltext\` (log `43`): (a) `[^1]` Ahmad Warson Munawwir (*Kamus Al-Munawwir*, 1997) dikoreksi ke **`h. 406–407`** (`Munawwir_1997_Kamus_Al_Munawwir.pdf`); (b) `[^44]` Aristoteles (*Retorika: Seni Berbicara*, Basabasi 2018 — Opsi B pilihan Dito) dikoreksi dari `h. 17` ke **`h. 19`** (`Aristoteles_2018_Retorika_Seni_Berbicara_Basabasi.pdf`). Kedua pindaian tidak menyertakan halaman kolofon.
2. Untuk `[^45]` dan `[^49]` (Dori Wuwur Hendrikus, *Retorika*), Dito memilih **Jalur 3**: keduanya tetap dipertahankan tanpa diubah dulu menunggu foto fisik di Perpustakaan FDIKOM (`808.5 HEN r`) atau Pusat (`808 HEN r`).
3. Angka naskah terkini: **63 catatan kaki, 49 pustaka (77,6%–79,6% terbit 2022–2026; 8 buku teks), 5 tabel, 3 gambar, sisa hanya 2 penanda `[PERLU VERIFIKASI]` pada 1 buku fisik** (`[^45]` & `[^49]` Hendrikus). Berkas `21`, `BELAJAR_SEMPRO\`, `00`, dan `.docx` ikut diselaraskan.

## P. Arahan 11 Desember 2026, 11.47 WIB (Audit Seluruh Skill dan Perbaikan Kecil)

1. Dito meminta folder dicek ulang dan seluruh proposal diaudit dengan skill yang terdaftar; hal kecil di naskah boleh langsung dirapikan, asalkan dilaporkan apa yang perlu diubah dan apa yang diubah.
2. Empat perbaikan kecil diterapkan Claude (log `44`): G butir 6 "ia" → "Arkan"; G butir 8 "Kajian ini" → "Kajian Hatta"; H.1.b "KH." → "K.H." (judul artikel Saputra di pustaka dan `[^46]` tetap "KH."); `[^54]` diberi halaman 26–43. Isi lain tidak berubah.
3. Angka naskah tetap: **63 catatan kaki, 49 pustaka, 5 tabel, 3 gambar, 44 halaman B5, 2 penanda `[PERLU VERIFIKASI]`** (Hendrikus `[^45]` dan `[^49]`).

## Q. Arahan 11 Desember 2026, 12.06 WIB (Tampilan dan Estetika)

1. Dito meminta tampilan proposal dirapikan, kata yang tidak perlu dibuang (termasuk di catatan kaki), lalu dilaporkan dan dibuatkan PDF.
2. Diterapkan Claude (log `45`): sampul dipenggal rapi; kepala kolom Tabel 1.1 menjadi "Judul Video"; keterangan berulang di `[^16]` dan `[^20]` dibuang; "bertagar" ditambahkan di C; tinggi baris ayat dikunci 28 pt di `tools/build_docx.py`.
3. Huruf Traditional Arabic tidak terpasang di laptop Dito. Disarankan memasang *Arabic Supplemental Fonts* Windows dan memperbarui daftar isi di Word (Ctrl+A, F9) sebelum mencetak atau mengekspor PDF resmi.

## R. Arahan 13 Desember 2026, 19.08 WIB (Pembaruan Bahan Belajar: Dasar Metodologi Lembar Pengodean)

1. Dito meminta penjelasan mengenai asal-usul lembar pengodean, perbedaannya dengan membuat kuesioner kuantitatif dari nol, prinsip fungsi logis vs kata kunci, serta contoh praktik pengodean Toulmin di karya ilmiah terdahulu dimasukkan ke `BELAJAR_SEMPRO\`.
2. Diterapkan Antigravity pada cabang `kerja/antigravity` (log `46`): pembaruan `BELAJAR_SEMPRO\isi\10_mengode.md`, `09_metode.md`, `12_kuis.md`, `15_istilah.md`, `00_mulai.md`, dan `00_BACA_DULU_CARA_PAKAI_DAN_UPDATE.md`, lalu pembangunan ulang HTML layar, versi cetak, dan PDF (91 tanya-jawab, 26 soal kuis, 47 kartu, 67 hlm PDF). **Naskah `04` dan `.docx` tidak diubah.**
