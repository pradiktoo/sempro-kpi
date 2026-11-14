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
# 2. GENERATE GAMBAR 2.1: SKEMA ENAM ELEMEN STEPHEN E. TOULMIN (2003, HLM. 97)
# ==============================================================================
$w2 = 1400
$h2 = 680
$bmp2 = New-Object System.Drawing.Bitmap($w2, $h2)
$g2 = [System.Drawing.Graphics]::FromImage($bmp2)
$g2.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g2.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g2.Clear([System.Drawing.Color]::White)

$fT2 = New-Object System.Drawing.Font("Times New Roman", 15, [System.Drawing.FontStyle]::Bold)
$fBoxT = New-Object System.Drawing.Font("Times New Roman", 12.5, [System.Drawing.FontStyle]::Bold)
$fBoxB = New-Object System.Drawing.Font("Times New Roman", 11, [System.Drawing.FontStyle]::Regular)

$penB2 = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(30, 58, 138), 2.5)
$penArr = New-Object System.Drawing.Pen([System.Drawing.Color]::FromArgb(15, 23, 42), 2.8)
$cap = New-Object System.Drawing.Drawing2D.AdjustableArrowCap(6, 6)
$penArr.CustomEndCap = $cap

$brBlue = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(239, 246, 255))
$brGreen = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(240, 253, 244))
$brYellow = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(254, 249, 195))
$brRed = New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(254, 242, 242))

function Draw-ToulminBox {
    param([int]$x, [int]$y, [int]$w, [int]$h, $brush, [string]$hdr, [string]$txt)
    $g2.FillRectangle($brush, $x, $y, $w, $h)
    $g2.DrawRectangle($penB2, $x, $y, $w, $h)
    $g2.DrawString($hdr, $fBoxT, $bDark, (New-Object System.Drawing.RectangleF(($x+8), ($y+6), ($w-16), 28)), $sfC)
    $g2.DrawLine($penB2, $x, ($y+36), ($x+$w), ($y+36))
    $g2.DrawString($txt, $fBoxB, $bDark, (New-Object System.Drawing.RectangleF(($x+10), ($y+40), ($w-20), ($h-46))), $sfC)
}

$g2.DrawString("GAMBAR 1.2 SKEMA ANATOMI ENAM ELEMEN ARGUMENTASI STEPHEN E. TOULMIN", $fT2, $bDark, (New-Object System.Drawing.RectangleF(0, 15, $w2, 32)), $sfC)

# Data (D) on Left
Draw-ToulminBox 50 75 350 150 $brBlue "DATA (D) - Bukti Langsung" "Bukti Dasar Saintifik & Dalil Naqli yang Dipakai Langsung sebagai Bukti Klaim`n(Fakta Laboratorium/Geologi/Biokimia & Kutipan Ayat Al-Qur'an / Hadis)"

# Qualifier (Q) in Middle-Top
Draw-ToulminBox 515 85 330 130 $brYellow "MODAL QUALIFIER (Q)" "Pembatas Derajat Kepastian Klaim`n('Secara sains modern saat ini...', 'Sejauh bukti fosil yang ditemukan...')"

# Claim (C) on Right
Draw-ToulminBox 960 75 390 150 $brBlue "CLAIM / CONCLUSION (C)" "Pernyataan / Kesimpulan Utama Dakwah`n(Demarkasi Proporsional Sains Modern & Kepatuhan Syariat / Akidah Islam)"

# Arrows D -> Q -> C
$g2.DrawLine($penArr, 400, 150, 512, 150)
$g2.DrawLine($penArr, 845, 150, 957, 150)

# Warrant (W) below D-Q gap
Draw-ToulminBox 240 295 410 145 $brGreen "WARRANT (W) - Jaminan Penalaran" "Jembatan Inferensi ('Since W...')`nKaidah Logika Ilmiah dan Kaidah Ushul Fiqh yang Menghubungkan Data menuju Claim"
$g2.DrawLine($penArr, 445, 295, 445, 155)

# Backing (B) below Warrant
Draw-ToulminBox 240 495 410 145 $brGreen "BACKING (B) - Penjamin Warrant" "Otoritas Field-Dependent yang Dirujuk untuk Menjamin Warrant ('On account of B')`nHukum Fisika/Kimia/Biologi dan Otoritas Wahyu / Maqashid Syariah"
$g2.DrawLine($penArr, 445, 495, 445, 442)

