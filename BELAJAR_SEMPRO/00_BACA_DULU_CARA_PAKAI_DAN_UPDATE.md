# BELAJAR_SEMPRO — Cara Pakai dan Cara Mengubah

Folder ini berisi bahan belajar supaya Dito menguasai proposalnya sendiri dan bisa menjawab dosen dengan argumen yang berdasar rujukan. **Bukan bagian naskah, dan tidak mengubah naskah.**

Dua hal yang dijaga:

1. **Membuka halaman tidak butuh AI, akun, atau internet.** Klik dua kali `RUANG_BELAJAR_SEMPRO.html`. Halaman terbuka di Chrome atau Edge.
2. **Isi bisa diubah oleh AI mana pun atau oleh Dito sendiri.** Isinya berupa berkas teks Markdown biasa di folder `isi/`. Tidak ada yang terkunci ke satu AI.

## 1. Isi folder

| Berkas atau folder | Fungsi | Siapa yang mengubah |
| :--- | :--- | :--- |
| `RUANG_BELAJAR_SEMPRO.html` | Halaman belajar yang dibuka Dito. **Hasil bangun, jangan disunting langsung.** | Dibuat ulang oleh `bangun_halaman.py` |
| `CETAK_BELAJAR_SEMPRO.pdf` | **Versi cetak**, A4, siap dicetak atau dibaca di ponsel. Hasil bangun. | Dibuat ulang oleh `bangun_halaman.py` |
| `CETAK_BELAJAR_SEMPRO.html` | Versi cetak dalam bentuk halaman. Dipakai untuk membuat PDF di atas, atau dicetak sendiri dengan Ctrl+P. Hasil bangun. | Dibuat ulang oleh `bangun_halaman.py` |
| `isi/` | **Sumber isi.** Satu berkas `.md` untuk tiap bagian halaman. | AI mana pun, atau Dito |
| `PERBARUI_HALAMAN.bat` | Klik dua kali untuk membangun ulang halaman dari `isi/`. | Tidak perlu diubah |
| `PASANG_KE_WEB.bat` | Klik dua kali untuk mengirim halaman ke web (Bagian 2a). | Tidak perlu diubah |
| `bangun_halaman.py` | Skrip pembangun. Hanya memakai Python bawaan, tidak perlu memasang apa pun. | Hanya bila perlu jenis kotak baru |
| `mesin/kerangka.html` | Tampilan (warna, huruf, tata letak) dan mesin kuis untuk halaman layar. | Hanya bila tampilan mau diubah |
| `mesin/kerangka_cetak.html` | Tampilan versi cetak. | Hanya bila tampilan cetak mau diubah |
| `arsip/` | Versi lama sebelum diubah. | Ditambah, tidak dihapus |
| `00_BACA_DULU_CARA_PAKAI_DAN_UPDATE.md` | Berkas ini. | Diperbarui bila aturan berubah |

Polanya sama dengan naskah proposal: `04_NASKAH_PROPOSAL_BARU.md` adalah sumber dan docx dibangun darinya. Di sini `isi/*.md` adalah sumber, dan **satu kali bangun menghasilkan tiga berkas sekaligus**: halaman layar, versi cetak, dan PDF. Jadi ketiganya selalu sama isinya.

## 2. Cara memakai (untuk Dito)

1. Klik dua kali `RUANG_BELAJAR_SEMPRO.html`.
2. Ikuti urutan daftar isi di kiri: Judul, Idealita, Realita, Masalah sampai manfaat, Kajian terdahulu, lalu Teori, Metode, dan Latihan mengode.
3. Di tiap bagian: baca **Bahasa akademik** dan **Bahasa sederhana**, jelaskan ulang dengan suaramu, tulis di kotak **Dengan bahasaku sendiri**, baru buka **Kalau ditanya dosen**.
4. Bagian 11 mengocok semua pertanyaan. Bagian 12 berisi kuis dan kartu hafalan.
5. Centang dan catatanmu tersimpan di peramban perangkat itu saja.
6. Tombol **Dengarkan** memakai suara bawaan perangkat. Bila perangkat tidak punya suara bahasa Indonesia, tombolnya tidak aktif.

**Mencetak.** Buka `CETAK_BELAJAR_SEMPRO.pdf` lalu cetak, kertas A4. Di versi cetak, semua jawaban "Kalau ditanya dosen" sudah terbuka, kuis dan latihan diberi kunci jawaban, kartu hafalan menjadi tabel, dan kotak "Dengan bahasaku sendiri" menjadi ruang bergaris untuk ditulisi. Bila hanya butuh satu bagian, cetak rentang halamannya saja.

