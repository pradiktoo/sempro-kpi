# 13 — AUDIT MENYELURUH PROPOSAL (LATAR BELAKANG s.d. DAFTAR PUSTAKA) — 12 November 2026, 22.00 WIB

**Yang diaudit:** `04_NASKAH_PROPOSAL_BARU.md` versi ronde 2 (115 catatan kaki, 59 pustaka) dan docx B5 hasil build-nya.
**Status:** Audit atas versi 115 catatan kaki. **Sudah ditindaklanjuti** pada 12 Nov 22.45 — lihat `14_LOG_SESI_12NOV2026_TULIS_ULANG_GAYA_KPI.md`. Temuan K1, K4, K5 masih terbuka (menunggu bahan dari Dito).

**Alat dan pembanding yang benar-benar dipakai (bukan klaim):**

| Pembanding | Cara pakai |
| :--- | :--- |
| Skill `humanizer-id` (folder `.agents/skills`) | `scripts/audit.py --preset akademik` dijalankan pada badan naskah; aturan R, T, AJ (paragraf), 4A–4D (konektor, sitasi) dipakai manual |
| Skill `unslop-academic-writing` | `scripts/slop_check.py` dijalankan; alur "isi dulu, kata belakangan" dipakai |
| Skill `uinjkt-fdikom-kpi-style` + `academic-paper-reviewer` | kerangka telaah per komponen |
| Skill `thesis-debugger` | **TIDAK ADA** di folder dan teksnya tidak ada di chat ini. Belum dipakai. Bila Dito menempelkannya, dijalankan sebagai putaran kedua |
| Buku Pedoman FDIKOM 2024, Bab II (komponen proposal, hlm. 11–15) dan Bab IV (teknik penulisan, hlm. 39 dst.) | dibaca ulang baris demi baris |
| 9 skripsi KPI (6 di folder + 3 dibaca langsung dari repositori: handle 89137, 88884, 88911) | pembanding gaya dan kepadatan catatan kaki |
| 2 proposal teman sekelas (Awan, Dalhas) | pembanding **bentuk** saja, bukan rujukan isi |
| Data mentah: transkrip 5 video, transkrip *podcast* YNTV, katalog komentar, `09` protokol komentar | dicocokkan dengan klaim di Latar Belakang |
| Consensus, laman jurnal, repositori | verifikasi sitasi |

---

## A. PUTUSAN JUJUR

**Naskah ini belum siap disidangkan, tetapi layak dibawa ke bimbingan sebagai draf.** Kerangkanya lengkap dan data objeknya kuat. Kelemahannya ada pada tiga hal: sitasi buku teks yang halamannya dipinjam dari skripsi orang, beberapa klaim yang sumbernya tidak mendukung, dan kemasan (terlalu padat catatan kaki, bentuk dokumen belum mengikuti kebiasaan kelas).

| Komponen | Nilai | Catatan singkat |
| :--- | :-: | :--- |
| Kelengkapan komponen proposal (Pedoman hlm. 11–15) | **Baik** | A–K lengkap |
| Data objek (5 video) | **Baik** | durasi, tanggal, kanal cocok dengan YouTube |
| Idealita–realita | **Baik** | dua sisi, berbasis ayat dan pengamatan awal |
| Kajian terdahulu | **Cukup** | 12 kajian, 5 jurnal mutakhir; polanya seragam |
| Posisi teori Toulmin | **Cukup** | bukti ada; kemasan defensif; 14 penanda belum terverifikasi |
| **Sitasi buku teks** | **Lemah** | ±20 buku: nomor halaman diambil dari catatan kaki skripsi lain |
| **Kesesuaian klaim–sumber** | **Lemah** | 6 klaim bersumber ke rujukan yang tidak membahasnya |
| Gaya bahasa | **Lemah** | kalimat terpotong seragam; catatan kaki menumpuk di H.1 |
| Bentuk dokumen | **Lemah** | sampul, daftar pustaka, tabel belum sesuai |

---

## B. TEMUAN KRITIS (harus beres sebelum Sempro)

### K1. Halaman buku teks dipinjam dari skripsi lain, bukan dari bukunya
Nomor halaman berikut **sama persis** dengan catatan kaki skripsi sampel di folder (terutama Fajar 2024 dan Aulia 2023):

