# 46 — LOG SESI 13 DESEMBER 2026 — PEMBARUAN BAHAN BELAJAR: DASAR METODOLOGI LEMBAR PENGODEAN

**Agen:** Antigravity (dengan terminal). Ruang Git: `kerja/antigravity` (didahului `git merge kerja/claude` secara *fast-forward* dari `c989cfe` ke `e65a49f` sesuai `ATURAN_GIT_DAN_RUANG_KERJA_AI.md` Bagian 3).
**Dasar pekerjaan:** Pertanyaan dan arahan Dito (13 Desember 2026, 18.58–19.08 WIB): menjelaskan asal-usul ide lembar pengodean, perbedaannya dengan membuat kuesioner kuantitatif dari nol, apakah pengodean sekadar mencocokkan kata kunci, contoh praktik karya ilmiah terdahulu, lalu memasukkan penjelasan itu ke `BELAJAR_SEMPRO\` dan membangun ulang halamannya.
**Keadaan naskah:** **`04_NASKAH_PROPOSAL_BARU.md` dan berkas `.docx`/`.pdf` proposal tidak diubah sama sekali** (tetap versi log `45`: 44 halaman B5, 63 catatan kaki, 49 pustaka, 5 tabel, 3 gambar, 2 penanda `[PERLU VERIFIKASI]` pada Hendrikus `[^45]` dan `[^49]`).

---

## 1. Sumber yang Diverifikasi di Folder untuk Materi Baru

1. `referensi_fulltext\Creswell_Creswell_2023_Research_Design_6ed.pdf` — **halaman cetak 211** (PDF hlm. 241), subbab *Predetermined Codes*: anjuran menyusun *qualitative codebook* (daftar kode, label, definisi, aturan kapan dipakai dan tidak dipakai, contoh kutipan) bagi peneliti kualitatif yang bertolak dari teori. Bukunya sudah ada di Daftar Pustaka no. 10 (tetapi h. 211 belum dikutip di J.6 naskah `04`, sehingga ditandai sebagai pegangan jawaban lisan `{l}`).
2. `referensi_fulltext\Toulmin_2003_The_Uses_of_Argument_djvu.txt` — Essay III, **h. 89–97**: pertanyaan penuntun Toulmin (*"What have you got to go on?"* h. 90; *"How do you get there?"* h. 90–91), peringatan bahwa tes tata bahasa saja tidak cukup (*"By grammatical tests alone, the distinction may appear far from clear"* h. 91), *warrant* tersirat (*"data are appealed to explicitly, warrants implicitly"* h. 92), *qualifier* & *rebuttal* sebagai kondisi pengecualian klaim sendiri (h. 93–94, 97), *backing* bergantung bidang (h. 96), dan argumen pendahulu (h. 90).
3. `referensi_fulltext\Guilfoyle_Hillier_Fancourt_2021_RSTE.pdf` — **PDF pracetak h. 6–9** (Daftar Pustaka no. 14): peneliti menyusun rubrik pengodean Toulmin sendiri dari literatur dan masukan pakar, lalu menyempurnakannya berulang melalui uji kesepakatan antarpengode (`α = 0,6870` lalu meningkat).
4. `referensi_fulltext\DemirelUcan_Henderson_2026_ScienceEducation.pdf` — **h. 21–23** (Daftar Pustaka no. 11): memakai pertanyaan penuntun untuk elemen Toulmin dalam argumen sains–agama (termasuk contoh doktrin *Tawhid* Islam sebagai *backing*).
5. `04_NASKAH_PROPOSAL_BARU.md` — J.6, Tabel 1.3, Tabel 1.4 (perbandingan kata `"Karena"` di 00:46 = D1 vs 01:52 = W3), J.8, dan Kajian Terdahulu no. 8 (Hatta 2025).
6. Pembanding literatur internasional tambahan (`Erduran, Simon, & Osborne 2004`; `Qin & Karabacak 2010`; `Hsieh & Shannon 2005`) ditandai jujur `{l}` dengan keterangan bahwa PDF penuhnya tidak ada di folder dan ketiganya tidak dikutip di naskah `04` (dipakai hanya sebagai wawasan lisan).

---

## 2. Perubahan pada `BELAJAR_SEMPRO\`

Cadangan versi lama disimpan di `BELAJAR_SEMPRO\arsip\` dengan akhiran `_versi_13Des_2026.md` (6 berkas).

| Berkas | Yang ditambahkan / diperbarui |
| :--- | :--- |
| `isi\10_mengode.md` | Subbagian baru **“Asal-usul lembar pengodean: kenapa beda dengan kuesioner kuantitatif?”** (analogi timbangan vs katalog perpustakaan, kotak `[!BANDING]`, tabel transparansi asal isi Tabel 1.3 & 4 aturan, prinsip fungsi logis vs kata kunci dengan contoh `"Karena"` di V1, 4 contoh karya ilmiah terdahulu, dan kotak peringatan 3 hal yang bikin pengodean janggal); plus **4 tanya-jawab dosen baru** di `## Kalau ditanya dosen` (otomatis masuk Simulasi Sidang). |
| `isi\09_metode.md` | Bagian `## J.6 Instrumen` diberi keterangan singkat dan tautan ke penjelasan *qualitative codebook* (`Creswell & Creswell 2023 h. 211`) di `#mengode`. |
| `isi\12_kuis.md` | Ditambah **3 soal kuis baru** (total 26 soal), **2 kartu hafalan istilah baru** (*Qualitative codebook*, *Predetermined codes*, total 47 kartu), dan pembaruan kartu `Creswell & Creswell (2023)` di tumpukan `Siapa bilang apa`. |
| `isi\15_istilah.md` | Ditambah 2 baris istilah (`*Qualitative codebook* {l}` dan `*Predetermined codes* {l}`) lengkap dengan contoh sehari-hari dan keterangan tidak tertulis di naskah `04`. |
| `isi\00_mulai.md` | `versi` dan `penutup` diselaraskan ke naskah `04` versi 11 Des 2026 (log `45`) dan pembaruan bahan belajar 13 Des 2026 (log `46`). |
| `00_BACA_DULU_CARA_PAKAI_DAN_UPDATE.md` | Ditambahkan baris riwayat 13 Des 2026 (log `46`) pada Bagian 9. |

---

## 3. Hasil Bangun Ulang dan Verifikasi

Perintah: `python BELAJAR_SEMPRO/bangun_halaman.py`
- `RUANG_BELAJAR_SEMPRO.html`: **16 bagian, 91 tanya-jawab, 26 soal kuis, 47 kartu, 11 kalimat latihan, 3 contoh diagram** — tanpa peringatan maupun galat.
- `CETAK_BELAJAR_SEMPRO.html`: selesai dibangun ulang.
- `CETAK_BELAJAR_SEMPRO.pdf`: selesai dibangun ulang (**2.088 KB, 67 halaman A4**).
- Pemeriksaan HTML hasil bangun: nol token mentah `{ok}`/`{k}`/`{l}`/`((...))` yang bocor; kotak perbandingan `<div class="timbang">` (*Kuesioner kuantitatif* vs *Lembar pengodean kualitatif*) dan keempat tanya-jawab baru tampil penuh.

**Catatan web publik:** Repo web `pradiktoo/ruang-belajar-sempro` belum disentuh. Bila Dito ingin halaman daring (`https://pradiktoo.github.io/ruang-belajar-sempro/`) ikut terbarui, klik dua kali `BELAJAR_SEMPRO\PASANG_KE_WEB.bat`.