# Rebuttal (R) below Qualifier-Claim
Draw-ToulminBox 740 360 550 175 $brRed "REBUTTAL (R) - Kondisi Pengecualian" "Syarat yang Membatasi Berlakunya Klaim Penutur Sendiri ('Unless R')`nMisalnya: 'kecuali bila ditemukan bukti ilmiah baru' atau 'selama belum ada riset yang membuktikan'`n(Entri Ensiklopedia Littlejohn & Foss menyebutnya Reservation)"
$g2.DrawLine($penArr, 900, 360, 900, 155)

$out2 = Join-Path $assetsDir "skema_toulmin.png"
$bmp2.Save($out2, [System.Drawing.Imaging.ImageFormat]::Png)
$g2.Dispose()
$bmp2.Dispose()

# ==============================================================================
# 3. GENERATE BAGAN 2.1: KERANGKA PEMIKIRAN PENELITIAN (SESUAI JUDUL BARU)
# ==============================================================================
$w3 = 1400
$h3 = 1130
$bmp3 = New-Object System.Drawing.Bitmap($w3, $h3)
$g3 = [System.Drawing.Graphics]::FromImage($bmp3)
$g3.SmoothingMode = [System.Drawing.Drawing2D.SmoothingMode]::AntiAlias
$g3.TextRenderingHint = [System.Drawing.Text.TextRenderingHint]::AntiAliasGridFit
$g3.Clear([System.Drawing.Color]::White)

$sfL = New-Object System.Drawing.StringFormat
$sfL.Alignment = [System.Drawing.StringAlignment]::Near
$sfL.LineAlignment = [System.Drawing.StringAlignment]::Center

function Draw-FlowBox {
    param([int]$x, [int]$y, [int]$w, [int]$h, $brush, [string]$title, [string]$lines, [bool]$center=$true)
    $g3.FillRectangle($brush, $x, $y, $w, $h)
    $g3.DrawRectangle($penB2, $x, $y, $w, $h)
    $g3.DrawString($title, $fBoxT, $bDark, (New-Object System.Drawing.RectangleF(($x+10), ($y+6), ($w-20), 28)), $sfC)
    $g3.DrawLine($penB2, $x, ($y+36), ($x+$w), ($y+36))
    $rectB = New-Object System.Drawing.RectangleF(($x+14), ($y+40), ($w-28), ($h-46))
    if ($center) {
        $g3.DrawString($lines, $fBoxB, $bDark, $rectB, $sfC)
    } else {
        $g3.DrawString($lines, $fBoxB, $bDark, $rectB, $sfL)
    }
}

$g3.DrawString("BAGAN 1.1 KERANGKA PEMIKIRAN PENELITIAN", $fT2, $bDark, (New-Object System.Drawing.RectangleF(0, 12, $w3, 30)), $sfC)

$txt1 = "Realitas Komunikasi Dakwah Sains di Media Sosial: Pertanyaan Saintifik Audiens & Fenomena Cocokologi (Pseudoscience)`nvs Monolog Sains-Islam Profesor Agustino Zulys pada Segmen #BehindTheScience (@agustinozulys730)"
Draw-FlowBox 100 50 1200 100 $brBlue "KONTEKS FENOMENA KOMUNIKASI DAKWAH DIGITAL (DAS SOLLEN & DAS SEIN)" $txt1 $true
$g3.DrawLine($penArr, 700, 150, 700, 185)

$txt2 = "1. Alasan Babi Haram Tidak Seperti yang Selama ini Dipikirkan? (HcpfX82xOBQ | 7 Apr 2026 | 5,54 Juta Views)`n2. Secara Sains Modern, Isra' Mi'raj Memang Terdengar Mustahil (q8DdVYMoock | 20 Jun 2026 | 3,24 Juta Views)`n3. Benarkah Nabi Adam Tingginya 30 Meter? (hklme0_LFdY | 31 Jul 2026 | 2,92 Juta Views)`n4. Benarkah Bulan Pernah Terbelah pada Zaman Nabi Muhammad?? Adakah Bukti Sainsnya? (GbMDZkMLy1A | 8 Okt 2026 | 2,19 Juta Views)`n5. Tape mengandung alkoho [sic], halal atau haram? (seot2HTSCA8 | 31 Mar 2026 | 1,78 Juta Views)"
Draw-FlowBox 100 185 1200 160 (New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(248, 250, 252))) "OBJEK / UNIT ANALISIS: 5 VIDEO YOUTUBE SHORTS #BehindTheScience (>15,7 JUTA VIEWS)" $txt2 $false
$g3.DrawLine($penArr, 700, 345, 700, 380)

