@echo off
chcp 65001 >nul
cd /d "%~dp0"
echo Membangun ulang RUANG_BELAJAR_SEMPRO.html dari folder isi ...
echo.
where python >nul 2>nul
if not errorlevel 1 goto pakai_python
where py >nul 2>nul
if not errorlevel 1 goto pakai_py
echo Python tidak ditemukan di komputer ini.
echo Pasang Python dari python.org, lalu klik dua kali berkas ini lagi.
goto selesai

:pakai_python
python bangun_halaman.py
goto selesai

:pakai_py
py bangun_halaman.py

:selesai
echo.
echo Jendela ini boleh ditutup.
pause >nul
