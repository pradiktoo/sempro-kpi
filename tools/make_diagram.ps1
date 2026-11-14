Add-Type -AssemblyName System.Drawing

$baseDir = Split-Path -Parent $PSScriptRoot
$assetsDir = Join-Path $baseDir "assets"
$thumbDir = Join-Path $assetsDir "thumbnails"

# ==============================================================================
# 1. GENERATE GAMBAR 1.1: DOKUMENTASI OBSERVASI AWAL 5 YOUTUBE SHORTS
# ==============================================================================
$w1 = 1500
$h1 = 720
$bmp1 = New-Object System.Drawing.Bitmap($w1, $h1)
$g1 = [System.Drawing.Graphics]::FromImage($bmp1)
$g1.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g1.InterpolationMode = [System.Drawing.Drawing2D.InterpolationMode]::HighQualityBicubic
$g1.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g1.Clear([System.Drawing.Color]::FromArgb(248, 250, 252))

$fHeader = New-Object System.Drawing.Font("Times New Roman", 15, [System.Drawing.FontStyle]::Bold)
$fSubHeader = New-Object System.Drawing.Font("Times New Roman", 11, [System.Drawing.FontStyle]::Regular)
$fCardTitle = New-Object System.Drawing.Font("Times New Roman", 10, [System.Drawing.FontStyle]::Bold)
$fCardMeta = New-Object System.Drawing.Font("Times New Roman", 9.5, [System.Drawing.FontStyle]::Regular)

$bDark = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(15, 23, 42))
$bWhite = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::White)
$bRed = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(220, 38, 38))
$bBadge = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(215, 0, 0, 0))
$penCard = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(203, 213, 225), 2)
$penOuter = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(30, 58, 138), 2.5)

$sfC = New-Object System.Drawing.StringFormat
$sfC.Alignment = [System.Drawing.StringAlignment]::Center
$sfC.LineAlignment = [System.Drawing.StringAlignment]::Center

$g1.FillRectangle((New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(239, 246, 255))), 10, 10, ($w1 - 20), 75)
$g1.DrawRectangle($penOuter, 10, 10, ($w1 - 20), ($h1 - 20))
$g1.DrawString("DOKUMENTASI PENGAMATAN AWAL KANAL YOUTUBE @agustinozulys730 (SEGMEN #BehindTheScience)", $fHeader, $bDark, (New-Object System.Drawing.RectangleF(10, 16, ($w1 - 20), 30)), $sfC)
$g1.DrawString("Subjek: Profesor Doktor rer. nat. Agustino Zulys, M.Sc. (Guru Besar Ilmu Kimia FMIPA UI) | 191 Ribu Subscriber (12 Nov 2026) | Total 5 Video: >15,7 Juta Views & >22,7 Ribu Komentar", $fSubHeader, $bDark, (New-Object System.Drawing.RectangleF(10, 48, ($w1 - 20), 28)), $sfC)

$cards = @(
    @{ id="HcpfX82xOBQ"; title="1. Alasan Babi Haram Tidak Seperti yang Selama ini Dipikirkan?"; views="5,54 Juta Views | 5,2 Rb Komentar"; date="7 Apr 2026 | 02:06" },
    @{ id="q8DdVYMoock"; title="2. Secara Sains Modern, Isra' Mi'raj Memang Terdengar Mustahil"; views="3,24 Juta Views | 8,2 Rb Komentar"; date="20 Jun 2026 | 02:10" },
    @{ id="hklme0_LFdY"; title="3. Benarkah Nabi Adam Tingginya 30 Meter?"; views="2,92 Juta Views | 2,9 Rb Komentar"; date="31 Jul 2026 | 01:47" },
    @{ id="GbMDZkMLy1A"; title="4. Benarkah Bulan Pernah Terbelah pada Zaman Nabi Muhammad?"; views="2,19 Juta Views | 2,9 Rb Komentar"; date="8 Okt 2026 | 01:41" },
    @{ id="seot2HTSCA8"; title="5. Tape Mengandung Alkohol, Halal atau Haram?"; views="1,78 Juta Views | 3,5 Rb Komentar"; date="31 Mar 2026 | 01:32" }
)

$cardW = 272
$cardH = 595
$gap = 22
$startX = 26
$startY = 100

for ($i = 0; $i -lt $cards.Count; $i++) {
    $cx = $startX + $i * ($cardW + $gap)
    $cy = $startY
    $g1.FillRectangle($bWhite, $cx, $cy, $cardW, $cardH)
    $g1.DrawRectangle($penCard, $cx, $cy, $cardW, $cardH)

    $imgPath = Join-Path $thumbDir ($cards[$i].id + "_oar2.jpg")
    if (Test-Path $imgPath) {
        $img = [System.Drawing.Image]::FromFile($imgPath)
        $g1.DrawImage($img, ($cx + 8), ($cy + 8), ($cardW - 16), 455)
        $img.Dispose()
    }

    # Shorts badge & Views overlay
    $g1.FillRectangle($bRed, ($cx + 16), ($cy + 16), 92, 24)
    $g1.DrawString("YouTube Shorts", $fCardMeta, $bWhite, (New-Object System.Drawing.RectangleF(($cx + 16), ($cy + 16), 92, 24)), $sfC)

    $g1.FillRectangle($bBadge, ($cx + 8), ($cy + 433), ($cardW - 16), 30)
    $g1.DrawString($cards[$i].views, $fCardTitle, $bWhite, (New-Object System.Drawing.RectangleF(($cx + 8), ($cy + 433), ($cardW - 16), 30)), $sfC)

    # Title & metadata below thumbnail
    $g1.DrawString($cards[$i].title, $fCardTitle, $bDark, (New-Object System.Drawing.RectangleF(($cx + 10), ($cy + 472), ($cardW - 20), 68)), $sfC)
    $g1.DrawString(("ID: " + $cards[$i].id + " | " + $cards[$i].date), $fCardMeta, $bDark, (New-Object System.Drawing.RectangleF(($cx + 10), ($cy + 548), ($cardW - 20), 34)), $sfC)
}

$out1 = Join-Path $assetsDir "observasi_awal_shorts.png"
$bmp1.Save($out1, [System.Drawing.Imaging.ImageFormat]::Png)
$g1.Dispose()
$bmp1.Dispose()

# ==============================================================================
# CATATAN 13 NOV 2026: bagian 2 (Gambar 1.2 skema Toulmin) dan bagian 3 (Bagan 1.1
# kerangka pemikiran) DIPINDAHKAN ke tools/buat_gambar_teori.py, karena isi lamanya
# memuat istilah yang tidak ada di naskah. Skrip ini sekarang HANYA membuat Gambar 1.1.
# Versi lengkap yang lama: arsip_proposal_lama/make_diagram_versi_lengkap_12Nov.ps1
# ==============================================================================
