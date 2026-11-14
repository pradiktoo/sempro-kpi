# 32 — Tabel 1.4: Versi Usulan, Riwayat Audit, dan Kunci Keputusan — 14 November 2026

**Penulis berkas:** Claude (sesi chat tanpa terminal, lanjutan `28`, `30`, `31`), atas permintaan Dito pukul 18.24 WIB.
**Status per 14 Nov 19.50 WIB: SUDAH DITERAPKAN ke naskah `04` atas ACC Dito ("gas", 19.43); rincian di `33`. Alat cek pada naskah baru: LULUS, nol temuan.** Status lama: DRAF. Belum diterapkan ke naskah `04`. Berkas ini menggantikan Butir 1 di `31`.
**Pembaruan 19.40 WIB:** Dito mengirim berkas video V1. Kutipan dan waktu sudah dicocokkan dengan suaranya (Bagian 4 putaran 9–10 dan Bagian 7). Tabel di Bagian 3 tidak berubah. Dito menyatakan setuju bila menurut agen tabelnya sudah baik (19.28 WIB); penerapan ke `04` menunggu jawaban atas butir lain di `31` supaya docx dibangun ulang satu kali.

## 1. Kenapa Tabel 1.4 terus kena

Bukan karena teorinya. Ada tiga sebab, dan ketiganya soal cara kerja.

1. **Dua jenis hal tercampur.** Tabel ini memuat hal yang bisa salah (bunyi kutipan, penanda waktu, patuh tidaknya pada aturan pengodean) dan hal yang berupa pilihan tafsir (misalnya 01:02 itu sanggahan atau bukan). Yang pertama bisa diperiksa sampai habis. Yang kedua selalu bisa diperdebatkan.
2. **Pilihan tafsir tidak pernah dikunci di satu tempat.** Akibatnya tiap sesi dan tiap AI membukanya lagi. Contoh: soal 01:02 sudah diputuskan 13 November (`18`), dan pilihan *backing* dibiarkan "pilih saat menonton".
3. **Tidak ada alat ukur yang sama.** Tiap audit memakai kacamatanya sendiri, termasuk audit saya di `28`. Pelanggaran aturan ketiga itu memang ada, tetapi seharusnya tertangkap sejak 13 November.

Mengganti teori tidak menyelesaikan ini. Teori apa pun tetap butuh tabel pengodean, dan tabel itu akan kena dengan cara yang sama.

## 2. Cara menutupnya

1. **Satu alat cek yang sama untuk semua AI:** `tools/cek_tabel_1_4.py`. Hasilnya LULUS atau daftar temuan. Siapa pun yang menjalankannya mendapat hasil yang sama.
2. **Kunci keputusan** (Bagian 5): tiap pilihan tafsir ditulis sekali bersama alasannya.
3. **Syarat buka kembali:** Tabel 1.4 hanya diubah lagi bila skrip menemukan temuan, atau Dito sendiri mendengar hal yang berbeda di video. Temuan berbentuk "bisa ditanya penguji" masuk daftar tanya-jawab, sesuai `16` H.15.

Jujurnya: tidak ada tabel pengodean yang kebal pertanyaan. Yang bisa dijamin adalah nol kesalahan yang bisa ditunjuk, dan jawaban tertulis untuk tiap pilihan tafsir.

## 3. Tabel usulan (teks siap tempel ke `04`, baris 301–319)

Sebagai uji coba, lembar ini diterapkan pada tiga argumen berantai dalam video V1. Hasilnya disajikan pada Tabel 1.4.

**Tabel 1.4 Contoh Pengodean Tiga Argumen pada Video V1**

