# BELAJAR_SEMPRO — Cara Pakai dan Cara Memperbarui

Dibuat 14 November 2026, 16.50 WIB, oleh Claude (sesi chat) atas arahan Dito (16.22 WIB): bahan belajar supaya Dito menguasai proposalnya sendiri dan bisa menjawab dosen dengan argumen yang berdasar rujukan. Folder ini khusus bahan belajar. **Bukan bagian naskah, dan tidak mengubah naskah.**

## 1. Isi folder

| Berkas | Fungsi |
| :--- | :--- |
| `RUANG_BELAJAR_SEMPRO.html` | Halaman belajar. Klik dua kali, terbuka di peramban. Semua isi ada di satu berkas ini. |
| `00_BACA_DULU_CARA_PAKAI_DAN_UPDATE.md` | Berkas ini. |

Halaman yang sama juga terbit sebagai artifact pribadi di claude.ai dengan nama "Ruang Belajar Sempro". Yang di folder ini adalah sumbernya. Bila halaman diperbarui, artifact diterbitkan ulang dari berkas ini.

## 2. Cara memakai (untuk Dito)

1. Buka `RUANG_BELAJAR_SEMPRO.html`. Tanpa internet halaman tetap jalan; hanya bentuk hurufnya yang berganti ke huruf bawaan.
2. Ikuti urutan di daftar isi kiri: Judul, Idealita, Realita, Masalah sampai manfaat, Kajian terdahulu, lalu Teori, Metode, dan Latihan mengode.
3. Di tiap bagian: baca **Bahasa akademik** dan **Bahasa sederhana**, jelaskan ulang dengan suaramu, tulis di kotak **Dengan bahasaku sendiri**, baru buka **Kalau ditanya dosen**.
4. Bagian 11 (Simulasi tanya-jawab) mengocok semua pertanyaan. Bagian 12 berisi kuis dan kartu hafalan.
5. Centang dan catatanmu tersimpan di peramban perangkat itu saja. Pindah peramban atau perangkat berarti mulai dari kosong.
6. Tombol **Dengarkan** memakai suara bawaan perangkat. Bila perangkat tidak punya suara bahasa Indonesia, tombolnya tidak aktif. Di Windows, suara bahasa Indonesia bisa ditambah lewat pengaturan bahasa; peramban Edge biasanya sudah menyediakannya.

## 3. Sumber isi

Halaman disusun dari **`04_NASKAH_PROPOSAL_BARU.md` versi 14 November 2026, 16.02 WIB** (59 catatan kaki, 44 pustaka, 5 tabel, 15 penanda `[PERLU VERIFIKASI]`). Bahan lain yang dipakai:

- `16` (arahan dan keputusan Dito), `05` (ontologi, epistemologi, aksiologi), `11` dan `riset_toulmin/` (posisi Toulmin), `21` (status tiap catatan kaki), `24` (letak buku di perpustakaan);
- `22_AUDIT`, `23`, `26`, `27`, `28_AUDIT` (titik lemah dan hal yang masih terbuka);
- `CATATAN_BELAJAR_PENGODEAN_DAN_KEABSAHAN_DATA.md` (isinya sudah masuk ke Bagian 9, 10, dan 11; berkas itu tidak diubah dan tidak dihapus);
- transkrip lima video, catatan podcast, `buku-pedoman-skripsi-1.md`, teks Toulmin (2003), tiga gambar `assets/panduan_*.jpg`.

Tiga jenis tanda di halaman:

| Tanda | Arti |
| :--- | :--- |
| sudah dicek (hijau) | Catatan kaki berstatus "Beres" di `21`, atau sumbernya ada di folder. |
| belum dicek ke buku (kuning) | Catatan kaki yang masih bertanda `[PERLU VERIFIKASI]` di naskah. |
| jawaban lisan (abu) | Tidak tertulis di naskah. Disusun dari catatan di folder untuk bekal menjawab. |

Yang perlu Dito tahu: kalimat di kotak **Bahasa sederhana**, contoh hujan di Bagian 6, tabel istilah retorika di Bagian 7, dan tiga soal latihan dari video V5 di Bagian 10 adalah susunan Claude untuk belajar. Semuanya diberi keterangan di halaman.

## 4. Peta bagian halaman ke bagian naskah

Bila satu bagian naskah berubah, bagian halaman di kolom kanan yang harus dicek.

