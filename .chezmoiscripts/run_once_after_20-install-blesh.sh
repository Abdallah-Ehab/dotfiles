#!/bin/bash
# ble.sh: transient prompt, live syntax colors, history suggestions. Installed per user.
set -e
[[ -f ~/.local/share/blesh/ble.sh ]] && exit 0
echo "rice: installing ble.sh (nightly)"
tmp=$(mktemp -d)
trap 'rm -rf "$tmp"' EXIT
curl -fsSL https://github.com/akinomyoga/ble.sh/releases/download/nightly/ble-nightly.tar.xz | tar -xJf - -C "$tmp"
bash "$tmp"/ble-nightly/ble.sh --install ~/.local/share
