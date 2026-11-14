# 37 — Log Sesi 14 November 2026 (21.14–21.18 WIB): Daftar Verifikasi `21` Diperbarui dan PDF-nya Dibangun Ulang

**Penulis berkas:** Claude (sesi chat tanpa terminal, lanjutan `34`).
**Arahan Dito (21.14):** kirim lagi berkas yang perlu ia verifikasi, diperbarui dulu.

Yang dimaksud saya baca sebagai `21_DAFTAR_59_CATATAN_KAKI_DAN_TAUTAN_UNDUH` (md dan PDF "untuk ditandai sendiri"). PDF-nya masih versi 13 November (`27` mencatat perlu dibuat ulang).

## 1. Yang dicek sebelum mengubah

| Yang dicek | Hasil |
| :--- | :--- |
| Jumlah catatan kaki di `04` (versi 14 Nov 19.49) | 59, sama dengan `21` |
| Penanda `[PERLU VERIFIKASI]` di `04` | 15: catatan kaki 1, 2, 5, 7, 35, 36, 38, 41, 42, 45, 46, 48, 49, 54, dan pustaka no. 33. Sama dengan `21` |
| Nomor halaman tiap baris `21` terhadap catatan kaki `04` | Cocok. Tidak ada baris yang perlu dibetulkan |
| Bagian B `21` | Masih menulis "pustaka no. 32"; sejak `33` nomornya 33 |

## 2. Yang berubah di `21` (md)

| Tempat | Sebelum | Sesudah |
| :--- | :--- | :--- |
| Judul dan pembuka | "diperbarui 13 November… PDF masih versi 13 November… daftar masih memakai hlm." | Tanggal 14 November 21.18; PDF dibangun dari md; hasil pencocokan dengan `04` |
| Seluruh berkas | "hlm." | "h." (mengikuti naskah, `16` J.4) |
| Bagian A (59 baris) | – | Isi tidak berubah selain singkatan halaman |
| Bagian B | Satu tabel: buku, yang difoto, menutup | **B.1**: ditambah halaman menurut naskah, tempat dan nomor panggil, serta hal yang dicocokkan di halaman hak cipta (semuanya dari `24` Bagian 3, 4, dan 8). "Pustaka no. 32" menjadi "no. 33". **B.2** (baru): empat hal bukan buku yang Dito cek sendiri, dari `33` Bagian 3 dan 6 serta `22_LOG` Bagian 7 |
| Bagian C | – | Isi tidak berubah selain singkatan halaman |

Tidak ada data baru yang dicari malam ini. Letak buku dan status katalog adalah bacaan `24` (14 Nov sekitar 16.00), bukan pengecekan ulang.

## 3. PDF

- `21_DAFTAR_59_CATATAN_KAKI_DAN_TAUTAN_UNDUH.pdf` dibangun ulang: 4 halaman A4 mendatar, 71 kotak centang (8 buku, 4 hal bukan buku, 59 catatan kaki), tautan bisa diklik, baris BELUM berlatar merah muda.
- Urutan di PDF: Bagian B, lalu A, lalu C.
- Skrip baru: `tools/buat_pdf_daftar_21.py`. Ia hanya membaca `21…md` dan menulis PDF; tidak menambah isi. Butuh `reportlab`. Skrip dijalankan di ruang kerja agen, **belum dicoba di laptop Dito**.
- Tampilan dicek dengan melihat gambar halaman 1, 2, dan 4.

## 4. Berkas

- Berubah: `21…md`, `21…pdf`, `00` (satu baris status, baris `21`, satu baris baru `37`).
- Baru: `37` (berkas ini), `tools/buat_pdf_daftar_21.py`.
- Arsip di `arsip_proposal_lama\`: `21…_versi_14Nov_sebelum_log37.md`, `21…_versi_13Nov_sebelum_log37.pdf`, `00…_versi_14Nov_sebelum_log37.md`.
- **Tidak disentuh:** `04`, docx, `16`, `24`, `BELAJAR_SEMPRO\`. Tidak ada berkas yang dihapus.

## 5. Yang masih di tangan Dito

Sama dengan `34` Bagian 5. Yang berkaitan dengan berkas ini: foto delapan buku (B.1), empat hal di B.2, dan keputusan catatan kaki 41.