**Membaca di ponsel.** PDF yang sama bisa dibuka dari Google Drive di ponsel tanpa aplikasi tambahan.

PDF dibuat memakai Edge atau Chrome yang ada di komputer. Bila keduanya tidak ditemukan, skrip memberi tahu, dan versi cetak tetap bisa dicetak dengan membuka `CETAK_BELAJAR_SEMPRO.html` lalu menekan Ctrl+P.

Berkas di `isi/` juga bisa dibaca langsung sebagai teks, misalnya di ponsel atau di GitHub, tanpa membuka halamannya.

## 2a. Membuka dari perangkat mana pun (web)

Sejak 14 November 2026 halaman ini juga dipasang di internet, tanpa perlu akun Claude:

**https://pradiktoo.github.io/ruang-belajar-sempro/**

- Tempatnya repo umum `github.com/pradiktoo/ruang-belajar-sempro` (GitHub Pages, cabang `main`). Repo itu **terbuka untuk umum** dan hanya berisi halaman belajar (`index.html`) dan versi PDF-nya. Repo skripsi `sempro-kpi` tetap *private* dan tidak ikut.
- **Memperbarui web:** sesudah `PERBARUI_HALAMAN.bat`, klik dua kali `PASANG_KE_WEB.bat`. Skrip itu menyalin halaman ke repo umum dan mengirimnya. Ia bekerja di salinan terpisah (`%LOCALAPPDATA%\ruang-belajar-sempro-web`), tidak menyentuh folder `.git` milik `SEMPRO YUK`, dan tidak menghapus apa pun.
- Cara lain tanpa laptop: buka `github.com/pradiktoo/ruang-belajar-sempro`, pilih *Add file* lalu *Upload files*, unggah halaman dengan nama `index.html`.
- Centang dan catatan tetap tersimpan per perangkat.
- Bila halaman tidak mau lagi terbuka untuk umum: di GitHub, buka *Settings* repo itu, lalu matikan *Pages* atau ubah repo menjadi *private*.

## 3. Cara mengubah isi

### Jalur A — AI yang bisa mengubah berkas di folder (agen apa pun)

1. Baca berkas ini, `16_ARAHAN_DITO_WAJIB_DIBACA.md`, dan `ATURAN_GIT_DAN_RUANG_KERJA_AI.md`.
2. Ubah berkas yang kena di `isi/`. Peta berkasnya ada di Bagian 5.
3. Jalankan dari folder `SEMPRO YUK`:
   ```
   python BELAJAR_SEMPRO/bangun_halaman.py
   ```
4. Baca keluarannya. Ada tiga baris `Selesai`: halaman layar, versi cetak, dan PDF. `PERINGATAN` berarti ada yang perlu dilihat. `GAGAL` berarti halaman lama tidak diganti; pesannya menyebut berkas dan sebabnya.
5. Catat di tabel riwayat (Bagian 9) dan di log sesi.

AI yang tidak punya terminal cukup mengubah `isi/*.md`, lalu meminta Dito mengeklik dua kali `PERBARUI_HALAMAN.bat`.

### Jalur B — AI web yang tidak bisa menyentuh folder (ChatGPT, Gemini web, dan sejenisnya)

1. Dito mengunggah tiga berkas: berkas ini, berkas `isi/…md` yang mau diubah, dan `04_NASKAH_PROPOSAL_BARU.md`.
2. Dito menyalin kalimat ini ke AI tersebut:

   > Ini bahan belajar proposal skripsiku. Aturan penulisannya ada di berkas `00_BACA_DULU_CARA_PAKAI_DAN_UPDATE.md`, Bagian 4 dan 6. Sesuaikan berkas isi yang kuunggah dengan naskah `04` yang terbaru. Ubah hanya yang perlu. Jangan mengarang sitasi, halaman, atau kutipan. Kembalikan seluruh isi berkas itu dalam satu blok kode Markdown supaya bisa kusalin utuh.

3. Dito menempelkan hasilnya ke berkas yang sama di `isi/` (buka dengan Notepad), menyimpan, lalu mengeklik dua kali `PERBARUI_HALAMAN.bat`.

### Jalur C — Dito sendiri

Buka berkas di `isi/` dengan Notepad, ubah kalimatnya, simpan, lalu klik dua kali `PERBARUI_HALAMAN.bat`.

## 4. Aturan penulisan berkas isi

