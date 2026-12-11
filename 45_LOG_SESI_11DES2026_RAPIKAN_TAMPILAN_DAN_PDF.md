# 45 — LOG SESI 11 DESEMBER 2026 — RAPIKAN TAMPILAN, KATA YANG TIDAK PERLU, DAN PDF PRATINJAU

**Agen:** Claude (sesi chat lewat jembatan Claude Desktop). Ruang Git: `kerja/claude`, disimpan Dito dengan `SIMPAN_KE_GITHUB.bat` (nama AI: `claude`).
**Dasar pekerjaan:** Arahan Dito (11 Desember 2026, 12.06 WIB): periksa tampilan dan estetika proposal, buang kata yang tidak perlu (misalnya di catatan kaki), rapikan baris, laporkan, lalu buat PDF.
**Keadaan awal:** naskah `04` dan docx versi log `44`.

---

## 1. Cara Memeriksa

Docx diekspor ke PDF dengan LibreOffice dan seluruh 44 halaman dilihat sebagai gambar. Catatan kaki, keterangan tabel, dan kalimat pengantar dibaca ulang untuk mencari kata yang mengulang hal yang sudah tertulis di tempat lain.

## 2. Temuan Penting: Huruf Traditional Arabic Tidak Terpasang di Laptop Dito

Daftar `C:\Windows\Fonts` (dibaca atas izin Dito) tidak memuat Traditional Arabic, padahal huruf itu dipakai untuk kedua ayat dan simbol ﷺ. Akibatnya:
- Word di laptop Dito menampilkan ayat dengan huruf pengganti, dan pemeriksaan visual log `41` (LibreOffice) tidak mewakili tampilan Word.
- Huruf pengganti yang lebih tinggi membuat semua halaman sesudah ayat bergeser. Uji di ruang kerja Claude: dengan Amiri atau Noto Naskh Arabic, naskah menjadi 45 halaman dan Tabel 1.1 pindah halaman.

**Saran untuk Dito:** pasang *Arabic Supplemental Fonts* (Settings → System → Optional features → Add a feature → "Arabic Supplemental Fonts"). Paket resmi Windows ini memuat Traditional Arabic. Sesudah itu, buka docx di Word dan tekan Ctrl+A lalu F9 agar daftar isi diperbarui.

## 3. Perubahan pada `04_NASKAH_PROPOSAL_BARU.md` (Tepat 4 Baris)

Cadangan: `arsip_proposal_lama\04_NASKAH_PROPOSAL_BARU_sebelum_log45.md`.

| No | Lokasi | Sebelum | Sesudah | Alasan |
| :-: | :--- | :--- | :--- | :--- |
| 1 | C, paragraf objek | "…lima video `#BehindTheScience` di kanal…" | "…lima video **bertagar** `#BehindTheScience` di kanal…" | Baris pertama sangat renggang karena kata panjang tidak muat; kata "bertagar" (sudah dipakai di A) mengisi baris dan menjelaskan tanda `#`. |
| 2 | Tabel 1.1, kepala kolom | "Judul Video *YouTube Shorts* (`@agustinozulys730`)" | "Judul Video" | Nama kanal dan platform sudah ada di judul tabel dan baris sumber; kepala kolom kini dua baris, bukan tiga. |
| 3 | Catatan kaki `[^16]` | "Rincian dan tautan tiap video tercantum pada Tabel 1.1 dan Daftar Pustaka." | "Rincian tiap video tercantum pada Tabel 1.1." | Tautan memang di Daftar Pustaka; tidak perlu diberitahukan di catatan kaki. |
| 4 | Catatan kaki `[^20]` | "…2024), h. 8; uraian lengkap pada bagian Tinjauan Kajian Terdahulu." | "…2024), h. 8." | Kajian Terdahulu berada beberapa halaman sesudahnya; keterangan itu tidak menambah rujukan. |

## 4. Perubahan pada `tools/build_docx.py` (Tampilan)

Cadangan: `arsip_proposal_lama\build_docx_sebelum_log45.py`.

1. **Sampul:** tiga baris dipenggal di tempat yang wajar, tanpa kata yatim: "Diajukan untuk Memenuhi Salah Satu Syarat / Seminar Proposal Skripsi", "PROGRAM STUDI / KOMUNIKASI DAN PENYIARAN ISLAM", "UNIVERSITAS ISLAM NEGERI / SYARIF HIDAYATULLAH JAKARTA". Isi, huruf, dan ukuran tidak berubah.
2. **Tinggi baris ayat dikunci 28 pt** (`w:lineRule="exact"`, sama dengan tinggi baris sebelumnya). Halaman tidak lagi bergeser di komputer yang huruf Arabnya berbeda. Fungsi `make_p` diberi parameter `line_rule` (bawaan `"auto"`); bagian lain tidak berubah.
3. **Dicoba lalu dibatalkan:** menjaga kalimat pengantar berakhiran titik dua satu halaman dengan daftarnya. Hasilnya menambah satu halaman dan membuat D–E renggang, jadi dikembalikan.

## 5. Daftar Isi

`python tools/perbarui_daftar_isi.py` dijalankan ulang (cadangan `arsip_proposal_lama\toc_pages_sebelum_log45.json`). Empat nomor berubah karena catatan kaki `[^16]` dan `[^20]` lebih pendek: B. Identifikasi Masalah 8 → 7, H.1.b 21 → 20, I. Pernyataan Penelitian 25 → 24, J.5 27 → 26. Angka ini hitungan LibreOffice; di Word bisa berbeda satu halaman, jadi tetap perbarui dengan F9.

## 6. Hasil

- Docx: 44 halaman B5, 63 catatan kaki, 49 pustaka, 5 tabel, 3 gambar, 2 penanda `[PERLU VERIFIKASI]` (Hendrikus).
- Audit ulang: `cek_tabel_1_4.py` LULUS; `slop_check.py` 0.0; `humanizer-id` 46 pemicu, semuanya positif palsu yang sama dengan log `44`.
- **PDF pratinjau:** `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Pratinjau_11Des2026.pdf`. Dibuat dengan LibreOffice: Times New Roman diganti Liberation Serif (ukuran huruf sama, baris dan halaman identik), Traditional Arabic diganti Noto Naskh Arabic (dari `C:\Windows\Fonts`). **Ini pratinjau, bukan berkas cetak resmi.** Untuk dicetak atau diserahkan, ekspor PDF dari Word sesudah Traditional Arabic dipasang.

## 7. Diperiksa, Tidak Diubah

- Tautan panjang di Daftar Pustaka terpotong di tengah baris; ini wajar untuk tautan dan sudah rata kiri.
- Kolom judul Tabel 1.1 tetap sempit karena enam kolom lain berisi angka yang tidak boleh terpotong.
- Catatan kaki yang bersambung ke halaman berikutnya (misalnya `[^34]`, `[^54]`) adalah perilaku normal Word/LibreOffice.
- Tidak ditemukan kata pengisi lain di catatan kaki maupun badan teks; kalimat pengantar "sebagai berikut" dipertahankan karena pola baku proposal KPI.

## 8. Berkas yang Ditulis Sesi Ini

`04_NASKAH_PROPOSAL_BARU.md`, `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx`, `tools/build_docx.py`, `tools/toc_pages.json`, PDF pratinjau, empat cadangan di `arsip_proposal_lama\` (akhiran `sebelum_log45`), berkas ini, serta `00` dan `16` (Bagian Q). Tidak ada berkas yang dihapus.
