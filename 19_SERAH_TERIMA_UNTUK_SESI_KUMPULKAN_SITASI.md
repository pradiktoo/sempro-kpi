# 19 — Serah Terima untuk Sesi Berikut: Mengumpulkan Sitasi (13 November 2026, 02.30 WIB)

Ringkasan hal penting dari sesi 13 Nov 00.41–02.30. Rinciannya ada di `17` dan `18`; arahan Dito di `16` (baca dulu, terutama Bagian H).

## 1. Berkas yang berlaku

- **Naskah:** `04_NASKAH_PROPOSAL_BARU.md` — 59 catatan kaki, 45 pustaka (33 terbit 2021–2026 = 73,3%), 5 tabel, 3 gambar, **18 penanda `[PERLU VERIFIKASI]`**.
- **Docx:** `Proposal_Skripsi_Moch_Pradikto_Satria_Ramadhan_Baru.docx`. Berkas yang Dito namai **NGETES4.docx identik byte demi byte** dengan docx ini (dicek dengan md5 pada 02.20). 41 halaman menurut LibreOffice; Word menghitung 42. Saat Word bertanya "perbarui field?", jawab Yes.
- Docx **bukan** naskah siap cetak: 18 penanda masih ada dan tidak boleh terbawa ke Sempro (`16` C.4).

## 2. Tugas sesi berikut: menutup 18 penanda

Semua penanda yang tersisa butuh bukti dari buku fisik; tidak ada yang bisa ditutup dari internet.

| Catatan kaki | Sumber | Yang dicari |
|---|---|---|
| 1 | Munawwir, *Kamus Al-Munawwir* (1997) | entri *da'a*; halaman 406 pinjaman dari skripsi lain |
| 2, 48 | Aziz, *Ilmu Dakwah* (Edisi Revisi 2019) | definisi dakwah (naskah: hlm. 5) |
| 5 | idem | *bil-hikmah* dan *mujadalah* (naskah: hlm. 38) |
| 7, 45 | Arbi, *Psikologi Komunikasi dan Tabligh* (2012) | *qaulan sadida*, *qaulan baligha*; halaman kosong |
| 35 + pustaka no. 32 | *Ensiklopedia Teori Komunikasi* Jilid 1 (Kencana, 2016) | kota terbit dari halaman hak cipta |
| 36, 38 | idem, entri "Argumentation Theories" (Schuetz) | halaman paragraf Brockriede–Ehninger dan kalimat batas diagram (sebelum hlm. 54) |
| 41 | Aristoteles, *Retorika* (Basabasi 2018) | definisi retorika (naskah: hlm. 17) |
| 42 | Hendrikus, *Retorika* (2009) | definisi retorika, *monologika* (naskah: hlm. 14–16) |
| 46 | idem | teknik penyampaian (naskah: hlm. 61–65) |
| 49 | Ilaihi, *Komunikasi Dakwah* (2010) | enam unsur dakwah (naskah: hlm. 19–20) |
| 54 | Jumroni, *Metode-Metode Penelitian Komunikasi* (2006) | paradigma konstruktivisme (naskah: hlm. 28) |
| 55, 57 | Sugiyono (2015) | peneliti sebagai instrumen; meningkatkan ketekunan; halaman kosong |
| 56 | Abdussamad (2021) | model Miles dan Huberman (naskah: hlm. 178) |

Cara yang jujur (`16` Bagian C): halaman hanya diisi dari foto Dito atau dari PDF buku yang dibaca langsung. Jangan meminjam halaman dari skripsi orang dan jangan menebak. Yang patut dicoba sebelum menunggu foto: Abdussamad (2021) terbit sebagai e-book terbuka; buku lain mungkin ada pindaian resmi di perpustakaan digital. Bila sebuah buku tidak bisa dibuka, pilihannya mengganti sumber yang bisa dibaca atau membuang kalimatnya, **dengan persetujuan Dito** dan tanpa menjatuhkan porsi 70% di bawah batas.

Bahan yang masih dibutuhkan dari Dito: foto halaman di atas (halaman isi dengan nomor terlihat, plus halaman hak cipta) dan tangkapan layar jumlah *subscriber* ke `assets/bukti/` (folder itu belum ada).

## 3. Alat yang terbukti jalan di sesi ini

