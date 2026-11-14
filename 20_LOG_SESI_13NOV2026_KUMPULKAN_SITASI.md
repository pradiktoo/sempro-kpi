# 20 — Log Sesi 13 November 2026 (09.59 WIB): Mengumpulkan Sitasi

Lanjutan dari `19`. Arahan Dito: tutup 18 penanda sesuai `19` Bagian 2, cari dulu sumber yang bisa dibaca langsung, tunjukkan draf sebelum menulis ke `04`; ditambah permintaan daftar seluruh catatan kaki beserta tautan unduhnya.

## 1. Keadaan naskah

Setelah ACC Dito (10.13): **59 catatan kaki, 44 pustaka (33 terbit 2021–2026 = 75%), 5 tabel, 3 gambar, 15 penanda**. Docx dibangun ulang dengan `tools/perbarui_daftar_isi.py`; nomor halaman daftar isi tidak berubah. Versi sebelum perubahan: `arsip_proposal_lama/04_NASKAH_versi_13Nov_1013_sebelum_log20.md`. Tidak ada berkas yang dihapus.

## 2. Yang dikerjakan

1. Semua tautan pustaka (16 DOI, 7 repositori, 5 laman lain) dicek ulang; semuanya terbuka. Empat laman penerbit menolak pengecekan otomatis (Taylor & Francis dua kali, SAGE, QOSIM), DOI-nya tetap mengarah ke artikel yang benar.
2. Abdussamad (2021) terbaca utuh: PDF 235 halaman dari OSF, `https://doi.org/10.31219/osf.io/juwxn`. Salinannya disimpan di `referensi_fulltext/Abdussamad_2021_Metode_Penelitian_Kualitatif_OSF.pdf`.
   - Tiga langkah Miles dan Huberman: hlm. **176** (juga 160–161). Halaman 178 di naskah keliru; halaman itu hanya membahas penyajian data.
   - Peneliti sebagai instrumen: hlm. 141. Meningkatkan ketekunan: hlm. 189.
3. Bigliardi (2017): DOI `10.1111/zygo.12321`, PDF terbuka di zygonjournal.org. Belum dimasukkan ke pustaka (bukan penanda; menunggu Dito).
4. Dicari dan tidak ditemukan versi resmi yang bisa dibaca: Aziz, Arbi, Aristoteles (Basabasi), Hendrikus, Ilaihi, Jumroni, Sugiyono, Munawwir, *Ensiklopedia Teori Komunikasi*. Katalog perpustakaan yang ditemukan untuk Ensiklopedia tidak mencantumkan kota terbit.
5. Daftar 59 catatan kaki dengan status dan tautan: `21_DAFTAR_59_CATATAN_KAKI_DAN_TAUTAN_UNDUH.md`.

## 3. Perubahan pada naskah (ACC Dito 10.13)

| No | Letak | Sebelum | Sesudah |
|---|---|---|---|
| 1 | Catatan kaki 55 | Sugiyono (2015), halaman kosong + penanda | Abdussamad (2021), hlm. 141 (rujukan lengkap pertama) |
| 2 | Catatan kaki 56 | Abdussamad, hlm. 178 + penanda | Abdussamad, hlm. 176 (bentuk singkat) |
| 3 | Catatan kaki 57 | Sugiyono, halaman kosong + penanda | Abdussamad, hlm. 189 |
| 4 | Daftar Pustaka | no. 34 Sugiyono | dihapus; no. 35–45 menjadi 34–44 |

Tidak ada bagian lain yang berubah (dicek dengan `diff`: hanya baris pustaka 34–45 dan catatan kaki 55–57). Badan teks tidak diubah.

Catatan Dito: halaman Abdussamad semestinya sudah dicek pada sesi semalam, karena `19` sendiri menyebut e-book itu patut dicoba. Pelajaran: sumber yang terbuka dibuka dulu sebelum diberi penanda.