| Kode | Kalimat dalam Transkrip V1 | Waktu |
| :---: | :--- | :---: |
| C1 | “Namun jujur sebagai ilmuwan, alasan-alasan ini tidak sepenuhnya kuat secara ilmiah.” | 00:41 |
| D1 | “Karena teknologi modern bisa mensterilkan bakteri patogen, menghilangkan cacing pita.” | 00:46 |
| D1 | “Hewan lain juga biasa hidup kotor dan perilaku biologisnya menyimpang tapi tetap halal.” | 00:50 |
| W1 | Tidak diucapkan. Rumusan peneliti: alasan yang dapat diatasi teknologi, atau yang juga berlaku pada hewan halal, tidak sepenuhnya kuat sebagai alasan keharaman babi. | – |
| Q1 | Frasa “tidak sepenuhnya” di dalam kalimat klaim. | 00:44 |
| C2 | “Jadi, apakah ada alasan ilmiah konkret yang bisa menjawab keharaman babi ini? Jawabannya belum ada.” | 00:55 |
| D2 | Klaim argumen pertama (C1), yaitu alasan-alasan yang beredar tidak sepenuhnya kuat. | 00:41 |
| W2 | Tidak diucapkan. Rumusan peneliti: alasan yang tidak kuat secara ilmiah belum dapat disebut alasan ilmiah yang konkret. | – |
| Q2 | Kata “belum” di dalam kalimat klaim, ditegaskan dengan “Perlu digarisbawahi kata belum.” | 01:00 |
| C3 | “Sains adalah proses memahami sunatullah, bisa semakin menguatkan keyakinan, tapi tidak selalu menjadi dasar utama ketaatan.” | 01:45 |
| D3 | Klaim argumen kedua (C2), yaitu alasan ilmiah konkret belum ada. | 00:55 |
| W3 | “Karena iman tidak membutuhkan pembuktian laboratorium.” | 01:52 |
| B3 | “Dalam Islam, setiap aturan bukan sekadar larangan, tapi bagian dari sistem besar yang disebut *maqasid syariah*.” | 00:13 |
| B3 | “Kita taat karena yakin Allah Maha Tahu.” | 01:55 |
| Q3 | Frasa “tidak selalu” di dalam kalimat klaim. | 01:50 |

*Sumber: Transkrip video V1, olahan peneliti (2026).*

Angka pada kode menunjukkan urutan argumen. Argumen pertama adalah bantahan penutur terhadap alasan populer, sehingga dikode sebagai argumen tersendiri. Klaimnya (C1) menjadi data bagi argumen kedua (D2), dan klaim argumen kedua (C2) menjadi data bagi argumen ketiga (D3). Elemen *backing* dan *rebuttal* tidak ditemukan pada argumen pertama dan kedua, sedangkan pada argumen ketiga hanya *rebuttal* yang tidak ditemukan. Tabel ini hanya memuat kalimat inti ketiga argumen. Kalimat lain, seperti pembuka, perkenalan, dan sisipan tentang DNA, tidak ditampilkan. Susunan argumen yang utuh pada kelima video baru dipetakan pada tahap analisis. Kode penyampaian diisi dari pengamatan rekaman sehingga tidak dicontohkan di sini.

### Bedanya dengan tabel di naskah sekarang

| Yang berubah | Alasan |
| :--- | :--- |
| Lima baris baru: C1, D1 kedua, Q1, D2, W2 | bantahan 00:41 dijadikan argumen tersendiri (aturan ketiga J.6) |
| C1, D2, Q1 lama menjadi C2, D3, Q2; C2, W2, B2, Q2 lama menjadi C3, W3, B3, Q3 | nomor argumen bergeser satu; kutipannya tetap |
| W1 lama diganti rumusannya | sekarang menutup kedua data dan memakai kata penutur ("tidak sepenuhnya kuat") |
| B3 kedua (01:55) ditambahkan | dua calon dukungan yang dulu "pilih satu" sekarang dua-duanya dikode |
| Q3 dari 01:49 menjadi 01:50 | bingkai video 01:50 memuat "tapi tidak selalu" |
| Dua kalimat baru di keterangan ("Tabel ini hanya memuat…") | supaya jelas mengapa kalimat lain tidak ada di tabel |

Kalimat buatan saya (`16` H.3): rumusan W1, rumusan W2, dan dua kalimat keterangan baru.

## 4. Riwayat audit sesi ini