| Bagian naskah `04` | Bagian halaman (id) |
| :--- | :--- |
| Sampul, judul | `judul`, `mulai` |
| A paragraf 1–4, catatan kaki 1–7 | `idealita` |
| A paragraf 5–akhir, catatan kaki 8–19, Tabel 1.1 | `realita` |
| B, C, D, E, F | `masalah`, tabel benang merah, `mulai` (peta dan tabel satu menit) |
| G, Tabel 1.2, catatan kaki 20–32 | `terdahulu`, kartu "Kajian terdahulu" |
| H.1.a, Gambar 1.2, catatan kaki 33–40 | `toulmin` |
| H.1.b, H.2, catatan kaki 41–52 | `retorika` |
| H.3, Bagan 1.1, I, catatan kaki 53 | `kerangka` |
| J.1–J.11, catatan kaki 54–59, Tabel 1.5 | `metode` |
| J.6, Tabel 1.3, Tabel 1.4 | `mengode`, daftar `LATIHAN`, contoh "Video V1" di diagram Toulmin |
| Catatan kaki dan Daftar Pustaka | `rujukan`, kartu "Siapa bilang apa", semua tanda status |
| Keputusan baru di `16`, temuan audit baru | daftar `QA`, `terbuka` |

Rumusan masalah, angka (tayangan, *subscriber*, 151 juta), dan nomor catatan kaki muncul di banyak tempat. Sesudah mengubah, cari angkanya di seluruh berkas.

## 5. Aturan memperbarui (untuk AI mana pun)

Berlaku bersama `16_ARAHAN_DITO_WAJIB_DIBACA.md` dan `ATURAN_GIT_DAN_RUANG_KERJA_AI.md`.

1. Jangan menyentuh naskah `04` dari pekerjaan ini. Halaman mengikuti naskah, bukan sebaliknya.
2. Sebelum mengubah `RUANG_BELAJAR_SEMPRO.html`, simpan salinan versi lama ke `BELAJAR_SEMPRO/arsip/` dengan akhiran tanggal. Jangan menghapus berkas.
3. Ubah hanya bagian yang kena. Tiap bagian diawali komentar `<!-- MODUL: nama | SUMBER: ... -->`.
4. Tanya-jawab dosen ada di **satu tempat**: daftar `QA` di skrip paling bawah. Huruf `m` menentukan bagian tempat pertanyaan itu muncul. Kuis ada di `KUIS`, kartu di `KARTU`, latihan di `LATIHAN`, contoh diagram di `TOULMIN_SET`.
5. Tanda status di daftar `QA` ditulis `{ok}`, `{k}`, `{l}`. Di badan halaman ditulis `<span class="st">`, `<span class="st k">`, `<span class="st l">`. Bila sebuah penanda `[PERLU VERIFIKASI]` sudah ditutup di naskah, ubah tandanya dari kuning ke hijau di semua tempat rujukan itu muncul, termasuk Bagian 13.
6. Jangan mengarang sitasi, halaman, atau kutipan. Setiap pernyataan harus bisa ditunjuk ke naskah atau berkas di folder. Yang bukan dari naskah diberi tanda "jawaban lisan".
7. Kotak **Bahasa akademik** mengikuti bunyi naskah. Kutipan transkrip harus sama dengan Tabel 1.4 atau transkrip.
8. Temuan jenis "bisa ditanya penguji" masuk ke daftar `QA` atau ke Bagian 14, bukan ke naskah (`16` H.15).
9. Sesudah mengubah: perbarui keterangan versi di tiga tempat (komentar paling atas berkas, baris versi di kotak hijau, kalimat penutup halaman), lalu isi tabel riwayat di bawah.
10. Uji halaman: buka di peramban, pastikan tidak ada galat, dan coba tanya-jawab, kuis, latihan, serta kartu.

## 6. Yang belum ada

- Slide presentasi Sempro.
- Video penjelasan dan rekaman suara. Saat ini suara hanya dari tombol Dengarkan.
- Bagian tentang format (kertas, margin, catatan kaki), karena itu urusan berkas docx, bukan penguasaan isi.

## 7. Riwayat

| Tanggal | Oleh | Naskah yang dipakai | Yang dikerjakan |
| :--- | :--- | :--- | :--- |
| 14 Nov 2026, 16.50 WIB | Claude (sesi chat) | `04` versi 14 Nov 16.02 | Versi pertama: 15 bagian, 81 tanya-jawab, 20 soal kuis, 41 kartu, 10 kalimat latihan. Temuan `28_AUDIT` sudah dimasukkan ke tanya-jawab dan Bagian 14. |
