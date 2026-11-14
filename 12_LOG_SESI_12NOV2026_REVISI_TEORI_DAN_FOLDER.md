# LOG SESI 12 NOVEMBER 2026 (MALAM) — REVISI LANDASAN TEORI DITERAPKAN, FOTO BUKU FISIK, DAN PERAPIAN FOLDER

**Status akhir sesi (diperbarui 21.10 WIB):** Ronde 1 (9 usulan `10` B.6) dan **Ronde 2** (4 koreksi sitasi + 2 artikel kajian terdahulu + bukti repositori) **di-ACC Dito dan sudah diterapkan** ke `04`. **Docx kini berukuran B5** (sebelumnya keliru A4). Folder dirapikan. **Tidak ada berkas yang dihapus.** Daftar bahan yang harus disiapkan Dito ada di Bagian 10.

**Agen Claude (claude-fable-5-1) via Claude Desktop, sesi cloud tertaut ke laptop `hype`.** Semua perubahan ditulis lewat jembatan berkas (*device bridge*); tidak ada *shell* di laptop pada sesi ini, sehingga PowerShell belum dijalankan.

---

## BAGIAN 0: ATURAN YANG DIPATUHI SESI INI

1. Fokus **Sempro**; Bab IV–VI tidak disentuh.
2. Draf ditampilkan dulu (pesan + berkas `DRAF_…`), ACC Dito, baru ditulis.
3. Setiap kalimat naratif ≤ 15 kata: **62 kalimat baru diaudit skrip, 0 pelanggaran**.
4. Tidak mengarang sitasi: 15 penanda `[PERLU VERIFIKASI]` dipasang untuk yang belum terbukti.
5. Hanya `04` yang diedit; docx dibangun ulang dengan `tools/build_docx.py` (dijalankan di sesi cloud dengan salinan `assets/`).

---

## BAGIAN 1: STATUS ALAT (HASIL CEK NYATA)

| Alat | Status 12 Nov malam | Bukti |
| :--- | :--- | :--- |
| `consensus` | **JALAN** | 4 pencarian berhasil; *rate limit* singkat bila 3 pencarian dikirim bersamaan. |
| `uinjkt-repo-fetcher` | **TIDAK TERLIHAT** | Claude Desktop melaporkan `localMcpServers: []`. Server `uvx mcp-server-fetch` tidak diumumkan ke sesi. Kemungkinan: belum *restart* penuh dari *tray*, atau `uv`/`uvx` belum terpasang. |
| `mendeley` | **TIDAK TERLIHAT** | Alasan sama. Kuota MCPBundles tetap 25/25. |
| Claude in Chrome | **TIDAK TERHUBUNG** | Ekstensi tidak dapat dijangkau dari sesi. |
| Sesi cloud → `repository.uinjkt.ac.id` | **DITOLAK** | URL bukan *allowlist* sesi. |
| Sesi cloud → `link.springer.com` | **JALAN** | Dipakai memverifikasi artikel *Science & Education*. |

**Cara membuka repositori di sesi berikutnya:** (a) buka Chrome di laptop + ekstensi *Claude in Chrome* login akun yang sama, lalu minta agen membaca handle `53794`, `69538`, `34210`, `93402`; atau (b) tutup Claude Desktop lewat ikon *tray* → buka lagi → Settings → Developer → pastikan `uinjkt-repo-fetcher` *running* (cek `uvx --version` di PowerShell; bila tidak ada, pasang `uv`).

---

## BAGIAN 2: VERIFIKASI BARU LEWAT CONSENSUS & WEB (TERVERIFIKASI)

| Temuan | Status | Dampak ke naskah |
| :--- | :--- | :--- |
| Artikel *Science & Education* 2026 ditulis **Ayse Demirel Ucan & J. Bryan Henderson** (bukan "J. Henderson"). DOI `10.1007/s11191-026-00765-1`, daring 11 Juli 2026, hlm. 1–29, *open access*. | **TERVERIFIKASI** (Consensus + laman Springer) | Dikoreksi di Latar Belakang (cat. kaki 13), Kajian Terdahulu no. 10, Tabel 1.2, cat. kaki 33, Daftar Pustaka. |
| Pappas, "Birds Are Not Real: Exploring the Toulmin Model of Argumentation," *Communication Teacher* (2024) **ada**, isinya **aktivitas kelas** untuk mata kuliah *Public Speaking* / argumentasi. | **TERVERIFIKASI (abstrak)** | Kalimat "membuktikan efektivitas" diganti "merancang aktivitas kelas". Volume/halaman masih `[PERLU VERIFIKASI]`. |
| Brockriede & Ehninger (1960), *QJS* 46(1): 44–53, 176 sitasi. | **METADATA TERVERIFIKASI, ISI BELUM DIBACA** | **Tidak** dimasukkan ke Daftar Pustaka. |