| Putaran | Yang diperiksa | Cara | Hasil |
| :-: | :--- | :--- | :--- |
| 1 | Tabel di naskah sekarang | skrip | **1 temuan:** bantahan 00:41 tidak dikode sebagai klaim |
| 2 | Draf pertama (versi `31`) | skrip | lulus |
| 3 | Kutipan dan waktu terhadap bingkai video per detik (`assets/lembar_video/per_halaman/V1_…`, enam lembar dilihat langsung) | mata | 2 perbaikan waktu: C1 menjadi 00:41, Q3 menjadi 01:50. 4 frasa tidak tampak di teks layar (Bagian 7) |
| 4 | Tiap baris terhadap empat aturan J.6 dan pertanyaan penuntun Tabel 1.3 | baca | 2 perbaikan: rumusan W1; B3 kedua |
| 5 | Tiap baris terhadap Toulmin (2003) hlm. 90, 92, 93–94, 96 di teks folder | baca | tidak ada temuan |
| 6 | Kalimat lain di naskah yang menyinggung V1 atau Tabel 1.4 (Latar Belakang, Tabel 1.3, Pernyataan Penelitian, keterangan tabel) | baca | tidak ada yang bertentangan; contoh "tidak sepenuhnya" di Tabel 1.3 sekarang ada di Tabel 1.4 |
| 7 | Draf akhir | skrip | **lulus, nol temuan** |
| 8 | Kalimat baru | hitung | semua 25 kata atau kurang |
| 9 | Kutipan dan waktu terhadap **suara video V1** (berkas mp4 kiriman Dito; suara dikenali dua model, `small` dan `medium`, dengan waktu per kata) | skrip, butir 10 | **11 baris berkutipan cocok; semua waktunya tepat pada detik yang sama di kedua model.** Empat potongan di Bagian 7 terkonfirmasi diucapkan |
| 10 | Skrip itu sendiri | uji silang | 1 kesalahan di skrip saya: waktu sesudah 01:00 sempat bergeser sekitar satu detik karena cara menyamakan ejaan. Sudah diperbaiki, lalu putaran 9 diulang |

Skrip memeriksa sepuluh hal: kutipan ada di transkrip; waktu berselisih paling banyak 1,5 detik; tiap argumen punya C, D, dan satu W; Q ada di dalam kalimat klaimnya; rujukan D ke klaim sebelumnya benar; tidak ada kalimat dikode ganda; aturan ketiga; jumlah argumen di judul dan pengantar; peta 32 kalimat menutup seluruh transkrip; dan, bila berkas suara ada, kutipan serta waktunya terhadap suara video.

**Batas audit ini:** putaran 3–6 dikerjakan sesi yang sama dengan yang menyusun tabel. Hanya putaran skrip yang benar-benar lepas dari penilaian saya. Sumber suaranya sekarang dua: transkrip otomatis YouTube dan pengenalan suara dari berkas video. Semuanya tetap mesin, bukan telinga manusia. Contohnya, ketiga mesin (YouTube dan dua model tadi) mendengar "digaras bawahi", yang di tabel ditulis baku "digarisbawahi".

## 5. Kunci keputusan

Pilihan di bawah ini bukan soal benar-salah yang bisa ditunjuk. Semuanya sudah diputuskan beserta alasannya, dan menjadi bahan jawaban Dito.