Tiap berkas diawali blok keterangan di antara dua baris `---`:

```
---
id: judul
menu: 1. Judul
kelompok: Kerangka utama
nomor: Bagian 1 · Kerangka utama
judul: Judul
sumber-naskah: Naskah: sampul
bahan: 04 sampul; Pedoman hlm. 11; berkas 05
tugas: Jelaskan judulmu kepada teman yang bukan anak KPI.
---
```

| Keterangan | Arti |
| :--- | :--- |
| `id` | Nama pendek bagian, huruf kecil tanpa spasi. **Jangan diganti**, karena dipakai tautan dan centang kemajuan. |
| `menu` | Tulisan di daftar isi. |
| `kelompok` | Judul kelompok di daftar isi. |
| `nomor`, `judul`, `sumber-naskah` | Kepala bagian. |
| `bahan` | Berkas dan bagian naskah yang menjadi dasar isi. Untuk pemeriksa, tidak tampil di halaman. |
| `tugas` | Perintah di kotak "Dengan bahasaku sendiri". |
| `jenis: pembuka` | Hanya di `00_mulai.md`. Berkas itu juga memuat `subjudul`, `pengantar`, `versi` (butirnya dipisah garis tegak), dan `penutup`. |

Urutan bagian mengikuti nama berkas (`00_`, `01_`, …). Bagian baru cukup dibuat sebagai berkas baru dengan `id` baru.

Sesudah blok keterangan, isinya Markdown biasa:

| Yang ditulis | Hasil |
| :--- | :--- |
| `## Judul` dan `### Judul` | Subjudul besar dan kecil |
| Paragraf, `- butir`, `1. butir`, tabel bergaris tegak | Seperti Markdown biasa. Satu butir ditulis satu baris. |
| `**tebal**`, `*miring*`, `` `kode` ``, `[teks](alamat)` | Seperti Markdown biasa. Istilah asing ditulis miring. |
| `{ok}` | Tanda hijau "sudah dicek" |
| `{k}` | Tanda kuning "belum dicek ke buku" |
| `{l}` | Tanda abu "jawaban lisan" |
| `((ck. 4, hlm. 133))` | Tulisan kecil abu untuk nomor catatan kaki dan halaman |
| `[C]` `[D]` `[W]` `[B]` `[Q]` `[R]` `[P]` | Kotak warna elemen Toulmin dan penyampaian |

Kotak khusus ditulis sebagai kutipan yang baris pertamanya `> [!JENIS]`:

| Jenis | Isi dan bentuknya |
| :--- | :--- |
| `> [!INTI]` | Ringkasan bahasa sederhana di awal bagian. Inilah yang dibacakan tombol Dengarkan. Satu per bagian. |
| `> [!AKADEMIK]` lalu `> [!SEDERHANA]` | Dua kotak berdampingan. Tulisan sesudah `]` menjadi label pengganti, misalnya `> [!AKADEMIK] Dasar aturannya`. |
| `> [!KARTU] Judul` | Kotak berjudul. |
| `> [!PERINGATAN]` | Kotak peringatan. |
| `> [!CATATAN]` | Tulisan kecil abu. |
| `> [!KUTIP]` | Kutipan. Baris `Keterangan: …` menjadi tulisan kecil di bawahnya. |
| `> [!LANGKAH]` | Daftar bernomor yang tampil sebagai rantai langkah. |
| `> [!ANGKA]` | Butir `- **151 juta** :: keterangan` menjadi kotak angka. |
| `> [!CORONG]` | Daftar bernomor `1. **Nama** :: keterangan` menjadi corong. |
| `> [!BANDING] kata tengah` | Dua sisi. Tiap sisi diawali baris `**Judul sisi**`. |
| `> [!PETA]` | Butir `- **Pertanyaan** :: keterangan`, di bawahnya butir menjorok `  - [**Nama**](#id) :: keterangan`. |
| `> [!POTONG]` | Tabel tiga kolom: potongan judul, peran, arti. |
| `> [!AYAT]` | Teks Arab. |
| `> [!CEKLIS]` | Butir `- [ ] teks :: keterangan` menjadi daftar centang. |
| `> [!WIDGET] nama` | Memasang alat interaktif: `diagram-toulmin`, `latihan`, `simulasi`, `kuis`, `kartu-hafalan`. |

Tanda `::` memisahkan teks utama dari keterangannya. Jenis kotak yang tidak dikenal tetap tampil sebagai kartu biasa dan skrip memberi peringatan.