---

## BAGIAN 3: FOTO BUKU FISIK *ENSIKLOPEDIA TEORI KOMUNIKASI* (4 FOTO DARI DITO)

| Butir cek (`10` Bagian 8) | Hasil |
| :--- | :--- |
| Penulis entri | **TERBUKTI**: "■ JANICE SCHUETZ" di akhir entri, **hlm. 54**. |
| Judul entri edisi Indonesia | *Header* halaman: **"ARGUMENTATION THEORIES"** (tidak diterjemahkan). |
| Rujukan Toulmin (2003) di *Bacaan Lebih Lanjut* | **TERBUKTI**: "Toulmin, S. (2003). *The uses of argument*. Cambridge, UK: Cambridge University. (Original work published 1958)" di **hlm. 55**, kolom kiri, sebelum entri *Argumentativeness, Assertiveness, and Verbal Aggressiveness Theory*. |
| Kalimat Kesimpulan entri | **TERBUKTI, hlm. 54**: "teori argumentasi adalah konstelasi konsep yang menjelaskan sentralitas penalaran untuk teori komunikasi." |
| *Lihat Juga* | **TERBUKTI, hlm. 54**: Conversation Analysis; Discourse Theory and Analysis; Narrative and Narratology; Public Sphere; Rhetorical Theory; Speech Act Theory. |
| Rentang halaman terfoto | hlm. 52 (Teori Sampel, Pragma-dialektik, Retorika Baru), 53 (Retorika Baru, Paradigma Naratif), 54, 55. |
| **Paragraf Brockriede–Ehninger–Toulmin** ("Produk dari Logika") | **BELUM TERFOTO** — ada di bagian awal entri, perkiraan **hlm. 50–51**. Ini yang menentukan 10 penanda `[PERLU VERIFIKASI]`. |
| Kalimat kritik *"limited potential"* | **BELUM TERFOTO** (satu paragraf dengan butir di atas). |
| Kronologi 1955–1959 | **BELUM TERFOTO**. |
| Halaman hak cipta (kota, penerbit, penerjemah, jilid) | **BELUM TERFOTO**. Kota terbit masih `[PERLU VERIFIKASI]`. |

**Yang masih harus difoto Dito:** (1) halaman awal entri sampai hlm. 51; (2) halaman Kronologi; (3) halaman hak cipta.

---

## BAGIAN 4: PERUBAHAN PADA `04_NASKAH_PROPOSAL_BARU.md` (SEMUA DI-ACC DITO)