| No | Pertanyaan | Keputusan | Dasar |
| :-: | :--- | :--- | :--- |
| 1 | Kenapa tiga argumen, bukan satu? | Penutur membantah alasan populer dulu, lalu menyimpulkan "belum ada", lalu menyimpulkan soal ketaatan. | Aturan ketiga J.6. Toulmin (2003), hlm. 90, menyebut argumen pendahulu yang harus dibereskan dulu sebelum kembali ke argumen utama. |
| 2 | Kenapa "Bisa jadi dengan riset lebih lanjut…" (01:02) bukan *rebuttal*? | Kalimat itu menjelaskan arti "belum". Ia tidak menyebut keadaan yang membuat klaim gugur. | Keputusan 13 November (`18`, butir c). Contoh *rebuttal* yang jelas ada di V5. |
| 3 | Kenapa "Karena iman tidak membutuhkan pembuktian laboratorium" itu W, bukan D? | Kalimat itu berupa prinsip umum, bukan fakta khusus. | Toulmin (2003), hlm. 92: *warrant* bersifat umum, data berupa fakta yang diajukan. |
| 4 | Kenapa B3 ada dua? | Keduanya menjawab pertanyaan penuntun yang sama: apa yang menjamin W3 sah. *Maqasid syariah* disebut di awal video; "Allah Maha Tahu" diucapkan tepat sesudah W3. | Tabel 1.3, baris Dukungan. Bila Dito ingin satu saja, pertahankan yang 01:55. |
| 5 | Kenapa C2 berisi dua kalimat? | Pertanyaan retoris dan jawabannya membentuk satu pernyataan. | Tanpa pertanyaannya, "Jawabannya belum ada" tidak bisa dipahami. |
| 6 | Kenapa D3 adalah C2? | Sesudah berkata alasan ilmiahnya belum ada, penutur menutup dengan "Bahkan kita tetap taat sebelum sains menemukannya" (01:59). Tepat sebelum C3 ia juga berkata "sebuah pertanyaan yang belum terjawab sepenuhnya oleh sains" (01:42). Jadi klaim soal ketaatan berpijak pada "sains belum menemukan", yaitu isi C2. **Ralat 15 Nov 01.15 (`39` C1):** alasan lama di baris ini menyebut kata "Jadi"; itu keliru, karena "Jadi" ada di C2 (00:55), bukan di C3. Kodenya tidak berubah. | Aturan pertama J.6, pengecualian kedua. Keputusan 13 November (`18`). Transkrip V1 dari suara, 01:42 dan 01:59. |
| 7 | Kenapa bagian DNA (01:06–01:43) tidak ada? | Penutur menyebutnya "pemantik". Itu argumen sisipan dan dipetakan pada tahap analisis. | Keterangan tabel; peta kalimat no. 18–26. |
| 8 | Kenapa kalimat pembuka (00:00–00:07) tidak dikode? | Pembuka meringkas isi yang diuraikan lagi mulai 00:41. Tabel memakai pernyataan yang lengkap dengan datanya. | Peta kalimat no. 1–3. |
| 9 | W1 dan W2 kan rumusan peneliti, apa tidak subjektif? | Dirumuskan hanya dari data dan klaim di transkrip, ditandai tersirat, lalu diuji lewat pengodean ulang dan diskusi dengan pembimbing. | Aturan keempat J.6; J.8. |
| 10 | Kenapa ejaannya beda dengan teks layar ("sekedar", "konkrit")? | Kutipan adalah tuturan lisan. Ejaannya dibakukan. | – |

## 6. Peta 32 kalimat V1

Lengkapnya di `tools/peta_kalimat_V1.json`. Ringkasnya:

| Kalimat | Waktu | Kedudukan |
| :-: | :-: | :--- |
| 1–3 | 00:00–00:08 | pembuka |
| 4–5 | 00:09–00:12 | perkenalan |
| 6 | 00:13 | **B3** |
| 7–8 | 00:17–00:29 | rincian *maqasid syariah* |
| 9 | 00:30 | pertanyaan peralihan |
| 10 | 00:32 | pendapat pihak lain yang dibantah |
| 11 | 00:41 | **C1** (memuat Q1) |
| 12–13 | 00:46, 00:50 | **D1** |
| 14–15 | 00:55 | **C2** (memuat Q2) |
| 16 | 01:00 | **Q2** (penegasan) |
| 17 | 01:02 | penjelasan "belum" |
| 18–26 | 01:06–01:44 | argumen sisipan tentang DNA |
| 27 | 01:45 | **C3** (memuat Q3) |
| 28 | 01:52 | **W3** |
| 29 | 01:55 | **B3** |
| 30–31 | 01:57–02:01 | penegasan ulang klaim ketiga |
| 32 | 02:02 | penutup |

## 7. Hasil pencocokan dengan suara video

Dito mengirim berkas video V1 (mp4, 02:06). Suaranya dikenali dengan dua model. Hasilnya disimpan di `referensi_fulltext/Transkrip_V1_dari_suara_14Nov.md` (terbaca) dan `referensi_fulltext/V1_kata_per_waktu_dari_suara_14Nov.json` (waktu per kata).

Empat potongan yang tidak tampak di teks layar ternyata memang diucapkan:

| Potongan | Baris | Detik mulai menurut suara |
| :--- | :-: | :-: |
| "alasan-alasan ini" | C1 | kalimatnya mulai 41,4 |
| "Jadi," | C2 | 55,1–55,2 |
| "Karena iman" | W3 | 112,6–112,7 |
| "Dalam Islam," | B3 pertama | 13,5–13,6 |

