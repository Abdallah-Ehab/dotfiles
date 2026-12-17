#!/bin/bash
# Packages the rice needs. Runs once per machine (chezmoi remembers it).
set -e
need=()
for p in kitty starship fastfetch python-pillow jq; do
  pacman -Q "$p" &>/dev/null || need+=("$p")
done
if ((${#need[@]})); then
  echo "rice: installing ${need[*]}"
  if command -v omarchy &>/dev/null; then omarchy pkg add "${need[@]}"; else sudo pacman -S --needed "${need[@]}"; fi
fi
