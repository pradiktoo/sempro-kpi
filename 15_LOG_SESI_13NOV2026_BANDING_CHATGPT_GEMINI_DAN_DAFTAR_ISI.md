# 15 — Log Sesi 13 November 2026 (00.10–01.00 WIB): Perbandingan ChatGPT/Gemini, Perbaikan Daftar Isi, dan Revisi Metodologi

Lanjutan dari `14_LOG_SESI_12NOV2026_TULIS_ULANG_GAYA_KPI.md`. Bagian 1–5 ditulis 00.40 (naskah belum diubah). **Bagian 6–9 ditulis 01.00: naskah `04` diubah atas arahan Dito "langsung eksekusi".**

## 1. Yang terjadi

Dito menguji dua berkas ke ChatGPT lalu Gemini:

- `new2` = versi lama buatan Antigravity (A4, 81 catatan kaki, "grand theory", "lebih dari 150 ribu").
- `NGETES2` = hasil tulis ulang 12 Nov 22.45 (B5, 59 catatan kaki). Ini sama dengan `Proposal_Skripsi_..._Baru.docx`.

## 2. Klaim Gemini yang dicek ke berkas

| Klaim Gemini | Hasil cek | Tindak lanjut |
|---|---|---|
| Nomor halaman daftar isi `NGETES2` kacau (1, 7, 14) | **Benar.** Angka itu angka sementara di builder; baru benar bila Word memperbarui field | **Sudah diperbaiki** (Bagian 3) |
| Daftar Tabel/Gambar tercantum di daftar isi tetapi halamannya tidak ada | **Benar** | **Sudah diperbaiki**: dua baris itu dibuang. Pedoman (Bab III, butir Daftar Tabel dan Daftar Gambar) baru memintanya bila tabel/gambar lebih dari lima; naskah punya tiga dan tiga |
| Empat penanda verifikasi di Daftar Pustaka | Benar (Băiaș, Marwantika, Pappas, Schuetz) | Menunggu bahan dari Dito (lihat `12` Bagian 10 dan `14`) |
| Tidak ada jadwal penelitian | Benar | Menunggu keputusan Dito; pedoman tidak mewajibkan tabel jadwal |
| Rujukan dosen FDIKOM tinggal Arbi dan Jumroni | Benar | Menunggu keputusan Dito (Bagian 4) |
| Sampul "Dosen Pengampu" tidak cocok untuk Sempro | Gemini tidak tahu konteks; Dito sendiri yang meminta nama dosen di sampul | Tetap, kecuali Dito memutuskan lain |
| Kota terbit ensiklopedia tinggal diisi "Jakarta: Kencana, 2016" | **Jangan diisi dari tebakan.** Tunggu foto halaman hak cipta | Menunggu foto |
| Definisi *rebuttal*, jembatan Schuetz, tiga aturan pengodean, pernyataan penelitian, keabsahan data `NGETES2` lebih kuat | Sesuai isi berkas | Dipertahankan |

## 3. Perbaikan daftar isi (sudah dikerjakan)

Sebab: builder lama mengambil nomor halaman dari tabel "DAFTAR ISI" yang diketik tangan di awal naskah. Naskah hasil tulis ulang tidak punya tabel itu, sehingga builder mengisi angka cadangan 1/7/14.

Perubahan:

1. `tools/perbarui_daftar_isi.py` (baru): membangun docx, menghitung halaman tiap judul, menyimpannya ke `tools/toc_pages.json`, lalu membangun ulang. Butuh LibreOffice dan pdftotext; di laptop tanpa keduanya, skrip hanya menjalankan build biasa.
2. `tools/build_docx.py`: membaca `tools/toc_pages.json`; tab titik-titik daftar isi disesuaikan lebar teks B5 (6340, sebelumnya 7930 = ukuran A4); baris DAFTAR TABEL/DAFTAR GAMBAR hanya muncul bila halamannya dibuat.
3. Docx dibangun ulang: 38 halaman, 59 catatan kaki, daftar isi 36 judul dengan halaman yang cocok dengan isi (dicek pada G = 10, H = 17, I = 23, K = 29).

