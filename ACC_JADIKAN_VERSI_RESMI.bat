@echo off
setlocal EnableExtensions
title ACC - jadikan versi resmi
cd /d "%~dp0"
set "AI_NAMA=dito"

echo ============================================================
echo   ACC: JADIKAN KEADAAN SEKARANG SEBAGAI VERSI RESMI (main)
echo   Folder: %CD%
echo ============================================================
echo.
echo Jalankan ini hanya kalau kamu sudah memeriksa hasil kerja terakhir
echo dan setuju. Tidak ada berkas yang diubah atau dihapus.
echo.

where git >nul 2>nul
if errorlevel 1 set "PATH=%PATH%;C:\Program Files\Git\cmd"
where git >nul 2>nul
if errorlevel 1 goto :nogit
if not exist ".git" goto :belumpasang

set "CABANG="
for /f "delims=" %%b in ('git symbolic-ref --short HEAD 2^>nul') do set "CABANG=%%b"
if not defined CABANG goto :gagal

set "KOTOR="
for /f "delims=" %%s in ('git status --porcelain') do set "KOTOR=1"
if defined KOTOR goto :belumsimpan

if /i "%CABANG%"=="main" goto :kirimmain

set "RESMI="
for /f "delims=" %%x in ('git rev-parse main') do set "RESMI=%%x"
set "KINI="
for /f "delims=" %%x in ('git rev-parse HEAD') do set "KINI=%%x"
if "%RESMI%"=="%KINI%" goto :kirimmain

git merge-base --is-ancestor main HEAD
if errorlevel 1 goto :bercabang

echo Ruang yang aktif: %CABANG%
echo Catatan yang akan masuk ke versi resmi:
echo.
git log --oneline main..HEAD
echo.
set "JAWAB="
set /p "JAWAB=Ketik ACC lalu Enter untuk melanjutkan (selain itu = batal): "
if /i not "%JAWAB%"=="ACC" goto :batal

git branch -f main HEAD
if errorlevel 1 goto :gagal

:kirimmain
echo.
echo Mengirim versi resmi ke GitHub...
git push origin main
if errorlevel 1 goto :gagalpush
if /i not "%CABANG%"=="main" git push -u origin "%CABANG%"

echo.
echo ============================================================
echo   SELESAI. Versi resmi (main) sekarang sama dengan folder ini.
echo ============================================================
echo.
pause
exit /b 0

:batal
echo.
echo Dibatalkan. Tidak ada yang berubah.
goto :akhirgagal

:belumsimpan
echo [BERHENTI] Masih ada perubahan di folder yang belum disimpan.
echo Jalankan SIMPAN_KE_GITHUB.bat dulu, lalu ulangi skrip ini.
goto :akhirgagal

:nogit
echo [GAGAL] Git tidak ditemukan di laptop ini.
goto :akhirgagal

:belumpasang
echo [BERHENTI] Folder ini belum dipasangi Git.
goto :akhirgagal

:bercabang
echo [BERHENTI] Versi resmi punya catatan yang tidak ada di ruang %CABANG%,
echo jadi tidak bisa dimajukan secara otomatis. Tidak ada yang berubah.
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