Bagian yang dibaca sebagai data, bukan sebagai bacaan:

**Tanya-jawab dosen.** Di tiap berkas bagian, di bawah judul `## Kalau ditanya dosen`:

```
### T: Kenapa nama Toulmin tidak ada di judul?

Jawabannya, satu paragraf atau lebih.

Dasar: letak di naskah, nomor catatan kaki, dan tanda {ok}, {k}, atau {l}.
```

Pertanyaan itu tampil di bagiannya dan otomatis ikut dikocok di Simulasi. Pertanyaan umum ada di `11_sidang.md` di bawah `## Data: pertanyaan umum`.

**Kuis** (`12_kuis.md`, di bawah `## Data: kuis`): tepat satu pilihan bertanda `[x]`.

```
### S: Judulmu terdiri atas berapa kata?

- [ ] 14
- [x] 15

Penjelasan: Lima belas kata, tepat di batas pedoman.
```

**Kartu hafalan** (`12_kuis.md`, di bawah `## Data: kartu`): tiap tumpukan berupa `### Nama tumpukan` dan tabel `| Depan | Belakang |`.

**Latihan mengode** (`10_mengode.md`, di bawah `## Data: latihan`): tabel enam kolom. Kolom Kode diisi `C`, `D`, `W`, `B`, `Q`, `R`, atau `Argumen baru`.

**Contoh diagram Toulmin** (`06_toulmin.md`, di bawah `## Data: contoh diagram`): tiap contoh berupa `### Nama contoh` dan tabel `| Elemen | Isi |` dengan baris D, Q, C, W, B, R, Kalimat, Catatan.

Jangan memakai garis tegak di dalam sel tabel.

## 5. Peta berkas isi ke bagian naskah

Bila satu bagian naskah berubah, berkas di kolom kanan yang harus dicek.

| Bagian naskah `04` | Berkas isi |
| :--- | :--- |
| Sampul, judul | `01_judul.md`, `00_mulai.md` |
| A paragraf 1–4, catatan kaki 1–7 | `02_idealita.md` |
| A paragraf 5–akhir, catatan kaki 8–20, Tabel 1.1 | `03_realita.md` |
| B, C, D, E, F | `04_masalah.md`, `00_mulai.md` (peta dan tabel satu menit) |
| G, Tabel 1.2, catatan kaki 21–33 | `05_terdahulu.md`, kartu "Kajian terdahulu" di `12_kuis.md` |
| H.1.a, Gambar 1.2, catatan kaki 34–41 | `06_toulmin.md` |
| H.1.b, H.2, catatan kaki 42–53 | `07_retorika.md` |
| H.3, Bagan 1.1, I, catatan kaki 54 | `08_kerangka.md` |
| J.1–J.11, catatan kaki 55–60, Tabel 1.5 | `09_metode.md` |
| J.6, Tabel 1.3, Tabel 1.4 | `10_mengode.md`, contoh "Video V1" di `06_toulmin.md` |
| Catatan kaki dan Daftar Pustaka | `13_rujukan.md`, kartu "Siapa bilang apa" di `12_kuis.md`, semua tanda `{ok}` dan `{k}` |
| Keputusan baru di `16`, temuan audit baru | tanya-jawab di berkas bagiannya, `14_terbuka.md` |
| Istilah baru | `15_istilah.md` |

Rumusan masalah, angka (tayangan, *subscriber*, 151 juta), dan nomor catatan kaki muncul di banyak berkas. Sesudah mengubah, cari angkanya di seluruh folder `isi/` dan di `12_kuis.md`.

## 6. Aturan isi (untuk siapa pun yang mengubah)

Berlaku bersama `16_ARAHAN_DITO_WAJIB_DIBACA.md`.