## 4. Yang belum dan menunggu

- 15 penanda butuh foto buku (daftar di `21` Bagian D): catatan kaki 1, 2, 5, 7, 35, 36, 38, 41, 42, 45, 46, 48, 49, 54, dan pustaka no. 32.
- DOI Bigliardi belum dimasukkan ke pustaka (menunggu Dito).
- Tangkapan layar jumlah *subscriber* ke `assets/bukti/` belum ada.
- Docx belum siap cetak selama penanda masih ada (`16` C.4).

## 5. Tambahan 10.20–10.45: DOI Bigliardi dan audit

Arahan Dito 10.20: masukkan DOI bila ada, lalu audit dengan thesis-debugger dan audit agen, tanpa bias.

**Perubahan naskah:** pustaka Bigliardi diberi `https://doi.org/10.1111/zygo.12321` (DOI mengarah ke laman artikel di zygonjournal.org). Tidak ada perubahan lain. Docx dibangun ulang; daftar isi tidak bergeser.

**thesis-debugger tidak ada** di `.agents/skills` (14 skill; tidak ada yang bernama itu). Audit memakai skrip yang ada (`humanizer-id/scripts/audit.py --preset akademik`, `unslop-academic-writing/scripts/slop_check.py`) dan pengecekan langsung ke sumber.

**Yang dicek dan cocok dengan sumbernya (dibaca sesi ini):**
- Kemp: 151 juta, 65,5% pengguna internet, terbit 2025.
- Abstrak/metadata: Marwantika dkk., Rosfiani dkk., Hatta, Harianto (lima tahap), Uswatussolihah dkk., Prayogi & Yulianto, Aida & Putri, Arkan (analisis isi + Saussure), Marhamah, Al-Farobi (2026).
- PDF: Nasution & Musyarrofah hlm. 133 (tiga metode dalam ayat); Saputra hlm. 126 ("struktur logis dan persuasif"); Syamaun (sepuluh khotbah, lima elemen).
- Toulmin: sebutan "the Toulmin model" di kalangan sarjana komunikasi (Prakata), analogi yurisprudensi, *backing* berbeda antarbidang.
- Kutipan V1 di Tabel 1.4 dan badan teks ada di transkrip.
- Jumlah tayangan 15.703.879; 59 catatan kaki berurutan; tidak ada kalimat di atas 25 kata; kertas B5 (182 × 257 mm), margin 4/3/3/3 cm, Times New Roman.
- Kajian terdahulu: 7 skripsi (dalam dan luar UIN Jakarta) + 5 artikel 2022–2026, satu internasional; karya dosen FDIKOM dirujuk.
- `slop_check.py` 0,0. `audit.py` 45 temuan di seluruh berkas; yang bukan positif palsu hanya butir 6 di bawah.

**Tidak bisa dicek ulang sesi ini** (laman menolak akses otomatis): Demirel Ucan & Henderson, Pappas, Sharma, Guilfoyle dkk., Susanto dkk. hlm. 56–57. Dasarnya tetap log `17`–`18`.