| Di naskah Dito | Ditemukan identik di skripsi sampel |
| :--- | :--- |
| Munawwir, *Kamus Al-Munawwir*, hlm. 406 | "…(Surabaya: Pustaka Progresif, 1997), h. 406" |
| Omar, *Ilmu Dakwah*, hlm. 1 | "Thoha Yahya Omar… hlm. 1" (skripsi menulis tahun 1967, naskah 1985) |
| Aziz, *Ilmu Dakwah*, hlm. 5 dan 38 | "Ali Aziz, Ilmu Dakwah, h. 5", "h. 38" |
| Ilaihi, *Komunikasi Dakwah*, hlm. 19–20 | "Wahyu Ilaihi, Komunikasi Dakwah, h. 20" |
| Saputra, *Pengantar Ilmu Dakwah*, hlm. 2 | "h. 2" |
| Arifin, *Dakwah Kontemporer*, hlm. 19 | "(Yogyakarta: Graha Ilmu, 2011), 19" |
| Hendrikus, *Retorika*, hlm. 14 dan 16 | "h. 14", "h. 16" |
| Aristoteles, *Retorika* (Basabasi), hlm. 17 | "Basabasi, 2018), h. 17" |
| Jumroni, hlm. 28 | "(Jakarta: UIN Jakarta Press, 2006), 28" |
| Moleong (2009), hlm. 4 | "2009), h. 4" |
| Pawito, hlm. 49 dan 132 | "h. 49", "h. 132" |
| Soejono & Abdurrahman, hlm. 22–23 | "h. 22", "h. 23" |
| Sugiyono (2015), hlm. 13–14 | "hal. 13-14" (judul di skripsi: *Metode Penelitian Pendidikan*, naskah: *Metode Penelitian Kuantitatif, Kualitatif, dan R&D*) |
| Bandur, hlm. 151 | "h. 151" |
| Rijali, hlm. 91 dan 94 | "h.91", "h.94" |
| Abdussamad, hlm. 178 | "h.178" |

**Artinya:** sitasi itu nyata (bukunya ada), tetapi yang dibaca adalah skripsi kakak tingkat, bukan bukunya. Log `03` Bagian 6 menulis "disesuaikan dengan teks asli" — itu tidak benar. Pedoman hlm. 6–7 meminta rujukan "tulisan asli langsung dari penulisnya". Risiko sidang: penguji bertanya isi halaman itu.
**Jalan keluar yang jujur:** (a) Dito membuka 8–10 buku terpenting di perpustakaan FDIKOM dan memotret halamannya; (b) buku yang tidak sempat dibuka dikurangi, bukan dipertahankan; (c) dua rujukan "sebagaimana dikutip dalam Fajar" (Ismail 2012; Musyarrofah & Nasution 2021) diganti sumber langsung atau dihapus.

### K2. Enam klaim yang sumbernya tidak mendukung

| No | Kalimat di naskah | Sumber di catatan kaki | Masalah | Sumber yang benar-benar mendukung |
| :-: | :--- | :--- | :--- | :--- |
| 1 | "penonton kerap mempertanyakan rasionalitas mukjizat dan syariat menggunakan ukuran sains" (Latar Belakang) | Demirel Ucan & Henderson 2026 | Artikel itu makalah teoretis tentang argumentasi di kelas pendidikan agama; tidak membahas penonton | Katalog komentar pengamatan awal; *podcast* YNTV menit 20:00–22:36 |
| 2 | "Para pendakwah memanfaatkan media sosial sebagai *wasilah* dakwah digital yang melintasi batas geografis" | Heryanto 2016, tanpa halaman | Buku itu tentang diskursus Islam Nusantara di media daring; kalimatnya umum dan halamannya tidak ada | Perlu halaman dari PDF repositori (58368) atau ganti sumber |
| 3 | "logika ruang digital bertumpu pada *user engagement*"; "distribusi konten melalui jaringan pengikut" | Humeira & Ramadhan 2022, hlm. 20 dan 29 | Artikelnya tentang *agenda setting* terbalik di produksi berita televisi; halaman belum dicek | Cek PDF (65756); bila tidak cocok, hapus |
| 4 | "videonya disunting oleh tim Generasi Z… menyisipkan teks layar, ilustrasi sains, serta *meme* agar materi mudah dipahami" | *Podcast* YNTV 01:17:05–01:17:36 | Transkrip hanya memuat "timnya siapa… Gen Z banget" dan "*memes*-nya *update*"; tidak jelas siapa yang bicara; tujuan "agar mudah dipahami" tidak diucapkan | Tulis sebatas yang diucapkan; tonton ulang menit itu |
| 5 | "*I'jaz 'ilmi* merupakan kemukjizatan pasti, sedangkan *tafsir 'ilmi* bersifat relatif" | Khoiri dkk. 2024 | Abstraknya menyebut itu pendapat **sebagian** ulama, dan justru menambah bahwa *i'jaz 'ilmi* pun bisa keliru | Tulis "menurut sebagian ulama…" |
| 6 | "Generasi Z lebih menyukai konten dakwah audiovisual berdurasi singkat" | Marwantika dkk. 2026 | Abstraknya tentang strategi moderasi beragama lewat video pendek; tidak mengukur kesukaan | Lunakkan: "video pendek dipakai untuk menjangkau Generasi Z" |

