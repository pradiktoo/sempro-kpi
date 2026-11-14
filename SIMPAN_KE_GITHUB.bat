@echo off
setlocal EnableExtensions
title Simpan perubahan ke GitHub
cd /d "%~dp0"
set "AI_NAMA=dito"

echo ============================================================
echo   SIMPAN PERUBAHAN KE GITHUB
echo   Folder: %CD%
echo ============================================================
echo.
echo Skrip ini mencatat semua perubahan di folder sebagai versi baru
echo di ruang kerja AI yang mengerjakannya, lalu mengirimnya ke GitHub.
echo Tidak ada berkas yang dihapus.
echo.

where git >nul 2>nul
if errorlevel 1 set "PATH=%PATH%;C:\Program Files\Git\cmd"
where git >nul 2>nul
if errorlevel 1 goto :nogit
if not exist ".git" goto :belumpasang

if exist ".git\hooks\penjaga.sh" goto :penjagaada
if not exist "tools\git-hooks\penjaga.sh" goto :penjagaada
echo Memasang penjaga ruang kerja AI...
copy /y "tools\git-hooks\*" ".git\hooks\" >nul
if errorlevel 1 goto :gagal
set "AI_NAMA=bukan-ai"
git branch "kerja/uji-penjaga" >nul 2>nul
if errorlevel 1 goto :penjagaaktif
set "AI_NAMA=dito"
git branch -D "kerja/uji-penjaga" >nul 2>nul
echo [PERINGATAN] Penjaga sudah disalin tetapi tidak bereaksi saat diuji.
echo Simpanan tetap dilanjutkan. Potret layar ini dan kirim ke Claude.
echo.
goto :penjagaada
:penjagaaktif
echo Penjaga terpasang dan lolos uji.
echo.
:penjagaada
set "AI_NAMA=dito"

set "CABANG="
for /f "delims=" %%b in ('git symbolic-ref --short HEAD 2^>nul') do set "CABANG=%%b"
if not defined CABANG goto :gagal
echo Ruang yang sedang aktif: %CABANG%
echo.

git add -A
if errorlevel 1 goto :gagal
git diff --cached --quiet
if not errorlevel 1 goto :tidakadaperubahan

echo Berkas yang berubah sejak simpanan terakhir:
git status --short
echo.

:tanya
echo Perubahan ini dikerjakan oleh siapa?
echo     claude   gemini   antigravity   codex   cursor   chatgpt   copilot
echo     (ketik  dito  kalau kamu sendiri yang mengubah)
set "SIAPA="
set /p "SIAPA=Ketik namanya lalu Enter: "
if not defined SIAPA goto :tanya
set "SIAPA=%SIAPA:"=%"
if not defined SIAPA goto :tanya
set "SIAPA=%SIAPA: =%"
if not defined SIAPA goto :tanya
set "PEMILIK="
for %%n in (claude gemini antigravity codex cursor chatgpt copilot dito) do if /i "%SIAPA%"=="%%n" set "PEMILIK=%%n"
if defined PEMILIK goto :adapemilik
echo Nama itu tidak ada di daftar. Coba lagi.
echo.
goto :tanya

:adapemilik
set "TUJUAN=%CABANG%"
if /i not "%PEMILIK%"=="dito" set "TUJUAN=kerja/%PEMILIK%"
if /i "%TUJUAN%"=="%CABANG%" goto :catat
git rev-parse -q --verify "refs/heads/%TUJUAN%" >nul 2>nul
if errorlevel 1 goto :cabangbaru
git merge-base --is-ancestor "%TUJUAN%" HEAD
if errorlevel 1 goto :bercabang
git branch -f "%TUJUAN%" HEAD
if errorlevel 1 goto :gagal
git checkout -q "%TUJUAN%"
if errorlevel 1 goto :gagal
goto :catat

:cabangbaru
git checkout -q -b "%TUJUAN%"
if errorlevel 1 goto :gagal

:catat
echo.
echo Disimpan ke ruang: %TUJUAN%
set "CATATAN="
set /p "CATATAN=Tulis catatan singkat (misal: revisi latar belakang) lalu Enter: "
if not defined CATATAN set "CATATAN=Simpan perubahan"
set "CATATAN=%CATATAN:"=%"
if not defined CATATAN set "CATATAN=Simpan perubahan"
git commit -q -m "[%PEMILIK%] %CATATAN%"
if errorlevel 1 goto :gagal
echo Tercatat.
set "CABANG=%TUJUAN%"
goto :kirim

:tidakadaperubahan
echo Tidak ada perubahan baru di folder. Memastikan GitHub sudah sama...

:kirim
echo.
echo Mengirim ruang %CABANG% ke GitHub...
git push -u origin "%CABANG%"
if errorlevel 1 goto :gagalpush

echo.
echo ============================================================
echo   SELESAI. Ruang %CABANG% di GitHub sudah sama dengan folder ini.
echo   Versi resmi (main) belum berubah. Kalau hasilnya sudah kamu
echo   setujui, jalankan ACC_JADIKAN_VERSI_RESMI.bat
echo ============================================================
echo.
pause
exit /b 0

:nogit
echo [GAGAL] Git tidak ditemukan di laptop ini.
goto :akhirgagal

:belumpasang
echo [BERHENTI] Folder ini belum dipasangi Git.
echo Jalankan SIAPKAN_GITHUB.bat lebih dulu.
goto :akhirgagal

:bercabang
echo.
echo [BERHENTI] Ruang %TUJUAN% punya catatan yang belum tergabung dengan
echo keadaan folder sekarang, jadi tidak bisa dilanjutkan secara otomatis.
echo Perubahanmu TETAP AMAN di folder, hanya belum dicatat.
echo Potret layar ini dan kirim ke Claude.
goto :akhirgagal

:gagalpush
echo.
echo [GAGAL] Belum terkirim ke GitHub. Catatan di laptop TETAP AMAN.
echo Cek sambungan internet, lalu jalankan lagi skrip ini.
goto :akhirgagal

:gagal
echo.
echo [GAGAL] Ada langkah yang tidak berhasil. Tidak ada berkas yang dihapus.
echo Potret layar ini dan kirim ke Claude.

:akhirgagal
echo.
pause
exit /b 1