**Temuan (belum ada yang diubah; menunggu Dito):**
1. Tabel 1.1 di docx: kolom terlalu sempit sehingga kata dan angka terpotong ("Tangga-l Ungga-h", "5.548.-106", "02:0-6"). Perbaikannya di `tools/build_docx.py` (lebar kolom), bukan di teks.
2. Pedoman (butir Daftar Pustaka): "70% yang terbit lima tahun terakhir dan ditolerir 10% yang terbit sebelumnya". Porsi baru aman (33 dari 44), tetapi pustaka lama ada 10 dari 44 (22,7%). Kalimat pedoman bisa dibaca dua cara; tanyakan dosen.
3. Pustaka Khoiri & Sulthoni belum berhalaman; laman jurnal mencatat hlm. 26–43.
4. Tahun buku: katalog perpustakaan mencatat Hendrikus terbit pertama 1991 dan Aziz Edisi Revisi 2009; "2009" dan "2019" di naskah berarti cetakan ulang dan perlu dicocokkan dengan halaman hak cipta saat difoto.
5. Tabel 1.4: ejaan kutipan dirapikan dari transkrip otomatis ("digaras bawahi" → "digarisbawahi", "sekedar" → "sekadar"); dicocokkan saat Dito menonton V1.
6. Dua koma sebelum "karena" (paragraf video babi di A; kajian kedua belas di G).
7. Tabel 1.5 terpotong dua halaman pada hitungan LibreOffice; cek di Word.
8. Sumber Tabel 1.3 menyebut Hendrikus (2009) tanpa halaman.
9. DOI Saputra (`10.15408/interaksi.v5i2.49090`) sudah tercantum di laman jurnal tetapi masih 404; pustaka tetap memakai URL.

## 6. Tambahan 10.29–10.55: perbaikan temuan audit (ACC Dito "perbaiki semuanya")

| Temuan | Tindakan |
|---|---|
| 1. Tabel 1.1 terpotong | `tools/build_docx.py`: lebar minimum kolom dihitung dari kata terpanjang; tabel berkolom tujuh atau lebih memakai huruf 9 pt. Kata dan angka Tabel 1.1 kini utuh. Skrip lama: `arsip_proposal_lama/build_docx_versi_13Nov_sebelum_log20.py`. |
| 3. Khoiri & Sulthoni | Pustaka diberi `: 26–43`. |
| 6. Koma sebelum "karena" | Dua koma dihapus (paragraf video babi di A; kajian kedua belas di G). |
| 7. Tabel 1.5 terpotong | `build_docx.py`: baris tabel tidak boleh terbelah; tabel sampai delapan baris dijaga satu halaman. Tabel 1.4 dan 1.5 kini utuh di satu halaman (hitungan LibreOffice). |

Naskah `04` berubah di tiga baris saja (dicek dengan `diff`). Jumlah halaman tetap 41 (LibreOffice); di daftar isi hanya "2. Rumusan Masalah Minor" yang bergeser dari hlm. 8 ke 9.

**Tidak bisa diperbaiki tanpa bahan:** 2 (tanya dosen), 4 dan 8 (halaman hak cipta dan halaman isi buku), 5 (Dito menonton V1), 9 (DOI Saputra belum aktif). Dua koma sebelum "sebab" (A paragraf teknologi; G butir pertama) sejenis dengan butir 6 tetapi belum diubah karena tidak termasuk yang disetujui.

**Lima sumber yang semula tidak terbuka:**
- Demirel Ucan & Henderson: terbuka di browser Claude, akses terbuka; abstraknya cocok dengan kalimat naskah (model Toulmin disesuaikan untuk pendidikan agama karena perbedaan epistemologis).
- Pappas, Guilfoyle dkk., Sharma, Susanto dkk.: laman memasang pemeriksaan "bukan bot" (Cloudflare) yang tidak boleh dilewati agen; tab dibiarkan terbuka untuk Dito. Metadata keempatnya cocok dengan Crossref; abstrak Sharma (*digital oratory*) dan Susanto dkk. (triangulasi teori) terbaca di Crossref dan cocok.
- Belum dibaca ulang hari ini: abstrak Guilfoyle dkk., isi Pappas, hlm. 56–57 Susanto dkk.

Semua temuan audit adalah keadaan lama yang baru terlihat, bukan akibat perubahan hari ini.

## 7. Tambahan 11.16–11.25: tiga sumber dibaca