### K3. Uraian video V1 tidak persis dengan transkrip
* Naskah: "teknologi **sterilisasi pangan** modern mampu membunuh parasit **secara tuntas**". Transkrip (00:44–00:50): "teknologi modern bisa mensterilkan bakteri patogen, menghilangkan cacing pita". Kata "pangan" dan "secara tuntas" tambahan.
* Naskah: "Setelah mengutip klaim kemiripan DNA…, beliau mengaitkannya dengan *maqashid syariah*". Di video urutannya terbalik: *maqasid syariah* di 00:13, DNA di 01:06.
* Ini objek penelitian sendiri; salah urut di sini paling mudah ditangkap penguji.

### K4. Terjemahan QS. An-Nahl 125 tidak cocok dengan edisi yang disitasi
Catatan kaki menyebut *Al-Qur'an dan Terjemahannya* Kemenag **2019**, tetapi bunyi terjemahan di naskah ("…berdebatlah dengan mereka dengan cara yang baik… Dialah yang lebih mengetahui…") adalah redaksi edisi lama. **[PERLU DICEK di quran.kemenag.go.id]**; saya belum bisa membuka situsnya dari sini.

### K5. Empat belas penanda `[PERLU VERIFIKASI]` di H.1.a masih bergantung pada 3 foto buku
Paragraf Brockriede–Ehninger–Toulmin, kalimat kritik diagram, Kronologi, dan halaman hak cipta ensiklopedia belum terfoto. Tanpa itu, inti jawaban untuk dosen belum bisa diucapkan.

---

## C. TEMUAN SEDANG

| No | Bagian | Temuan | Dasar |
| :-: | :--- | :--- | :--- |
| S1 | Seluruh naskah | **Gaya terlalu rapat dan seragam.** Rata-rata 12–14 kata per kalimat di semua bagian; skripsi KPI dan proposal teman 22–27 kata. Bukan "kalimat panjang itu baik", tetapi irama yang rata begini justru terbaca seperti mesin | hitung skrip; `humanizer-id` aturan ritme |
| S2 | H. Landasan Teori | **61 catatan kaki dalam 22 paragraf; satu paragraf memuat 10.** Skripsi KPI: maksimal 4–6 per halaman. Proposal teman: 22–24 catatan kaki untuk seluruh proposal | hitung skrip |
| S3 | H.1.a | Kalimat pembelaan di badan teks ("sebagai filsuf, bukan ilmuwan komunikasi", "Pedoman fakultas menyebut…", "kumpulan esai", "tidak menolak sebutan") tidak ada padanannya di 9 skripsi KPI | bedah repositori |
| S4 | G. Kajian Terdahulu | 12 butir memakai cetakan yang sama ("Persamaannya… Perbedaannya…" 12 dan 10 kali). Lazim di KPI, tetapi 12 butir × 6 kalimat terasa mekanis; rata-rata 6,4 kalimat per paragraf | `humanizer-id` 4D |
| S5 | Daftar Pustaka | **42% terbit 5 tahun terakhir**; pedoman hlm. 15 meminta 70% | hitung |
| S6 | Daftar Pustaka | **[KOREKSI 22.45: temuan ini keliru untuk docx — nomor hanya ada di markdown; docx sudah tak bernomor. Lihat `14` Bagian 4.]** Bentuk: bernomor 1–59. Pedoman hlm. 63–64: disusun **alfabetis**, baris kedua menjorok, spasi 1,5; tidak disebut bernomor. Proposal teman tidak bernomor | pedoman Bab IV huruf M |
| S7 | Sampul | Urutan dan isi belum mengikuti kebiasaan kelas. Proposal teman: Judul → PROPOSAL SKRIPSI → "Diajukan Kepada… Sebagai Syarat…" → **Dosen Pengampu** → Disusun Oleh → Nama, NIM → Prodi, Fakultas, UIN → tahun. Naskah Dito: "PROPOSAL SKRIPSI" di atas judul, tanpa nama dosen | 2 proposal teman |
| S8 | Tabel | Isi tabel 9 pt; pedoman hlm. 39 hanya mengenal 12 pt (badan) dan 10 pt (catatan kaki). Tabel 1.2 (12 baris × 6 kolom) terlalu padat untuk B5 | pedoman; render |
| S9 | J.10 Keabsahan | Triangulasi sumber = "membandingkan transkrip dengan rekaman". Itu pemeriksaan transkrip, bukan triangulasi. Pengodean oleh satu orang tanpa pemeriksa kedua adalah titik serang (kritik Hitchcock & Verheij: *data* dan *warrant* sulit dibedakan) | telaah metodologi |
| S10 | Catatan kaki 19 | Nama akun komentar ditulis utuh (`@Azachrel`, dst.). Protokol sendiri di `09` butir 6 meminta nama akun disamarkan sebagian | `09` baris 41 |
| S11 | Catatan kaki 11 | Kemp, *Digital 2026: Indonesia*: angka 151 juta dan 65,5% **benar**, tetapi laporan terbit 5 November **2025**, bukan 2026 | Selular.id mengutip laporan |
| S12 | Panjang | 59 halaman B5. Proposal teman 25–30 halaman. Badan teks Dito (±5.800 kata) sebenarnya setara; yang membengkak adalah 115 catatan kaki, 4 tabel, 59 pustaka, dan 3 halaman daftar | hitung |
| S13 | J. Metodologi | Pedoman hlm. 15: di proposal metodologi "cukup dijelaskan secara ringkas". Naskah memuat 13 subbab termasuk instrumen rinci dan jadwal | pedoman |
| S14 | Sitasi dosen FDIKOM | Ada (Heryanto, Humeira, Arbi, Yakin dkk.), tetapi sebagian besar tempelan: tanpa halaman dan isinya jauh dari kalimat yang ditopang (lihat K2) | telaah |

