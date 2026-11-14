@echo off
setlocal EnableExtensions
title Pasang halaman belajar ke web
cd /d "%~dp0"
set "REPO=https://github.com/pradiktoo/ruang-belajar-sempro.git"
set "SALINAN=%LOCALAPPDATA%\ruang-belajar-sempro-web"

echo ============================================================
echo   PASANG HALAMAN BELAJAR KE WEB
echo   Alamat: https://pradiktoo.github.io/ruang-belajar-sempro/
echo ============================================================
echo.
echo Skrip ini menyalin RUANG_BELAJAR_SEMPRO.html dan versi PDF-nya
echo ke repo umum "ruang-belajar-sempro" di GitHub.
echo Folder SEMPRO YUK dan repo skripsi (sempro-kpi) tidak disentuh.
echo Tidak ada berkas yang dihapus.
echo.

where git >nul 2>nul
if errorlevel 1 set "PATH=%PATH%;C:\Program Files\Git\cmd"
where git >nul 2>nul
if errorlevel 1 goto :nogit
if not exist "RUANG_BELAJAR_SEMPRO.html" goto :tidakadahalaman

if exist "%SALINAN%\.git" goto :perbarui
echo Mengambil repo halaman untuk pertama kali...
git clone -q "%REPO%" "%SALINAN%"
if errorlevel 1 goto :gagalambil
goto :salin

:perbarui
echo Menyamakan salinan dengan GitHub...
git -C "%SALINAN%" pull -q --ff-only origin main
if errorlevel 1 goto :gagalambil

:salin
copy /y "RUANG_BELAJAR_SEMPRO.html" "%SALINAN%\index.html" >nul
if errorlevel 1 goto :gagal
if exist "CETAK_BELAJAR_SEMPRO.pdf" copy /y "CETAK_BELAJAR_SEMPRO.pdf" "%SALINAN%\CETAK_BELAJAR_SEMPRO.pdf" >nul

git -C "%SALINAN%" add -A
if errorlevel 1 goto :gagal
git -C "%SALINAN%" diff --cached --quiet
if not errorlevel 1 goto :sama

git -C "%SALINAN%" -c user.name=pradiktoo -c user.email=pradiktoo@users.noreply.github.com commit -q -m "Perbarui halaman belajar"
if errorlevel 1 goto :gagal
echo Mengirim ke GitHub...
git -C "%SALINAN%" push -q origin HEAD:main
if errorlevel 1 goto :gagalkirim

echo.
echo ============================================================
echo   SELESAI. Tunggu 1-2 menit, lalu buka di perangkat mana pun:
echo   https://pradiktoo.github.io/ruang-belajar-sempro/
echo ============================================================
echo.
pause
exit /b 0

:sama
echo.
echo Halaman di web sudah sama dengan yang di folder. Tidak ada yang dikirim.
echo Alamat: https://pradiktoo.github.io/ruang-belajar-sempro/
echo.
pause
exit /b 0

:nogit
echo [GAGAL] Git tidak ditemukan di laptop ini.
goto :akhirgagal

:tidakadahalaman
echo [BERHENTI] RUANG_BELAJAR_SEMPRO.html tidak ada di folder ini.
echo Jalankan PERBARUI_HALAMAN.bat lebih dulu.
goto :akhirgagal

:gagalambil
echo.
echo [GAGAL] Repo halaman tidak bisa diambil dari GitHub.
echo Cek sambungan internet, lalu jalankan lagi skrip ini.
goto :akhirgagal

:gagalkirim
echo.
echo [GAGAL] Belum terkirim ke GitHub. Berkas di folder TETAP AMAN.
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