- Folder `SEMPRO YUK` dibaca dan ditulis lewat penghubung komputer; agen **tidak bisa menghapus** berkas dan tidak punya terminal di laptop. Build docx dijalankan di ruang kerja agen: salin `04`, `tools/`, `assets/`, lalu `python tools/perbarui_daftar_isi.py`.
- Consensus jalan. Browser bawaan Claude Desktop membuka `repository.uinjkt.ac.id`, `quran.kemenag.go.id`, `api.crossref.org`, `doi.org`, `digilib.uin-suka.ac.id`, `ittishal.org`, YouTube. Situs `sc.upt.ro` ditolak browser (pakai alat pengambil web).
- Cek metadata jurnal paling cepat lewat Crossref: `https://api.crossref.org/works?filter=doi:<DOI>,doi:<DOI>&select=DOI,title,volume,issue,page,published-print,published-online,author`.
- Skill wajib: `humanizer-id/scripts/audit.py --preset akademik` (terakhir 17 temuan, semuanya positif palsu atau temuan lama) dan `unslop-academic-writing/scripts/slop_check.py` (0,0).

## 4. Yang sudah beres, jangan dibongkar

- Lima perbaikan atas protes Dito (kalimat pedoman di badan teks, klaim FITK/FDIKOM, dua redaksi H.1.a, kalimat Saputra).
- Tujuh penanda jurnal dan ayat; ayat merujuk situs Qur'an Kemenag.
- Semua DOI dan tautan pustaka sudah dicek ke Crossref atau laman aslinya; Sharma, Khoiri dan Sulthoni, Guilfoyle dkk., Uswatussolihah dkk. sudah dibetulkan. DOI Saputra belum aktif, jadi pustakanya memakai URL jurnal.
- Tabel 1.4: dua argumen berantai dari V1 (C1, D1, W1, Q1; C2, D2, W2, B2, Q2).
- Gambar 1.2 dan Bagan 1.1 dibuat `tools/buat_gambar_teori.py`. `tools/make_diagram.ps1` sudah dipangkas dan hanya membuat Gambar 1.1.

## 5. Aturan yang lahir di sesi ini (lengkapnya `16` Bagian H)

1. Jangan membawa pedoman, fakultas, atau UIN di badan teks sebagai pembenaran; jangan membandingkan fakultas; jangan "X juga memakai…".
2. Ubah hanya yang disetujui Dito; buktikan dengan perbandingan sebelum–sesudah.
3. **Aturan berhenti (H.15):** ulasan AI lain hanya mengubah naskah bila menunjukkan kesalahan yang bisa dicek. Temuan "bisa ditanya penguji" masuk `CATATAN_BELAJAR_PENGODEAN_DAN_KEABSAHAN_DATA.md`, bukan naskah.
4. Dito sedang lelah dengan putaran revisi. Sesi berikut: kerjakan sitasi, laporkan singkat, jangan membuka daftar audit baru.

## 6. Menunggu Dito atau dosen (bukan tugas sesi sitasi)

- Dito menonton V1 untuk mencocokkan Tabel 1.4 dan memilih B2: *maqasid syariah* (00:13, yang sekarang) atau "Kita taat karena yakin Allah Maha Tahu" (01:54).
- Tanya Pak Fanshoby: istilah "Sanggahan" atau "Pengecualian"; boleh tidaknya "triangulasi teori"; dasar jeda dua minggu; ejaan nama beliau di sampul.
- Delapan butir audit sedang/ringan di `17` Bagian 6 (nomor 6, 7, 11, 12, 13, 14, 16, 18) sengaja tidak dikerjakan.

## 7. Kalimat pembuka yang bisa ditempel Dito di sesi baru

> Lanjutan proyek Sempro (folder `C:\Users\Hype AMD\Desktop\SEMPRO YUK`). Baca `16_ARAHAN_DITO_WAJIB_DIBACA.md`, lalu `19_SERAH_TERIMA_UNTUK_SESI_KUMPULKAN_SITASI.md`. Tugas: tutup 18 penanda `[PERLU VERIFIKASI]` di `04` sesuai tabel di `19` Bagian 2. Cari dulu sumber yang bisa dibaca langsung; untuk yang butuh buku fisik, beri aku daftar foto. Jangan mengubah bagian lain, jangan membuat daftar audit baru. Tunjukkan draf sebelum menulis, bangun docx, kirim .docx, catat ke log `20`.
