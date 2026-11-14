#!/bin/sh
# Penjaga ruang kerja AI - folder SEMPRO YUK.
# Menolak AI yang mencatat, mengubah, atau mengirim ke cabang yang bukan miliknya.
# Aturan lengkap: ATURAN_GIT_DAN_RUANG_KERJA_AI.md
# Salinan cadangan berkas ini ada di tools/git-hooks/.

hook="$1"
[ $# -gt 0 ] && shift

DAFTAR="claude gemini antigravity codex cursor chatgpt copilot dito"
DAFTAR_AI="claude gemini antigravity codex cursor chatgpt copilot"
ATURAN="ATURAN_GIT_DAN_RUANG_KERJA_AI.md"

id="${AI_NAMA:-}"
[ -n "$id" ] || id="$(git config --get sempro.ai 2>/dev/null)"
id="$(printf '%s' "$id" | tr 'A-Z' 'a-z' | tr -d ' \r\n')"

tolak() {
  echo >&2 ""
  echo >&2 "[PENJAGA] DITOLAK: $1"
  shift
  for baris in "$@"; do echo >&2 "  $baris"; done
  echo >&2 "  Baca dulu: $ATURAN"
  echo >&2 ""
  exit 1
}

dikenal() {
  for n in $DAFTAR; do [ "$n" = "$1" ] && return 0; done
  return 1
}

wajib_id() {
  [ -n "$id" ] || tolak "belum ada papan nama, jadi tidak jelas AI mana yang bekerja." \
    "Pasang papan namamu dulu:  git config sempro.ai <nama-ai>" \
    "Nama yang sah: $DAFTAR_AI"
  dikenal "$id" || tolak "nama '$id' tidak dikenal." \
    "Nama yang sah: $DAFTAR_AI"
}

# Bolehkah identitas sekarang mengubah cabang $1 ?
boleh_cabang() {
  [ "$id" = dito ] && return 0
  case "$1" in
    main) return 1 ;;
    kerja/*) [ "$1" = "kerja/$id" ] && return 0; return 1 ;;
    *) return 0 ;;
  esac
}

nol() {
  case "$1" in *[!0]*) return 1 ;; *) return 0 ;; esac
}

tolak_cabang() {
  if [ "$1" = main ]; then
    tolak "'$id' tidak boleh mengubah cabang 'main'." \
      "'main' hanya berubah lewat Dito (ACC_JADIKAN_VERSI_RESMI.bat)." \
      "Ruang kerjamu hanya: kerja/$id"
  fi
  tolak "'$id' tidak boleh mengubah cabang '$1'. Itu ruang kerja AI lain." \
    "Ruang kerjamu hanya: kerja/$id" \
    "Untuk memakai hasil AI lain, gabungkan ke ruangmu sendiri:" \
    "  git checkout kerja/$id   lalu   git merge $1"
}

case "$hook" in

pre-commit|pre-merge-commit)
  wajib_id
  [ "$id" = dito ] && exit 0
  cabang="$(git symbolic-ref --short -q HEAD)" || tolak "tidak sedang berada di cabang mana pun." \
    "Masuk ke ruang kerjamu:  git checkout kerja/$id"
  [ "$cabang" = "kerja/$id" ] && exit 0
  tolak "papan nama berbunyi '$id', tetapi cabang yang aktif adalah '$cabang'." \
    "Ruang kerjamu hanya: kerja/$id" \
    "Pindah ke sana (perubahan yang belum dicatat ikut terbawa):" \
    "  git checkout kerja/$id        (bila cabangnya sudah ada)" \
    "  git checkout -b kerja/$id     (bila belum ada)"
  ;;

reference-transaction)
  [ "$1" = prepared ] || exit 0
  while read -r lama baru ref; do
    case "$baru" in ref:*) continue ;; esac
    if nol "$baru"; then
      # Penghapusan. Saat Git merapikan catatannya sendiri (gc / pack-refs) ia juga
      # "menghapus" salinan ref yang sudah dipak; itu bukan penghapusan sungguhan
      # dan ditandai dengan tidak adanya packed-refs.lock.
      [ -e "$(git rev-parse --git-common-dir 2>/dev/null)/packed-refs.lock" ] || continue
    fi
    if [ "$ref" = HEAD ]; then
      ref="$(git symbolic-ref -q HEAD 2>/dev/null)" || continue
    fi
    case "$ref" in
      refs/heads/main|refs/heads/kerja/*)
        kini="$(git rev-parse -q --verify "$ref" 2>/dev/null)"
        [ "$kini" = "$baru" ] && continue
        wajib_id
        cabang="${ref#refs/heads/}"
        boleh_cabang "$cabang" || tolak_cabang "$cabang"
        ;;
      refs/tags/*)
        kini="$(git rev-parse -q --verify "$ref" 2>/dev/null)"
        [ "$kini" = "$baru" ] && continue
        wajib_id
        [ "$id" = dito ] && continue
        penanda="${ref#refs/tags/}"
        [ -z "$kini" ] || tolak "penanda '$penanda' sudah ada. Penanda tidak boleh diubah atau dihapus."
        case "$penanda" in
          "$id"-*) ;;
          *) tolak "penanda buatan '$id' harus diawali '$id-', misalnya $id-2026-11-14." ;;
        esac
        ;;
    esac
  done
  exit 0
  ;;

pre-push)
  while read -r lref lsha rref rsha; do
    case "$rref" in
      refs/heads/*)
        wajib_id
        cabang="${rref#refs/heads/}"
        if nol "$lsha"; then
          [ "$id" = dito ] && continue
          tolak "menghapus cabang '$cabang' di GitHub tidak diizinkan."
        fi
        boleh_cabang "$cabang" || tolak_cabang "$cabang"
        if ! nol "$rsha"; then
          git merge-base --is-ancestor "$rsha" "$lsha" 2>/dev/null || \
            tolak "kiriman ini akan menimpa riwayat '$cabang' yang sudah ada di GitHub." \
              "Ambil dulu yang ada di GitHub:  git fetch origin   lalu   git merge origin/$cabang"
        fi
        ;;
      refs/tags/*)
        wajib_id
        penanda="${rref#refs/tags/}"
        nol "$lsha" && tolak "menghapus penanda '$penanda' di GitHub tidak diizinkan."
        nol "$rsha" || tolak "penanda '$penanda' sudah ada di GitHub dan tidak boleh ditimpa."
        ;;
    esac
  done
  exit 0
  ;;

post-checkout)
  [ "$3" = 1 ] || exit 0
  [ -n "$id" ] || exit 0
  [ "$id" = dito ] && exit 0
  cabang="$(git symbolic-ref --short -q HEAD)" || exit 0
  [ "$cabang" = "kerja/$id" ] && exit 0
  echo >&2 ""
  echo >&2 "[PENJAGA] PERINGATAN: papan nama berbunyi '$id', tetapi sekarang kamu berada di '$cabang'."
  echo >&2 "  Ini bukan ruang kerjamu. Jangan mengubah berkas apa pun di sini."
  echo >&2 "  Kembali ke ruangmu:  git checkout kerja/$id"
  echo >&2 ""
  exit 0
  ;;

esac
exit 0
