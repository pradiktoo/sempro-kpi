# Aturan Git dan Ruang Kerja AI — Folder SEMPRO YUK

Berlaku sejak 14 November 2026 untuk **semua AI** yang mengubah berkas di folder ini. Dibaca setelah `16_ARAHAN_DITO_WAJIB_DIBACA.md`. Bila bertentangan, `16` yang berlaku.

Arahan Dito (14 Nov 2026): **tiap AI punya ruangnya sendiri. Tidak ada AI yang boleh masuk, mengubah, atau mengacak ruang AI lain.** Hasil kerja satu AI tidak boleh tertimpa atau hilang oleh AI berikutnya.

## 1. Peta

Repo: `github.com/pradiktoo/sempro-kpi` (private).

| Nama | Isi | Siapa yang boleh mengubah |
| :-- | :-- | :-- |
| `main` | Versi resmi: sudah diperiksa dan di-ACC Dito | **Hanya Dito**, lewat `ACC_JADIKAN_VERSI_RESMI.bat` |
| `kerja/<nama-ai>` | Ruang kerja satu AI | **Hanya AI pemilik nama itu** |
| penanda (tag) | Titik yang dikunci, misalnya `titik-awal-2026-11-14` | Sekali dibuat, tidak pernah diubah atau dihapus |

## 2. Nama AI

Pakai nama produk tempat kamu berjalan, bukan nama model:

| Kamu adalah | Nama | Ruang kerja |
| :-- | :-- | :-- |
| Claude (Desktop, Code, claude.ai) | `claude` | `kerja/claude` |
| Gemini CLI atau Gemini web | `gemini` | `kerja/gemini` |
| Antigravity (apa pun modelnya) | `antigravity` | `kerja/antigravity` |
| Codex | `codex` | `kerja/codex` |
| Cursor | `cursor` | `kerja/cursor` |
| ChatGPT web | `chatgpt` | `kerja/chatgpt` |
| GitHub Copilot | `copilot` | `kerja/copilot` |

- Nama `dito` **hanya untuk Dito sendiri**, dan hanya dipakai oleh berkas `.bat` di folder ini.
- AI yang memakai nama `dito`, memakai nama AI lain, atau melewati penjaga dengan `--no-verify` **melanggar aturan ini**.
- AI yang namanya belum ada di daftar: berhenti dan minta Dito menambahkannya.

## 3. Awal sesi (AI yang punya terminal)

```
git config sempro.ai <nama>
git status
git branch --show-current
```

1. `git config sempro.ai <nama>` memasang **papan nama**. Tanpa papan nama, setiap pencatatan ditolak.
2. Bila `git status` menunjukkan perubahan yang belum tercatat, **berhenti**. Itu milik sesi sebelumnya. Minta Dito menjalankan `SIMPAN_KE_GITHUB.bat` dulu. Jangan dibuang, jangan ikut dicatat atas namamu.
3. Catat nama cabang yang sedang aktif (sebut saja `X`). Itu keadaan terakhir folder. Lalu masuk ke ruangmu sambil membawa keadaan terakhir itu:
   - ruangmu belum ada: `git checkout -b kerja/<nama>`
   - ruangmu sudah ada: `git checkout kerja/<nama>` lalu `git merge X`

## 4. Selama bekerja

- Ubah hanya berkas yang diminta Dito.
- **Hasil AI lain hanya boleh dibaca**, dengan `git log`, `git show`, atau `git diff`. Bila perlu dipakai, gabungkan ke ruangmu sendiri (`git merge kerja/<ai-lain>`). Jangan pindah ke ruang AI lain untuk bekerja di sana.
- **Dilarang:**
  - mencatat (commit), menggabung (merge), atau mengirim (push) ke `main` atau ke `kerja/<ai-lain>`;
  - `git push --force`, `git reset --hard`, `git clean`, `git rebase`;
  - `git restore` atau `git checkout -- <berkas>` yang membuang perubahan;
  - menghapus cabang, penanda, atau folder `.git`;
  - mengubah `.gitignore`, `.gitattributes`, berkas `.bat`, isi `tools/git-hooks/`, atau isi `.git/hooks/`;
  - menghapus berkas apa pun (sejalan dengan `16` A.6).