Semua penanda waktu di tabel sama dengan detik mulai kalimatnya menurut suara. Dua perbaikan waktu di putaran 3 (C1 menjadi 00:41, Q3 menjadi 01:50) ikut terkonfirmasi.

Yang belum dikerjakan dari video ini: nada, jeda, keras-lemah suara, musik, dan efek. Itu bahan RM3, bukan Tabel 1.4. Berkas videonya tidak disimpan ke folder.

Dito tetap sebaiknya menonton V1 sekali sambil memegang tabel, supaya bisa menjawab sendiri saat ditanya.

## 8. Bila disetujui

Yang ikut disesuaikan: `16` (catatan "dua argumen berantai" di akhir Bagian H dan F.2), `CATATAN_BELAJAR_PENGODEAN_DAN_KEABSAHAN_DATA.md`, halaman di `BELAJAR_SEMPRO/`, dan nomor halaman daftar isi. Sesudah diterapkan, `python tools/cek_tabel_1_4.py` dijalankan atas `04` dan hasilnya dicatat di log.

## 9. Tabel 1.4 dari nol (bahasa paling sederhana)

Bagian ini bahan belajar, bukan isi naskah. Kalimatnya susunan saya.

**Tabel 1.4 itu apa?** Tes coba. Lembar pengodean adalah alatmu. Sebelum dipakai ke lima video, alat itu dicoba dulu ke satu video (V1). Tabel 1.4 adalah hasil tes coba itu.

**Alatnya mengerjakan apa?** Menempelkan label ke kalimat penutur. Labelnya enam:

| Label | Arti paling sederhana | Contoh sehari-hari: "Langit mendung, jadi kayaknya bakal hujan." |
| :-: | :--- | :--- |
| C (klaim) | yang mau diyakinkan | "bakal hujan" |
| D (data) | buktinya | "langit mendung" |
| W (pembenaran) | jembatan: kenapa bukti itu nyambung ke kesimpulan. Sering tidak diucapkan | "mendung biasanya tanda hujan" |
| B (dukungan) | pegangan jembatan: kenapa jembatan itu bisa dipercaya | pengalaman atau ilmu cuaca |
| Q (modalitas) | kata rem: seberapa yakin | "kayaknya" |
| R (sanggahan) | "kecuali kalau…" | "kecuali anginnya kencang" |

**Di V1 penutur menaiki tiga anak tangga.** Kesimpulan satu tangga menjadi bukti tangga berikutnya.

1. Tangga 1: alasan yang biasa kita dengar (cacing pita, kotor) tidak sepenuhnya kuat. Buktinya: teknologi bisa membersihkan, dan hewan lain yang kotor tetap halal.
2. Tangga 2: jadi alasan ilmiah yang pasti belum ada. Buktinya: kesimpulan tangga 1.
3. Tangga 3: sains tidak selalu menjadi dasar taat. Buktinya: kesimpulan tangga 2. Jembatannya ia ucapkan sendiri: iman tidak butuh pembuktian laboratorium. Pegangannya: *maqasid syariah* dan "Allah Maha Tahu".

**Cara membaca tabel.** Huruf adalah jenis label. Angka adalah anak tangga ke berapa. Jadi D2 berarti bukti di tangga 2. "Tidak diucapkan" berarti jembatannya tidak disebut penutur, jadi peneliti merumuskannya dari kalimat penutur sendiri.

**Kenapa tabel lama kena?** Tabel lama langsung mulai dari tangga 2. Tangga 1 terlewat, padahal aturan pengodean ketiga meminta bantahan terhadap pendapat orang lain dihitung sebagai satu argumen.

**Tiga jawaban yang perlu dihafal.**

- "Ini tabel apa?" Uji coba lembar pengodean pada satu video sebelum dipakai ke lima video.
- "Kenapa tiga argumen?" Penutur membantah alasan populer dulu, lalu menyimpulkan alasan ilmiah belum ada, lalu menyimpulkan soal ketaatan. Kesimpulan yang satu menjadi bukti bagi yang berikutnya.
- "Kenapa W1 dan W2 tidak diucapkan?" Menurut Toulmin (2003, hlm. 92), data dinyatakan terang-terangan sedangkan pembenaran sering tersirat. Rumusannya hanya diambil dari data dan klaim penutur.