| No usulan (`10` B.6) | Bagian | Yang diubah |
| :-: | :--- | :--- |
| 1 | H.1.a | Paragraf pembuka ditulis ulang + **3 paragraf jembatan** baru: asal filsafat (Toulmin hlm. vii, 1–2, 7–8, 87) → adopsi sarjana komunikasi (hlm. vii–viii; Schuetz hlm. 54–55; Hitchcock & Verheij; Lewiński & Mohammed) → keterbatasan model & pembatasan pada argumen sebagai produk → simpulan + kalimat pemakaian ("pisau analisis"). |
| 2 | H.1.a | "Teori utama (*grand theory*)" → "Teori utama … Pedoman fakultas menyebut teori utama sebagai pisau analisis" (Pedoman hlm. 32). |
| 3 | H.1.a | "argumen komunikasi publik sehari-hari" → "argumen dalam kehidupan sehari-hari" (hlm. 1–2). |
| — | H.1.a butir 2 | "Data (*Grounds*)" → "Data (*Data*)"; *grounds/evidence* disebut sebagai istilah sarjana komunikasi. |
| 7 | H.1.a butir 6 | *Rebuttal* = kondisi pengecualian atas klaim penutur sendiri; *unless* (hlm. 93–94, 97); padanan *reservation* di ensiklopedia. |
| — | H.1.a paragraf *field* | Klaim *field-invariant* ditandai "menurut tafsir peneliti"; ditambah kaitan *backing* dengan topik umum/khusus Aristoteles (hlm. viii) dan *backing* berbeda antarbidang (hlm. 96). |
| 4 | H.1.b | Paragraf baru "Penelitian ini tidak meninggalkan retorika Aristoteles… memperdalam *logos*… *pronuntiatio*". |
| — | H.1.b | Kalimat Pappas dilunakkan sesuai abstrak. |
| — | A. Latar Belakang | "hanya mendeskripsikan … secara permukaan" → "belum merinci susunan penalaran di dalam unsur *logos*". |
| 5 | I. Pernyataan Penelitian | Diganti dugaan terukur (Draf C `11`). |
| 6 | H.3 + Bagan 1.1 | Kalimat payung ditambah; simpul mermaid dipecah: Payung Keilmuan → Pisau Analisis / Konsep Pendukung → RM1–3. |
| 8 | Tabel 1.3 | Baris D, B, R diperbaiki; paragraf **tiga aturan pengodean** ditambah di bawah tabel (satu tuturan satu kode; ayat = D bila bukti langsung, B bila penjamin *warrant*; tersurat/tersirat; bantahan klaim pihak lain = argumen mikro baru; visual yang menambah informasi dicatat terpisah). |
| 9 | K. Daftar Pustaka | 54 → **57 entri**: +Schuetz/Littlejohn & Foss (Kencana 2016), +Hitchcock & Verheij (2006), +Lewiński & Mohammed (2016); Henderson → Demirel Ucan & Henderson. Brockriede & Ehninger **tidak** masuk. |
| — | Catatan kaki | 81 → **112**, dinomori ulang otomatis menurut urutan kemunculan; cat. kaki 34 kini rujuk prakata (hlm. vii–viii) dengan data terbit lengkap; cat. kaki *rebuttal* lama dipersempit ke hlm. 93–94. |

**Tidak diubah:** judul, rumusan masalah, tujuan, manfaat, metodologi inti, 5 video, data pengamatan awal, Daftar Isi (nomor halaman masih *placeholder* lama).

**Audit:** 62 kalimat naratif baru, maksimum 15 kata, 0 pelanggaran. Catatan kaki 1–112 berurutan tanpa celah; tidak ada satu nomor dipakai dua kali. 15 penanda `[PERLU VERIFIKASI]` (12 di catatan kaki, 3 di Daftar Pustaka).

---

## BAGIAN 5: PERUBAHAN BERKAS LAIN

| Berkas | Perubahan |
| :--- | :--- |
| `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx` | Dibangun ulang dari `04` (112 *footnotes* Word asli, 4 tabel, 3 gambar). **Gambar 1.2 & Bagan 1.1 masih PNG lama** — lihat Bagian 6 butir 1. |
| `tools/make_diagram.ps1` | Gambar 1.2: kotak DATA, BACKING, REBUTTAL ditulis ulang (Rebuttal = kondisi pengecualian, bukan "membantah cocokologi"). Bagan 1.1: kanvas 1020 → 1130 px, **kotak "PAYUNG KEILMUAN: ILMU KOMUNIKASI"** disisipkan di antara objek dan pisau analisis; semua kotak di bawahnya digeser 110 px. |
| `tools/build_docx.py` | Tambah `png_size()` dan `cy_for()`: tinggi Bagan 1.1 di docx kini mengikuti rasio PNG asli (tidak gepeng saat tinggi kanvas berubah). |
| `01_HANDOFF_SEMPRO_KPI.md` | **Ditulis ulang total** (versi 9 Nov usang: "Tahap 3", 39 referensi, 24 footnotes, judul 14 kata, teori van Dijk). |
| `skills-lock.json` | Kini mencatat 13 skill; 8 yang tanpa catatan asal diberi `source: "unknown"` (tidak ditebak). |
| `00_MULAI_DI_AGEN_BARU.md` | Status terkini + baris tabel `01`, `04`, `12`, `Lock` diperbarui. |
| `claude_desktop_config.json` | **Disimpan** (keputusan Dito). |
| Berkas dihapus | **Tidak ada.** |

---

## BAGIAN 6: LANGKAH SELANJUTNYA (URUT)

1. **Di laptop (PowerShell, dari folder `SEMPRO YUK`):**
   ```powershell
   powershell -ExecutionPolicy Bypass -File tools/make_diagram.ps1
   python tools/build_docx.py
   ```
   Lalu buka docx, cek Gambar 1.2 (kotak Rebuttal baru) dan Bagan 1.1 (kotak payung).