1. Jangan menyentuh naskah `04` dari pekerjaan ini. Bahan belajar mengikuti naskah, bukan sebaliknya.
2. Jangan mengarang sitasi, halaman, atau kutipan. Setiap pernyataan harus bisa ditunjuk ke naskah atau berkas di folder `SEMPRO YUK`.
3. Kotak `[!AKADEMIK]` mengikuti bunyi naskah. Kutipan transkrip harus sama dengan Tabel 1.4 atau transkrip.
4. Tanda status mengikuti `21_DAFTAR_59_CATATAN_KAKI…`: `{ok}` untuk catatan kaki "Beres", `{k}` untuk yang masih bertanda `[PERLU VERIFIKASI]` di naskah. Bila sebuah penanda sudah ditutup di naskah, ganti `{k}` menjadi `{ok}` di semua tempat rujukan itu muncul, termasuk `13_rujukan.md`.
5. Yang tidak tertulis di naskah diberi tanda `{l}` dan disebut asalnya.
6. Temuan jenis "bisa ditanya penguji" masuk ke tanya-jawab atau `14_terbuka.md`, bukan ke naskah (`16` H.15).
7. Bahasa sederhana tetap bahasa Indonesia yang rapi: kalimat pendek, tanpa istilah yang belum dijelaskan.
8. Sebelum mengubah berkas `isi/`, simpan salinan versi lamanya ke `arsip/` dengan akhiran tanggal bila perubahannya besar. Jangan menghapus berkas.
9. **Contoh sehari-hari dulu, baru istilahnya** (arahan Dito 14 Nov 21.41). Tiap istilah atau langkah yang sulit dijelaskan dengan perumpamaan dari hidup sehari-hari, seperti "kata rem" untuk modalitas atau "kata BMKG" untuk sudut pandang. Perumpamaan diberi tanda `{l}` dan keterangan "buatan untuk belajar". Polanya ada di `06_toulmin.md` (kotak "Kata rem dan kata siapa") dan `15_istilah.md` (kolom contoh).
10. Sesudah mengubah: sesuaikan `versi` dan `penutup` di `00_mulai.md`, bangun ulang halaman, buka di peramban, dan isi tabel riwayat.

## 7. Sumber isi versi pertama

Disusun dari **`04_NASKAH_PROPOSAL_BARU.md` versi 14 November 2026, 16.02 WIB** (59 catatan kaki, 44 pustaka, 5 tabel, 15 penanda `[PERLU VERIFIKASI]`). Bahan lain: `16`, `05`, `11` dan `riset_toulmin/`, `21`, `24`, `22_AUDIT`, `23`, `26`, `27`, `28_AUDIT`, `CATATAN_BELAJAR_PENGODEAN_DAN_KEABSAHAN_DATA.md` (isinya sudah masuk ke bagian 9, 10, dan 11; berkas itu tidak diubah), transkrip lima video, catatan podcast, buku pedoman, teks Toulmin (2003), dan tiga gambar `assets/panduan_*.jpg`.

Yang bukan dari naskah dan diberi keterangan di halaman: semua kalimat "Bahasa sederhana", contoh hujan di bagian 6, tabel istilah retorika di bagian 7, rangkaian "proposal dalam satu menit", dan tiga soal latihan dari video V5.

## 8. Yang belum ada

- Slide presentasi Sempro.
- Video penjelasan dan rekaman suara. Saat ini suara hanya dari tombol Dengarkan.
- (Sudah ada sejak 14 November 22.30: alamat web, lihat Bagian 2a.)

## 9. Riwayat