$txtP = "Tradisi Retorika dan Teori Argumentasi (Entri Argumentation Theories, Janice Schuetz, dalam Ensiklopedia Teori Komunikasi, Littlejohn & Foss) - Model Toulmin lahir dari filsafat, diadopsi sarjana Speech Communication (Toulmin 2003, hlm. vii-viii)"
Draw-FlowBox 100 380 1200 85 (New-Object System.Drawing.SolidBrush([System.Drawing.Color]::FromArgb(237, 233, 254))) "PAYUNG KEILMUAN: ILMU KOMUNIKASI" $txtP $true
$g3.DrawLine($penArr, 385, 465, 385, 495)
$g3.DrawLine($penArr, 1015, 465, 1015, 495)

Draw-FlowBox 100 495 570 215 $brGreen "PISAU ANALISIS: MODEL TOULMIN (2003)" "- Claim (C): Kesimpulan utama relasi sains dan syariat Islam`n- Data (D): Bukti eksperimen sains atau dalil yang dipakai langsung`n- Warrant (W): Jembatan inferensi ilmiah dan kaidah ushul fiqh`n- Backing (B): Otoritas field-dependent penjamin warrant`n- Modal Qualifier (Q): Pembatas derajat kepastian klaim sains`n- Rebuttal (R): Kondisi pengecualian batas berlakunya klaim" $false

Draw-FlowBox 730 495 570 215 $brGreen "KONSEP PENDUKUNG: RETORIKA & VISUAL" "- Retorika Monologika, Digital Oratory, dan Audience Design`n- Penyampaian Lisan (Intonasi, Penekanan, Jeda, Gestur)`n- Penyajian Visual Pendukung (Teks Layar, Ilustrasi, Sisipan Meme)`n- Prinsip Komunikasi Dakwah Qaulan Sadida (QS. Al-Ahzab: 70) dan Qaulan Baligha (QS. An-Nisa': 63)" $false

$g3.DrawLine($penArr, 670, 602, 728, 602)
$g3.DrawLine($penArr, 730, 602, 672, 602)

$g3.DrawLine($penArr, 300, 710, 260, 760)
$g3.DrawLine($penArr, 700, 710, 700, 760)
$g3.DrawLine($penArr, 1100, 710, 1140, 760)

Draw-FlowBox 80 760 380 145 $brYellow "RUMUSAN MASALAH MINOR 1" "Penerapan Elemen Claim, Data, dan Warrant dalam Pesan Dakwah Profesor Agustino Zulys" $true
Draw-FlowBox 510 760 380 145 $brYellow "RUMUSAN MASALAH MINOR 2" "Penggunaan Backing, Qualifier, dan Rebuttal dalam Memosisikan Bukti Sains dan Syariat" $true
Draw-FlowBox 940 760 380 145 $brYellow "RUMUSAN MASALAH MINOR 3" "Fungsi Unsur Penyampaian Lisan dan Penyajian Visual dalam Menopang Struktur Argumen" $true

$g3.DrawLine($penArr, 270, 905, 500, 955)
$g3.DrawLine($penArr, 700, 905, 700, 955)
$g3.DrawLine($penArr, 1130, 905, 900, 955)

$txtOut = "Pemetaan Struktur Argumentasi Pesan Dakwah Sains-Islam beserta Fungsi Penyampaian Lisan dan Visualnya di YouTube Shorts dalam Kerangka Retorika Dakwah (Qaulan Sadida dan Qaulan Baligha)"
Draw-FlowBox 120 955 1160 125 $brBlue "ARAH ANALISIS & KONTRIBUSI PENELITIAN (PRODI KPI PEMINATAN PUBLIC SPEAKING)" $txtOut $true

$out3 = Join-Path $assetsDir "kerangka_pemikiran_baru.png"
$bmp3.Save($out3, [System.Drawing.Imaging.ImageFormat]::Png)
$g3.Dispose()
$bmp3.Dispose()

Write-Output "Generated all 3 diagrams successfully."