2. **Foto 3 halaman buku** (Bagian 3) → kirim ke agen → ganti 15 `[PERLU VERIFIKASI]`.
3. **Buka repositori UIN** (Bagian 1 cara a/b) → baca 4 handle → putuskan klaim kebaruan.
4. **Tanya pembimbing:** payung "Teori Argumentasi + pisau analisis Toulmin"; gaya sitasi; kata "Model" di subbab.
5. Sisa lama: rujukan dosen FDIKOM `[PERLU VERIFIKASI FISIK]`; Daftar Isi nomor halaman; slide PPT Sempro; simulasi tanya-jawab.

---

## BAGIAN 7: BERKAS BARU DARI SESI INI

| Berkas | Isi |
| :--- | :--- |
| `12_LOG_SESI_12NOV2026_REVISI_TEORI_DAN_FOLDER.md` | File ini. |
| `01_HANDOFF_SEMPRO_KPI.md` (versi baru) | Otak proyek yang sudah selaras status 12 Nov. |

---

## BAGIAN 8: RONDE 2 (21.00 WIB) — REPOSITORI TERBUKA, KOREKSI SITASI, 2 ARTIKEL BARU

### 8.1 Repositori UIN Jakarta akhirnya terbaca (lewat browser bawaan Claude Desktop)

| Yang dicek | Hasil |
| :--- | :--- |
| Kata kunci "Toulmin", seluruh repositori | **17 item, semuanya FITK** (PBSI, PBI, Pendidikan Kimia/Biologi). **Nol dari FDIKOM.** URL: `https://repository.uinjkt.ac.id/dspace/simple-search?query=Toulmin` |
| Kata kunci "argumentasi", komunitas FDIKOM (`123456789/37`) | 91 hasil, semua kecocokan teks penuh (judul *framing*, retorika, strategi dakwah). Tidak ada analisis struktur argumentasi. |
| Handle 93402 Al-Farobi | ✅ FITK/PBI, 29 Jul 2026, pembimbing Alek, 21 skripsi; *claim* & *data/grounds* dominan — cocok dengan naskah. |
| Handle 53794 (Azmah 2020, tweet Fahri Hamzah), 69538 (Subuki 2018, fatwa MUI, artikel), 34210 (Noffitri 2017, esai SGA) | ✅ Semua FITK. |
| 9 handle di Daftar Pustaka (83193, 75104, 74860, 88990, 58368, 65756, 63255, 70392, 41254) | ✅ Semua hidup; judul, penulis, tahun, prodi cocok. |
| UIN Sunan Kalijaga eprint 70059 (Arkan), 60117 (Marhamah) | ✅ Cocok. |

**Dampak ke naskah:** paragraf sintesis Kajian Terdahulu kini memuat kalimat penelusuran repositori (17 karya, semua FITK) dengan catatan kaki URL + tanggal akses.

### 8.2 Koreksi sitasi (terverifikasi dari sumber asli)

| Sebelum | Sesudah | Sumber |
| :--- | :--- | :--- |
| Arbi, *Jurnal Dakwah dan Kemasyarakatan* 23(1) 2019: 1–20 | **Siti Sakhinah dan Armawati Arbi**, *Dakwah: Jurnal Kajian Dakwah dan Kemasyarakatan* 23(1), Des 2019, DOI `10.15408/dakwah.v23i1.13925`, halaman `[PERLU VERIFIKASI dari PDF]` (situs jurnal tidak menampilkan rentang halaman; repositori hanya "20 hlm") | journal.uinjkt.ac.id/index.php/dakwah/article/view/13925 |
| Syamaun, *Ittishal* 2 **no. 1** (2025); "argumen ber-*warrant* dan *backing* lebih meyakinkan jamaah" | **Vol. 2 No. 2**, hlm. 150–160, `https://ittishal.org/index.php/jkm/article/view/103`. Kalimat temuan diganti: 10 khutbah di 5 masjid Banda Aceh; Aristoteles + 5 elemen Toulmin (tanpa *rebuttal*); *logos* dominan lewat dalil naqli. | PDF ittishal.org (download/103/50) |
| Arkan 2024: "deskriptif kualitatif" | Analisis isi kualitatif + semiotika Ferdinand de Saussure | digilib.uin-suka 70059 |
| V5 "Tape Mengandung Alkohol, Halal atau Haram?" | Judul asli YouTube: **"Tape mengandung alkoho [sic], halal atau haram?"** (typo dari kreator) — diubah di Tabel 1.1, catatan kaki, pustaka, dan `make_diagram.ps1` | YouTube `seot2HTSCA8` |
| Harianto 2022 (tanpa volume) | *INTELEKSIA* 4, no. 1 (2022): 51–70, DOI `10.55372/inteleksiajpid.v4i1.221` | Metadata `citation_reference` di laman Hatta 2025 (bilhikmah.stidalhadid.ac.id/…/view/52) — **sumber sekunder; cocokkan saat PDF diunduh** |