Catatan: nomor dihitung dengan LibreOffice. Word bisa bergeser satu halaman pada beberapa judul. Saat Word bertanya "perbarui field?", jawab **Yes**, lalu simpan. Setiap kali naskah `04` berubah, `toc_pages.json` harus dihitung ulang.

## 4. Keputusan yang menunggu Dito

1. **Rujukan dosen FDIKOM.** Daftar pustaka sekarang 42 entri, 30 terbit 2021–2026 (71,4%). Satu buku lama tambahan saja menurunkannya ke 69,8%. Dari versi lama, yang terbit 2021 ke atas hanya Humeira & Ramadhan (2022) dan Musyarrofah & Nasution (2021); Heryanto (2016), Ismail (2012), Moleong (2009), Creswell (2009), Rakhmat (2005), Pawito (2007) terbit lama. Semua dibuang pada 12 Nov karena halamannya dipinjam dari catatan kaki skripsi lain atau tidak mendukung kalimat yang ditempelinya (`13`, K1 dan K2).
2. **Jadwal penelitian**: dikembalikan sebagai tabel atau tidak.
3. **Keabsahan data**: tambah istilah triangulasi teori dan pengodean ulang berselang waktu.
4. **Contoh kalimat per kode** di lembar pengodean (dari transkrip V1).
5. Tiga pertanyaan lama: ejaan nama dosen di sampul; "didiskusikan dengan dosen pembimbing"; lembar pengodean.

## 5. Pelajaran

- ChatGPT berganti putusan tiga kali (new2 menang → NGETES2 menang → setuju Gemini) tanpa membaca ulang berkas. Putusan dan skor AI tidak dipakai sebagai dasar.
- Yang dipakai hanya temuan yang bisa dicek ke berkas, pedoman, atau sumber.
- Kesalahan daftar isi lolos dari pemeriksaan 12 Nov karena yang dicek hanya hasil setelah field diperbarui. Mulai sekarang daftar isi dicek dari berkas mentah.

## 6. Revisi naskah 13 Nov 00.22–01.00 (arahan Dito: "langsung eksekusi")

Keadaan naskah sesudah revisi: **63 catatan kaki, 45 pustaka (33 terbit 2021–2026 = 73,3%), 5 tabel, 3 gambar, 41 halaman B5, 25 penanda verifikasi** (jumlah penanda tidak bertambah).

| No | Perubahan | Letak | Dasar |
|---|---|---|---|
| 1 | "Dosen Pengampu" → **"Dosen Pembimbing"** | Sampul (naskah dan `build_docx.py`) | Arahan Dito. Asal kesalahan: label diambil dari sampul proposal teman |
| 2 | Tiga cara berdakwah dalam QS. An-Nahl 125 kini merujuk **Nasution & Musyarrofah (2021), hlm. 133** | A. Latar Belakang | Dibaca langsung dari PDF jurnal (journal.uinjkt.ac.id). Musyarrofah dosen KPI |
| 3 | Dua kalimat tentang **Wahidin Saputra (2025), hlm. 126**: argumen ceramah KH. Zainuddin MZ di YouTube ditata logis dan persuasif | H.1.b Retorika | Dibaca langsung dari PDF jurnal |
| 4 | **Keabsahan data ditulis ulang**: ketekunan pengamatan, triangulasi sumber (video vs keterangan di podcast), triangulasi teori (Toulmin + retorika), pengodean ulang berjeda dua minggu, diskusi dengan pembimbing; ditutup batas "bukan menguji kebenaran isi sains atau tafsir" | J.8 | Susanto, Risnita, Jailani (2023), hlm. 56–57; Saputra (2025), hlm. 120 (ia memakai triangulasi sumber dan teori untuk video ceramah YouTube) |
| 5 | Aturan pengodean nomor 1 diperbaiki: modalitas dicatat sebagai kata/frasa di dalam kalimat lain | J.6 | Aturan lama "satu kalimat satu kode" bertabrakan dengan indikator modalitas di Tabel 1.3 |
| 6 | **Tabel 1.4** Contoh Kalimat untuk Tiap Kode pada Video V1 (baru) | J.6 | Kutipan dan penanda waktu dari `Transkrip_5_Video_Sakral_Agustino_Zulys.md`. **Dito harus mencocokkan dengan videonya** |
| 7 | **Subbab 11 Jadwal Penelitian + Tabel 1.5** (baru), Des 2026–Mar 2027 | J.11 | Diminta; pedoman hanya meminta bulan dan lama penelitian |
| 8 | Tiga entri baru di Daftar Pustaka (Nasution & Musyarrofah; Saputra; Susanto dkk.) | K | — |
| 9 | Catatan kaki Arbi: keterangan penanda diganti "buka buku fisiknya" | Catatan kaki | PDF repositori handle 41254 ternyata hanya 5 halaman pindaian |
| 10 | "Karena itu," → "Oleh karena itu,"; koma sebelum "sehingga" dibuang | A dan J.6 | Temuan `humanizer-id/scripts/audit.py --preset akademik` |

