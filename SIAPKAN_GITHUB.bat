@echo off
setlocal EnableExtensions
title Siapkan Git + GitHub untuk folder ini
cd /d "%~dp0"
set "AI_NAMA=dito"

echo ============================================================
echo   SIAPKAN GIT + GITHUB
echo   Folder: %CD%
echo ============================================================
echo.
echo Skrip ini TIDAK menghapus dan TIDAK mengubah isi berkas apa pun.
echo Yang dilakukan:
echo   1. Mencatat seluruh isi folder sebagai "versi awal".
echo   2. Mengirim salinannya ke repo PRIVATE milikmu di GitHub.
echo Aman dijalankan ulang kalau gagal di tengah jalan.
echo.

where git >nul 2>nul
if errorlevel 1 set "PATH=%PATH%;C:\Program Files\Git\cmd"
where git >nul 2>nul
if errorlevel 1 goto :nogit

set "GHUSER="
set /p "GHUSER=Ketik USERNAME GitHub kamu lalu tekan Enter: "
if not defined GHUSER goto :nouser
set "GHUSER=%GHUSER: =%"
if not defined GHUSER goto :nouser

set "REPO=sempro-kpi"
set /p "REPO=Nama repo di GitHub (tekan Enter saja untuk sempro-kpi): "
set "REPO=%REPO: =%"
if not defined REPO set "REPO=sempro-kpi"

echo.
echo Akan dikirim ke: https://github.com/%GHUSER%/%REPO%
echo Pastikan repo itu SUDAH dibuat di GitHub, PRIVATE, dan masih kosong.
echo.
pause

if exist ".git" goto :adagit
echo.
echo [1/5] Membuat catatan Git di folder ini...
git init -q
if errorlevel 1 goto :gagal
git symbolic-ref HEAD refs/heads/main
if errorlevel 1 goto :gagal
:adagit

set "CABANG="
for /f "delims=" %%b in ('git symbolic-ref --short HEAD 2^>nul') do set "CABANG=%%b"
if /i not "%CABANG%"=="main" goto :bukanmain

echo [2/5] Mengatur identitas pencatat...
git config user.name "%GHUSER%"
git config user.email "%GHUSER%@users.noreply.github.com"
git config core.longpaths true
git config core.quotepath false

echo [3/5] Mencatat seluruh isi folder (bisa makan waktu sebentar)...
git add -A
if errorlevel 1 goto :gagal

set "PESAN=%TEMP%\sempro_pesan_commit.txt"
> "%PESAN%" echo Titik awal: seluruh isi folder SEMPRO YUK per 14 Nov 2026
>> "%PESAN%" echo.
>> "%PESAN%" echo Co-Authored-By: Claude Fable 5.2 ^<noreply@anthropic.com^>
>> "%PESAN%" echo Claude-Session: https://claude.ai/code/session_015e9EyGjbBmpLhB8Gdbxq8J

git diff --cached --quiet
if not errorlevel 1 goto :tidakadaperubahan
git commit -q -F "%PESAN%"
if errorlevel 1 goto :gagal
echo       Tercatat.
goto :tag
:tidakadaperubahan
echo       Tidak ada perubahan baru untuk dicatat.
:tag
del "%PESAN%" >nul 2>nul

echo [4/5] Memasang penanda permanen "titik-awal-2026-11-14"...
git rev-parse -q --verify "refs/tags/titik-awal-2026-11-14" >nul 2>nul
if errorlevel 1 git tag -a "titik-awal-2026-11-14" -m "Titik awal sebelum kerja multi-AI"

echo [5/5] Mengirim ke GitHub...
echo       Kalau muncul jendela login, pilih "Sign in with your browser"
echo       lalu masuk dengan akun GitHub kamu.
git remote remove origin >nul 2>nul
git remote add origin "https://github.com/%GHUSER%/%REPO%.git"
if errorlevel 1 goto :gagal
git push -u origin main --tags
if errorlevel 1 goto :gagalpush

echo.
echo ============================================================
echo   SELESAI. Isi folder sudah ada di:
echo   https://github.com/%GHUSER%/%REPO%
echo ============================================================
echo.
pause
exit /b 0

:nogit
echo [GAGAL] Git tidak ditemukan di laptop ini.
echo Beri tahu Claude pesan ini.
goto :akhirgagal

:nouser
echo [GAGAL] Username kosong. Jalankan lagi skrip ini.
goto :akhirgagal

:bukanmain
echo [BERHENTI] Folder ini sedang berada di cabang "%CABANG%", bukan "main".
echo Skrip ini hanya untuk pemasangan pertama. Tidak ada yang diubah.
goto :akhirgagal

:gagalpush
echo.
echo [GAGAL] Belum terkirim ke GitHub. Catatan di laptop TETAP AMAN.
echo Penyebab yang paling sering:
echo   - repo belum dibuat di GitHub, atau nama/username salah ketik
echo   - login dibatalkan
echo   - repo di GitHub tidak kosong (dibuat dengan README)
echo Perbaiki, lalu jalankan lagi skrip ini.
goto :akhirgagal

:gagal
echo.
echo [GAGAL] Ada langkah yang tidak berhasil. Tidak ada berkas yang dihapus.
echo Potret layar ini dan kirim ke Claude.

:akhirgagal
echo.
pause
exit /b 1