### 8.3 Dua artikel baru di Kajian Terdahulu (no. 10 & 11; Demirel Ucan → no. 12)

* **Harianto (2022)** — Toulmin untuk penulisan artikel dakwah (*bil qalam*). Abstrak dari Consensus.
* **Uswatusolihah, Zaenab, Syafriani (2024)** — *Jurnal Dakwah Risalah* 35(2): 138–160, DOI `10.24014/jdr.v35i2.32713`; "Toulmin's argumentative rhetoric model" pada YouTube Buya Syakur & Buya Yahya. Abstrak dari Consensus.

Dengan ini artikel jurnal ≤5 tahun di Kajian Terdahulu = **5** (memenuhi Pedoman hlm. 31). Tabel 1.2 kini 12 baris. Daftar Pustaka **59 entri**, catatan kaki **115**, penanda `[PERLU VERIFIKASI]` **18**.

### 8.4 Data mentah 5 video (YouTube, 12 Nov 20.45 WIB)

| Kode | Durasi asli | Tanggal unggah asli | Tayangan 12 Nov |
| :--- | :--- | :--- | :--- |
| V1 `HcpfX82xOBQ` | 126 dtk ✅ | 2026-04-07 ✅ | 5.790.790 |
| V2 `q8DdVYMoock` | 130 dtk ✅ | 2026-06-20 ✅ | 3.269.086 |
| V3 `hklme0_LFdY` | 107 dtk ✅ | 2026-07-31 ✅ | 2.949.156 |
| V4 `GbMDZkMLy1A` | 101 dtk ✅ | 2026-10-08 ✅ | 2.235.978 |
| V5 `seot2HTSCA8` | 92 dtk ✅ | 2026-03-31 ✅ | 1.811.000 |

Angka Tabel 1.1 (9–11 Nov) tetap sah karena berlabel tanggal akses. **Perbarui sehari sebelum Sempro.** Judul asli V2/V4 memakai huruf kecil; V5 memuat typo "alkoho".

### 8.5 Preseden Toulmin di jurnal dakwah/KPI Indonesia (cara menjembatani)

| Peneliti | Lembaga / jurnal | Jembatan yang dipakai |
| :--- | :--- | :--- |
| Hatta 2025 | STID Al-Hadid, *Bil Hikmah: Jurnal KPI* 3(1): 45–66 | Komunikasi dakwah: pesan berstruktur argumen, bukan doktrin |
| Uswatusolihah dkk. 2024 | *Jurnal Dakwah Risalah* | "Toulmin's argumentative rhetoric model" → di bawah retorika |
| Syamaun 2025 | FDK UIN Ar-Raniry, *Ittishal* | Retorika Aristoteles + elemen Toulmin |
| Harianto 2022 | *INTELEKSIA* | Toulmin sebagai struktur pesan dakwah |
| Prayogi & Yulianto 2024 | *Bil Hikmah* 2(1): 211–228, DOI `10.55372/bilhikmahjkpi.v2i1.30` | Toulmin pada *siniar* — **belum dibaca, kandidat tambahan** |

---

## BAGIAN 9: PERBAIKAN FORMAT DOCX — KERTAS B5 (TEMUAN BESAR)

Pedoman FDIKOM 2024 **hlm. 39: "kertas HVS, ukurannya B5"**. `tools/build_docx.py` sejak awal memakai **A4** (`pgSz 11906×16838`). Diperbaiki 12 Nov 21.00:

| Perubahan | Rincian |
| :--- | :--- |
| Ukuran halaman | **B5 JIS 182×257 mm** (`10319×14571` twips). Catatan: pedoman tidak menyebut JIS/ISO; HVS B5 yang dijual di Indonesia umumnya 18,2×25,7 cm. Bila fakultas memakai ISO B5 (176×250), ubah ke `9978×14173`. |
| Margin | Tetap 4-3-3-3 cm. Bidang teks 11,2 cm. |
| Gambar | Lebar 3 gambar diikat ke `TEXT_WIDTH_EMU = 4.000.000`; tinggi mengikuti rasio PNG asli (`cy_for`). |
| Tabel | `make_table` kini memberi lebar kolom proporsional terhadap panjang isi (`tblGrid` + `tcW`, *fixed layout*), huruf isi 9 pt, margin sel dikecilkan. |
| Tabel 1.1 | Kolom URL dihapus (tautan ada di catatan kaki & pustaka); catatan sumber ditambah. |
| Bug pemisah Markdown | Regex pemisah `^:?-{2,}:?$` tidak mengenali `:-:` → Tabel 1.2 dan 1.4 selama ini memuat baris sampah `----`. Diperbaiki menjadi `^:?-+:?$`. |
| Hasil | 59 halaman B5, 115 *footnotes*, 4 tabel, 3 gambar; dicek visual (sampul, Tabel 1.1, 1.2, 1.4, H.1.a, Bagan 1.1). |

---

## BAGIAN 10: YANG HARUS DISIAPKAN DITO (JANGAN LUPA — URUT PRIORITAS)

| # | Bahan | Guna |
| :-: | :--- | :--- |
| 1 | **Foto 3 halaman** *Ensiklopedia Teori Komunikasi*: (a) awal entri *Argumentation Theories* s.d. hlm. 51 — cari *Brockriede, Ehninger, Toulmin*; (b) Kronologi 1955–1959; (c) halaman hak cipta (kota, penerbit, penerjemah, jilid, cetakan) | Menutup 10 penanda `[PERLU VERIFIKASI]` terpenting + kota terbit |
| 2 | **Unduh 3 PDF dari repositori UIN** → `referensi_fulltext/`: Heryanto 2016 (handle 58368), Arbi 2012 (41254), Prosiding Yakin dkk 2018 (63255) | Mengisi nomor halaman catatan kaki yang masih kosong |
| 3 | **Unduh PDF jurnal** → `referensi_fulltext/`: Hatta 2025 (bilhikmah …/view/52, ada tautan Google Drive di laman), Uswatusolihah 2024 (ejournal.uin-suska.ac.id/index.php/risalah/article/view/32713), Harianto 2022 (inteleksia.stidalhadid.ac.id, DOI …v4i1.221), Prayogi & Yulianto 2024, Sakhinah & Arbi 2019 (PDF di repositori 70392 → ambil rentang halaman) | Mengutip cara mereka menjembatani Toulmin; mengisi halaman |
| 4 | **Daftar buku yang dipegang fisik/PDF** dari: Moleong, Sugiyono, Creswell, Hendrikus, Abidin, Aziz, Ilaihi, Saputra, Amin, Omar, Munawwir, Jumroni, Pawito, Rakhmat, Soejono & Abdurrahman, Bandur, Abdussamad, Arifin, Aristoteles (Basabasi), Suyatno dkk. | Buku yang tidak dipegang = nomor halamannya belum pernah dicek siapa pun → beri `[PERLU VERIFIKASI]` atau ganti sumber |
| 5 | PDF Hitchcock & Verheij (2006) bab *Introduction*; Lewiński & Mohammed (2016) | Mengisi 4 catatan kaki `[PERLU VERIFIKASI]` |
| 6 | Artikel Brockriede & Ehninger (1960) lewat akses perpustakaan | Baru boleh masuk pustaka setelah dibaca |
| 7 | Tanyakan pembimbing: payung "Teori Argumentasi + pisau analisis Toulmin"; gaya sitasi; B5 JIS atau ISO | Keputusan di luar wewenang agen |

**Jawaban lisan siap pakai bila penguji menyoal 44% rujukan ≤5 tahun (pedoman 70%):** "Rujukan mutakhir saya sudah 25 dari 59, dan seluruh artikel jurnal kajian terdahulu terbit 2022–2026. Sisanya buku teks metodologi dan dakwah yang menjadi rujukan baku Prodi KPI, serta karya klasik Toulmin dan ensiklopedia Littlejohn & Foss. Pedoman hlm. 14 menoleransi karya klasik dan monumental. Saya siap mengganti buku metodologi dengan edisi terbaru bila Bapak/Ibu menyarankan."