Pemeriksaan skill pada paragraf baru: `audit.py` 2 temuan (sudah diperbaiki); `slop_check.py` indeks 0,0; tidak ada kalimat di atas 25 kata.

## 7. Mengapa kata "triangulasi" sempat hilang (jawaban untuk Dito)

Versi Antigravity (`new2`) menulis: triangulasi sumber = mencocokkan transkrip dengan rekaman; lalu "memeriksa silang klaim ilmiah dan dalil keagamaan terhadap literatur kimia-fisika serta tafsir"; triangulasi teori = Toulmin + retorika; semuanya ditopang satu catatan kaki "Sugiyono, hlm. 333–335".

Tiga hal di situ bermasalah:

1. Kalimat periksa-silang kimia-fisika dan tafsir menjadikan penelitian ini penguji kebenaran isi, padahal fokusnya struktur argumen.
2. Mencocokkan transkrip dengan rekamannya bukan triangulasi sumber, karena sumbernya satu. Itu pemeriksaan ketelitian.
3. Halaman Sugiyono itu pinjaman dari skripsi lain, dan setahu penulis log ini pembagian Sugiyono adalah triangulasi sumber, teknik, dan waktu, bukan "teori". Butuh buku untuk memastikan.

Pada 12 Nov ketiga hal itu dibuang, tetapi **istilah triangulasinya ikut terbuang**, padahal praktiknya (dua kerangka) tetap ada. Itu keliru: penguji mencari istilahnya. Sekarang istilah itu kembali, dengan sumber yang dibaca langsung.

## 8. Rujukan dosen FDIKOM

Pedoman, butir Daftar Pustaka: penulis "dianjurkan untuk menggunakan referensi artikel jurnal ilmiah, buku dosen di lingkungan Fakultas Dakwah dan Ilmu Komunikasi UIN Syarif Hidayatullah Jakarta yang relevan". Jadi dianjurkan, tidak diwajibkan; Dito memutuskan: harus ada. Butir ini **terlewat** pada penulisan ulang 12 Nov.

Sekarang di naskah: Arbi (2012), Jumroni (2006), Nasution & Musyarrofah (2021), Saputra (2025). Dua yang terakhir terbit di *Interaksi Peradaban*, jurnal KPI UIN Jakarta. Afiliasi Saputra di artikelnya: UIN Syarif Hidayatullah Jakarta; pastikan ia tercatat sebagai dosen FDIKOM.

Tidak dimasukkan kembali: Heryanto (2016) dan Humeira & Ramadhan (2022), karena isinya jauh dari kalimat yang dulu ditopang; Ismail (2012), karena dulu dikutip lewat skripsi orang lain. Bisa masuk bila ada kalimat yang memang didukung isinya.

## 9. Catatan kejujuran sumber

- Halaman 133 (Nasution & Musyarrofah) dan 120, 126 (Saputra): teks PDF dibaca langsung per halaman lewat browser.
- Susanto dkk.: metadata (penulis, jurnal, volume, nomor, halaman 53–61, DOI) dibaca langsung dari halaman Neliti. Letak "triangulasi teori" di hlm. 56–57 dibaca lewat alat pengambil PDF sebanyak dua kali dengan hasil sama, bukan dengan pembaca PDF per halaman. Buka PDF-nya sekali untuk memastikan.
- Halaman repositori Arbi (handle 41254) memuat berkas-berkas HTML asing bertema judi di samping PDF. Itu sampah di sisi repositori, tidak dipakai.