## 5. Akhir sesi (AI yang punya terminal)

```
git add -A
git commit -m "[<nama>] <apa yang diubah dan kenapa, satu kalimat>"
git push -u origin kerja/<nama>
git config --unset sempro.ai
```

- Papan nama **wajib dicabut** di akhir sesi, supaya AI berikutnya tidak tercatat atas namamu.
- Folder dibiarkan berada di ruangmu. Jangan pindah ke `main`.
- Laporkan ke Dito: nama ruang, pesan catatan, dan daftar berkas yang berubah.
- Sesi yang tidak ditutup dengan commit dan push dianggap belum tersimpan.

## 6. AI tanpa terminal

- **Claude di sesi chat** dan AI lain yang hanya bisa menulis berkas: cukup tulis berkasnya. Di akhir sesi, minta Dito klik dua kali `SIMPAN_KE_GITHUB.bat` dan mengetik nama AI yang mengerjakan. Skrip itu yang memasukkan perubahan ke `kerja/<nama>`.
- **AI web** (Gemini, ChatGPT) tidak mengubah folder maupun repo. Bila Dito menempelkan hasilnya ke berkas, Dito menyimpannya dengan `SIMPAN_KE_GITHUB.bat` atas nama AI web itu.

## 7. Versi resmi (`main`)

`main` hanya maju bila Dito menjalankan `ACC_JADIKAN_VERSI_RESMI.bat`. AI tidak menjalankan berkas itu dan tidak meniru perintah di dalamnya.

## 8. Meninjau kerja AI lain

```
git fetch origin
git log --oneline --graph --all -20
git diff kerja/<nama>..kerja/<ai-lain> --stat
git diff kerja/<nama>..kerja/<ai-lain> -- 04_NASKAH_PROPOSAL_BARU.md
```

- Awalan `[nama]` pada tiap catatan menunjukkan siapa yang mengerjakannya.
- Perbaikan dikerjakan di ruang sendiri setelah `git merge kerja/<ai-lain>`, bukan di ruang AI yang ditinjau.
- Berkas `.docx` tidak bisa dibandingkan baris per baris. Yang dibandingkan adalah `04_NASKAH_PROPOSAL_BARU.md` (sejalan dengan `16` A.2).

## 9. Penjaga otomatis

Folder ini dipasangi penjaga (`.git/hooks/`, salinan cadangan di `tools/git-hooks/`). Penjaga menolak dengan pesan `[PENJAGA] DITOLAK` bila:

- tidak ada papan nama, atau namanya tidak dikenal;
- AI mencatat di cabang yang bukan `kerja/<namanya>`;
- AI memindahkan, menimpa, atau menghapus `main` atau `kerja/<ai-lain>`;
- AI mengirim ke `main` atau ke `kerja/<ai-lain>` di GitHub;
- kiriman akan menimpa riwayat yang sudah ada di GitHub, atau menghapus cabang atau penanda di sana;
- AI mengubah atau menghapus penanda yang sudah ada, atau membuat penanda yang tidak diawali namanya.

Penjaga dipasang otomatis oleh `SIMPAN_KE_GITHUB.bat` bila `.git/hooks/penjaga.sh` belum ada.

Bila ditolak: **jangan dicari jalan pintasnya.** Baca pesannya, pindah ke ruangmu sendiri, atau berhenti dan lapor ke Dito.

Batas penjaga: ia tidak bisa mencegah perintah yang membuang perubahan yang belum dicatat (`git reset --hard`, `git clean`). Karena itu perintah tersebut dilarang di Bagian 4, dan tiap sesi wajib ditutup dengan commit dan push.

## 10. Memulihkan

Hanya atas perintah Dito, dan setelah keadaan sekarang dicatat lebih dulu:

```
git restore --source=<cabang-atau-penanda> -- <berkas>
```

Apa pun yang sudah dikirim ke GitHub bisa dipanggil lagi. Cabang yang terhapus di laptop dipulihkan dengan `git fetch origin` lalu `git branch kerja/<nama> origin/kerja/<nama>`.