### Status berkas akhir sesi (21.10 WIB)
`04` (115 catatan kaki, 59 pustaka, 18 `[PERLU VERIFIKASI]`) · docx B5 59 hlm · `tools/build_docx.py` (B5, tabel, gambar, bug pemisah) · `tools/make_diagram.ps1` (judul kotak hijau diperpendek, V5 [sic]) · `00`, `01`, `12`, `skills-lock.json`. **Jalankan lagi di laptop:** `make_diagram.ps1` lalu `build_docx.py`.

---

## BAGIAN 11: KEPUTUSAN GAYA PENULISAN (21.25 WIB) — ATURAN ≤15 KATA DICABUT, GAYA KPI DIPAKAI

### 11.1 Temuan (dibaca langsung dari repositori, bukan dari folder)
Tiga skripsi KPI 2025 dibaca utuh dari PDF repositori: Vicky Almahri Putri (handle 89137, *Retorika Dakwah Dialogika Ustaz Zainal Arifin Madzkur*), Mariya Ulfah Almunawaroh (88884, *Retorika Dakwah Ustadzah Rena dan Reni*), Farah Gita (88911, *Retorika Dakwah Gus Faiz TikTok*). Ditambah 6 skripsi di folder.

| Ukuran | Skripsi KPI (9 sampel) | Naskah Dito ronde 2 |
| :--- | :--- | :--- |
| Catatan kaki per halaman Bab I–II | 0,5–1,5; maksimal 4–6 per halaman | 1,9; **13** pada halaman H.1.a |
| Rata-rata kata per kalimat | 21–29 | ±11 |
| Menyebut buku pedoman di Landasan Teori | tidak pernah | ada |
| Menyebut asal disiplin ("filsuf/filsafat") pencetus teori | tidak pernah (0 dari 9), termasuk untuk Aristoteles | ada |
| Paragraf kritik/batas teori | tidak | ada |
| Pola buka teori | 1 kalimat asal-usul → definisi berantai "Menurut…" → elemen; 1 catatan kaki per paragraf | 1 kalimat = 1 catatan kaki |

**Putusan Dito:** kritik diterima. Jembatan Toulmin "benar isinya, salah kemasannya". Bukti untuk dosen tetap ada tetapi **dipindah ke catatan kaki**; badan teks menyatakan posisi secara **positif** ("termasuk rumpun teori argumentasi dalam tradisi retorika menurut Littlejohn & Foss"), bukan negatif ("bukan ilmu komunikasi").

### 11.2 Aturan baru (menggantikan aturan ≤15 kata dari 10 Nov)
1. Kalimat mengalir: **rata-rata ≤22 kata, maksimal 30 kata**.
2. **Catatan kaki berurutan ke sumber yang sama digabung** menjadi satu di akhir kalimat terakhir yang merujuknya.
3. Kalimat meta (rujukan ke buku pedoman di badan, pengakuan asal disiplin, "Lihat Juga", daftar bacaan lanjutan, kalimat penelusuran repositori) **turun ke catatan kaki** atau dibuang.
4. Target kepadatan: ≤2 catatan kaki per halaman rata-rata, ≤6 per halaman.
5. Pola subbab teori mengikuti sampel KPI: asal-usul 1 kalimat → definisi/rantai ahli → elemen → kalimat pemakaian.

### 11.3 Draf 3 sudah dibuat, belum ditulis ke naskah
`DRAF3_GAYA_KPI_LANDASAN_TEORI.md` (dikirim ke Dito lewat chat; salinan harus ditaruh di folder oleh agen berikutnya bila belum ada): H.1.a (2 paragraf jembatan + 6 elemen + paragraf *field*), H.1.b, paragraf sintesis Kajian Terdahulu. 41 kalimat, rata-rata 19 kata, maksimal 30; H.1 dari 36 catatan kaki menjadi 18. **Menunggu ACC Dito.** Setelah ACC, pola yang sama diterapkan ke Latar Belakang, Kajian Konseptual, Metodologi (target total ±65–70 catatan kaki), lalu `build_docx.py`.

### 11.4 Jawaban kalau dosen menolak Toulmin (rencana cadangan)
Skenario B: judul subbab menjadi "Teori Retorika", Toulmin diposisikan sebagai alat analisis unsur *logos* (preseden: Syamaun 2025, UIN Ar-Raniry). Rumusan masalah, 5 video, Tabel 1.3 tidak berubah. **Jangan** kembali ke van Dijk.
