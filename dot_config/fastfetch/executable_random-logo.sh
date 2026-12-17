#!/bin/bash
# fastfetch with a random image logo from ~/.config/fastfetch/logos/ (PNG files).
# The image is sized in terminal cells to keep its aspect ratio and fit beside
# the info box. Extra arguments are passed on to fastfetch.

LOGO_DIR="$HOME/.config/fastfetch/logos"
MAX_ROWS=12      # tallest a logo may be, in rows (the info box is about 12 rows)
MAX_COLS=34      # widest a logo may be, in columns
CELL_RATIO=262   # cell height / cell width x100 (JetBrainsMono 16pt at 118% line height)

shopt -s nullglob
logos=("$LOGO_DIR"/*.png)
((${#logos[@]})) || exec fastfetch "$@"
logo=${logos[RANDOM % ${#logos[@]}]}

# Width and height live in the PNG header at bytes 16-23 (big-endian)
read -r w h < <(od -An -tu1 -j16 -N8 "$logo" | awk '{print $1*16777216+$2*65536+$3*256+$4, $5*16777216+$6*65536+$7*256+$8}')
((w > 0 && h > 0)) || exec fastfetch "$@"

# Fit inside MAX_COLS x MAX_ROWS while keeping the aspect ratio
rows=$MAX_ROWS
cols=$(((w * rows * CELL_RATIO) / (h * 100)))
if ((cols > MAX_COLS)); then
  cols=$MAX_COLS
  rows=$(((h * cols * 100) / (w * CELL_RATIO)))
fi
((rows < 1)) && rows=1

# Center short (wide) logos against the info box
top=$(((MAX_ROWS - rows) / 2 + 1))

exec fastfetch --logo-type kitty-direct --logo "$logo" \
  --logo-width "$cols" --logo-height "$rows" --logo-padding-top "$top" "$@"