---

## D. TEMUAN RINGAN

1. Rumusan masalah minor semuanya diawali "Bagaimana". Pedoman hlm. 12 memberi contoh "bagaimana" untuk mayor dan "apa, seperti apa, mengapa" untuk minor. Proposal teman juga memakai "Bagaimana"; cukup ditanyakan.
2. J.5 Waktu penelitian dimulai November 2026 dan memasukkan Sempro. Pedoman hlm. 33: waktu penelitian dihitung **setelah** lulus seminar proposal.
3. Margin: naskah 4-3-3-3 sesuai bunyi pedoman hlm. 39–40. Dua proposal teman memakai atas 4 cm. Ikuti pedoman, atau tanyakan dosen pengampu.
4. Daftar Isi, Daftar Tabel, Daftar Gambar: nomor halaman kini diperbarui Word saat dibuka (jawab **Yes**). Proposal teman tidak memakai Daftar Tabel/Gambar; pedoman (Bab III, butir Daftar Tabel) hanya mewajibkannya bila tabel atau gambar lebih dari lima.
5. `audit.py` (`humanizer-id`): 27 temuan pada badan teks, hampir semuanya positif palsu di judul rujukan berbahasa Inggris ("design", "science"). Yang sah: "Ustadz/Ustadzah" (baku: ustaz/ustazah — tetapi itu judul skripsi orang, jangan diubah), satu "Sedangkan" di awal kalimat (H.1.a), dan "pasca-Sempro" pada tabel jadwal.
6. `slop_check.py`: indeks 0,0 (bersih kosakata klise). Catatan: alat ini hanya membaca kosakata; ia tidak menangkap masalah S1–S4.
7. Kata "peneliti" muncul 78 kali; "Penelitian ini" membuka 7 paragraf.
8. Judul V2 dan V4 di YouTube memakai huruf kecil; di naskah dikapitalkan. Tidak salah, tetapi sebaiknya konsisten dengan sumber.

---

## E. YANG SUDAH BENAR (jangan diubah)

* Judul 15 kata, tanpa singkatan, tanpa metode.
* Komponen A–K lengkap; Fokus (bukan Pembatasan); Pernyataan Penelitian untuk kualitatif (pedoman hlm. 14).
* Data 5 video: durasi dan tanggal unggah cocok dengan YouTube per 12 November 2026.
* Kutipan "belum ada" pada V1 persis dengan transkrip (00:58–01:00).
* Idealita–realita dua sisi.
* Kajian terdahulu: 2 skripsi dalam dan luar UIN + 5 artikel jurnal 2022–2026 (pedoman hlm. 31).
* Koreksi sitasi 12 November (Demirel Ucan & Henderson; Sakhinah & Arbi; Syamaun; Harianto; Pappas; Arkan).
* Bukti repositori: 17 karya ber-Toulmin, semua FITK, nol FDIKOM.
* Kertas B5 (ukuran sama dengan dua proposal teman: 10318 × 14570).