| Tanggal | Oleh | Naskah yang dipakai | Yang dikerjakan |
| :--- | :--- | :--- | :--- |
| 14 Nov 2026, 16.50 WIB | Claude (sesi chat) | `04` versi 14 Nov 16.02 | Versi pertama: satu berkas HTML, 15 bagian, 81 tanya-jawab, 20 soal kuis, 41 kartu, 10 kalimat latihan. |
| 14 Nov 2026, 17.50 WIB | Claude (sesi chat) | sama | Atas arahan Dito: isi dipindah ke `isi/*.md` supaya bisa diubah AI mana pun; ditambah `bangun_halaman.py`, `mesin/kerangka.html`, dan `PERBARUI_HALAMAN.bat`. Isi tidak berubah; halaman hasil bangun dicocokkan dengan versi pertama bagian demi bagian. Versi pertama disimpan di `arsip/`. |
| 14 Nov 2026, 18.15 WIB | Claude (sesi chat) | sama | Atas arahan Dito: ditambah versi cetak. `bangun_halaman.py` kini juga membuat `CETAK_BELAJAR_SEMPRO.html` dan `CETAK_BELAJAR_SEMPRO.pdf` (58 halaman A4). Isi tidak berubah. |
| 14 Nov 2026, 19.50 dan 21.25 WIB | Claude (sesi chat) | `04` versi 14 Nov 21.25 | Mengikuti naskah (log `33`): `09`, `10`, `14` disesuaikan dengan Tabel 1.4 tiga argumen, unsur penyampaian, dan contoh modalitas. Halaman belum dibangun ulang saat itu. |
| 14 Nov 2026, 21.55 WIB | Claude (sesi chat) | sama | Atas arahan Dito 21.41: penjelasan dengan contoh sehari-hari. `06`: tabel enam elemen dengan contoh hujan, kotak "kata rem dan kata siapa", contoh diagram V1 menjadi argumen ketiga, dua kalimat disesuaikan dengan naskah. `10`: "Tabel 1.4 dijelaskan dari nol", kotak kata rem, tiga tanya-jawab baru. `12`: tiga soal kuis baru. `15`: kolom "Contoh sehari-hari" untuk 42 istilah. Aturan isi butir 9 ditambah. Versi sebelumnya ada di `arsip/` berakhiran `versi_14Nov_2141`. |
| 14 Nov 2026, 22.20 WIB | Claude (sesi chat) | sama | Atas arahan Dito 22.07: hal baru dari sesi lain (berkas `34`, `35`) dimasukkan. `06`: "Tiga kacamata untuk video yang sama" dan tiga tanya-jawab (kenapa Toulmin belum dipakai di KPI, kenapa bukan van Dijk, beda dengan skripsi yang menguraikan *logos*). `14`: satu butir dibetulkan, empat butir keputusan ditambah. Semua bertanda jawaban lisan; angka dari `35` belum dicek ulang. |
| 14 Nov 2026, 22.30 WIB | Claude (sesi chat) | sama | Atas pilihan Dito (GitHub Pages): repo umum `pradiktoo/ruang-belajar-sempro` dibuat lewat browser Claude Desktop, Pages diaktifkan dari `main`, dan `PASANG_KE_WEB.bat` ditambahkan. Skrip itu belum pernah dijalankan saat baris ini ditulis. |
| 14 Nov 2026, 23.54 WIB | Claude (sesi chat) | `04` versi 14 Nov 23.54 | Mengikuti naskah (log `38`): satu catatan kaki baru (nomor 19), sehingga semua nomor catatan kaki 19 ke atas di berkas isi naik satu. `03`: butir 7 mengikuti kalimat *logos* yang baru. `06`: dua kalimat dasar jawaban. `07`: arti penyampaian lisan; daftar unsur yang masih “intonasi, jeda, dan gestur” dibetulkan. `13`: jumlah catatan kaki dan pustaka, satu baris baru (Afifah; Pramesti). `14`: satu butir selesai dibuang, tiga butir disesuaikan. `00`: baris versi. Versi sebelumnya ada di `arsip/` berakhiran `versi_14Nov_2354`. |
| 11 Des 2026 | Antigravity | `04` versi 11 Des 2026 | Mengikuti naskah (log `42`): empat penanda Schuetz (`38`, `39`, `41`, pustaka no. `35`) ditutup dengan verifikasi visual langsung PDF *Encyclopedia of Communication Theory* (SAGE, 2009). `00`, `06`, `12`, `13`, `14` diselaraskan (tanda `{k}` → `{ok}`, sisa 4 penanda pada 3 buku fisik), lalu halaman layar, versi cetak, dan PDF dibangun ulang. |
| 11 Des 2026 (log `43`) | Antigravity | `04` versi 11 Des 2026 (log `43`) | Mengikuti naskah (log `43`): dua penanda Munawwir (`1`, h. 406–407) dan Aristoteles Basabasi (`44`, h. 19) ditutup dengan verifikasi visual PDF di `referensi_fulltext\`. `00`, `02`, `07`, `13`, `14` diselaraskan (sisa 2 penanda pada 1 buku fisik Hendrikus), lalu halaman layar, versi cetak, dan PDF dibangun ulang. |
| 13 Des 2026 (log `46`) | Antigravity | `04` versi 11 Des 2026 (log `45`; tidak diubah) | Atas permintaan Dito: penambahan penjelasan dasar metodologi lembar pengodean (*qualitative codebook* & *predetermined codes*, Creswell & Creswell 2023 h. 211), perbedaannya dengan kuesioner kuantitatif, transparansi asal Tabel 1.3 & 4 aturan (Toulmin 2003 h. 89–97 vs adaptasi), prinsip fungsi logis vs kata kunci (h. 91), contoh pengodean Toulmin di karya terdahulu (Guilfoyle dkk. 2023, Demirel Ucan & Henderson 2026, Hatta 2025, plus pembanding lisan), serta 4 tanya-jawab baru di `10`, tautan di `09`, 3 soal kuis & 2 kartu di `12`, 2 istilah di `15`, dan pembaruan `00`. Versi lama diarsipkan di `arsip/` berakhiran `versi_13Des_2026`. |