- Susanto dkk.: PDF dari Dito. Triangulasi sumber hlm. 56, triangulasi teori hlm. 57. Catatan kaki 58 benar.
- Guilfoyle dkk.: salinan resmi akses terbuka di repositori Oxford (ORA), CC BY. Abstrak mendukung kalimat di bagian I.
- Sharma: tidak ada salinan resmi yang gratis; laman SciSpace hanya memuat abstrak. Kalimat naskah bersandar pada abstrak.
- Pappas: belum dibaca agen.
- Dito mengusulkan Sci-Hub untuk sumber berbayar. Agen tidak memakainya; yang dipakai salinan resmi (penerbit, repositori kampus, penulis) atau PDF yang Dito taruh sendiri di folder.

## 8. Tambahan 11.22–11.30: teks lengkap Guilfoyle dkk.

- PDF dari Dito (versi daring 2021, bernomor halaman 1–18; artikel berlisensi CC BY) disimpan di `referensi_fulltext/Guilfoyle_Hillier_Fancourt_2021_RSTE.pdf`.
- Isi: 76–96% siswa mengenali kedua klaim; 46–67% mengenali kedua bukti; skor *warrant* dan argumen evaluatif condong ke nilai rendah.
- Catatan ketepatan: kalimat di bagian I menulis penghubung bukti–klaim "lebih jarang muncul". Itu tepat untuk Al-Farobi, tetapi Guilfoyle dkk. mengukur kemampuan siswa merumuskan *warrant*, bukan seberapa sering *warrant* muncul. Usul redaksi sudah disampaikan ke Dito; belum diubah.
- Berkas kedua yang dilampirkan Dito (Sudartini, "Inserting Local Culture in English Language Teaching…") tidak berkaitan dengan naskah dan tidak disimpan.

## 9. Tambahan 11.29: teks lengkap Demirel Ucan & Henderson

PDF dari Dito (akses terbuka, 29 halaman) disimpan di `referensi_fulltext/DemirelUcan_Henderson_2026_ScienceEducation.pdf`. Rentang "1–29" di pustaka dan catatan kaki 31 cocok. Isi cocok dengan kalimat kajian kedua belas: model Toulmin disesuaikan untuk pendidikan agama karena perbedaan epistemologis dengan sains (bagian 4.4.1 memuat penyesuaian tiap komponen). Naskah tidak diubah.

## 10. Tambahan 11.30: Pappas dibaca

PDF dari Dito, disimpan di `referensi_fulltext/Pappas_2024_CommunicationTeacher.pdf` atas permintaannya. *Communication Teacher* 38, no. 2 (2024): 105–110, cocok dengan catatan kaki 44. Isinya kegiatan kelas: mahasiswa menyusun pidato argumentatif singkat dengan model Toulmin, untuk mata kuliah *Public Speaking*, Komunikasi Dasar, serta Argumentasi dan Debat. Kalimat di H.1.b cocok. Naskah tidak diubah.

Dari lima sumber yang semula tidak terbuka, empat sudah dibaca isinya (Susanto dkk., Guilfoyle dkk., Demirel Ucan & Henderson, Pappas). Sharma masih bersandar pada abstrak.

## 11. Tambahan 11.31: dua perubahan atas ACC Dito ("masukin aja")

| Letak | Sebelum | Sesudah |
|---|---|---|
| I, paragraf kedua | "Al-Farobi dan Guilfoyle dkk. sama-sama menemukan bahwa penghubung antara bukti dan klaim lebih jarang muncul daripada klaim dan buktinya." | "Al-Farobi menemukan *warrant* lebih jarang muncul daripada klaim dan data. Guilfoyle dkk. menemukan siswa lebih sulit merumuskan penghubung bukti dan klaim daripada mengenali keduanya." |
| Catatan kaki 47 | "…(2023): 146–166." | "…(2023): 146–166, abstrak." |

Dasar: teks lengkap Guilfoyle dkk. (mengukur kemampuan siswa, bukan frekuensi kemunculan); Sharma hanya terbaca abstraknya. Hanya dua baris `04` yang berubah. Docx dibangun ulang. Keadaan naskah: 59 catatan kaki, 44 pustaka, 15 penanda.