---

## F. BENTUK DUA PROPOSAL TEMAN (cukup tahu, bukan rujukan isi)

| Unsur | Awan | Dalhas | Dito sekarang |
| :--- | :--- | :--- | :--- |
| Kertas | B5 | B5 | B5 |
| Margin atas-kiri-kanan-bawah | 4-4-3-3 | 4-4-3-3 | 3-4-3-3 |
| Huruf, spasi | TNR 12, 1,5 | TNR 12, 1,5 | TNR 12, 1,5 |
| Jumlah kata seluruh berkas | 3.763 | 6.384 | badan saja ±5.800 |
| Catatan kaki | 24 | 22 | 115 |
| Kalimat per paragraf | 3,1 | 3,7 | 4,7–6,4 |
| Kata per kalimat | 22,0 | 22,9 | 12–14 |
| Format catatan kaki | lengkap berulang, "hlm." | lengkap berulang, "hlm." | lengkap lalu singkat, "hlm." |
| Daftar pustaka | gaya APA, tak bernomor | gaya APA, tak bernomor | gaya Chicago, bernomor |
| Komponen | A–I + Daftar Pustaka | A–I + Daftar Pustaka | A–K |
| Pernyataan Penelitian | tidak ada | tidak ada | ada |
| Daftar Tabel/Gambar | tidak ada | tidak ada | ada |
| Baris dosen di sampul | "Dosen Pengampu: …" | "Dosen Pengampu: …" | tidak ada |

Kekurangan mereka sendiri (judul Awan tidak kapital semua, sistematika Dalhas 5 bab, subjudul "Dokumentasi" berisi wawancara) tidak ditiru.

---

## G. ATURAN GAYA YANG BERLAKU MULAI SEKARANG (keputusan Dito 12 Nov, diperjelas 21.35)

1. **Paragraf pendek:** 3–5 kalimat. Tidak ada paragraf di atas 6 kalimat.
2. **Kalimat wajar:** kebanyakan 12–22 kata, maksimal 25. Panjang-pendek divariasikan; tidak seragam pendek, tidak beranak-pinak.
3. **Catatan kaki:** satu di akhir kalimat atau di akhir paragraf untuk sumber yang sama; target ≤1,5 per halaman dan ≤5 dalam satu halaman.
4. **Badan teks tidak membela diri.** Posisi teori dinyatakan positif; rincian pembuktian tinggal di catatan kaki.
5. **Setiap sitasi harus pernah dibaca dari sumbernya.** Yang belum, diberi `[PERLU VERIFIKASI]` atau dibuang.
6. **Agen wajib memakai skill di `.agents/skills` tanpa disuruh:** `uinjkt-fdikom-kpi-style` (struktur), `humanizer-id` + `audit.py` (bahasa), `unslop-academic-writing` + `slop_check.py` (klise), `academic-paper-reviewer` (telaah). `thesis-debugger` dipakai begitu berkasnya tersedia.
7. **Bentuk dokumen dicocokkan dulu** dengan proposal sekelas dan pedoman sebelum membangun docx.

---

## H. URUTAN PERBAIKAN YANG DIUSULKAN (menunggu ACC)

| Urut | Pekerjaan | Butuh dari Dito |
| :-: | :--- | :--- |
| 1 | Betulkan K2, K3, S10, S11 (klaim–sumber, uraian V1, nama akun, tahun Kemp) | tidak ada |
| 2 | Tulis ulang H.1 dengan gaya KPI (`DRAF3_GAYA_KPI_LANDASAN_TEORI.md`), lalu pola yang sama untuk A, G, H.2, J | ACC draf 3 |
| 3 | Sampul, daftar pustaka alfabetis tak bernomor, tabel 10 pt, Tabel 1.2 diringkas | nama dosen pengampu; mau margin atas 3 atau 4 |
| 4 | K1: cek buku fisik; pangkas buku yang tidak dibuka | foto halaman buku, atau daftar buku yang dipegang |
| 5 | K4: cek terjemahan ayat | buka quran.kemenag.go.id |
| 6 | K5: foto 3 halaman ensiklopedia | foto |
| 7 | S9: tambah pemeriksa kedua pada keabsahan data | setuju atau tidak |
| 8 | Bangun docx, kirim | — |
