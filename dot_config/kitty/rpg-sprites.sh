# Dialogue portrait: an animated portrait (random GIF/PNG from
# ~/.config/kitty/sprites/) sits at the right edge beside the prompt you are
# typing at, like an RPG dialogue box. Only one is ever shown: it is removed
# when you press Enter, so it never covers command output or the history.
# Sourced from ~/.bashrc. Toggle in a shell with: rpg off | rpg on
#
# How: each sprite is split once into PNG frames (cached in ~/.cache/rpg-sprites).
# Before each prompt the frames are sent to kitty by file path and the image is
# placed at the cursor without moving it. No cursor-position queries, so it
# can't confuse ble.sh.

RPG_SPRITE_DIR="${RPG_SPRITE_DIR:-$HOME/.config/kitty/sprites}"
RPG_SPRITE_W=${RPG_SPRITE_W:-19}  # width in cells (about 2.75 x height keeps a square image square)
RPG_SPRITE_H=${RPG_SPRITE_H:-7}   # height in cells (prompt is 3 rows; the rest hangs below it)
RPG_IMAGE_ID=7340033              # fixed kitty image id, so the old portrait can be removed
RPG_CACHE="$HOME/.cache/rpg-sprites"

rpg() {
  case $1 in
    off) RPG_SPRITES_OFF=1; __rpg_hide ;;
    on) unset RPG_SPRITES_OFF ;;
    *) echo "usage: rpg on|off" ;;
  esac
}

# Remove the portrait (image and placement) from the screen
__rpg_hide() {
  printf '\e_Ga=d,d=I,i=%d,q=2\e\\' "$RPG_IMAGE_ID" >/dev/tty
}

__rpg_b64() { printf '%s' "$1" | base64 -w0; }

# Send all frames of a sprite to kitty as image $RPG_IMAGE_ID and start its animation
__rpg_send() {
  local src=$1 name dir
  name=$(basename "$src")
  dir="$RPG_CACHE/$name.k1.$(stat -c %Y "$src")"  # k1: frames have the black background keyed out
  if [[ ! -f $dir/durations ]]; then
    rm -rf "$RPG_CACHE/$name".*
    python3 -I ~/.config/kitty/rpg-frames.py "$src" "$dir" 2>/dev/null || return 1
  fi
  local -a durs
  mapfile -t durs <"$dir/durations"
  local i n=${#durs[@]}
  printf '\e_Ga=t,f=100,t=f,i=%d,q=2;%s\e\\' "$RPG_IMAGE_ID" "$(__rpg_b64 "$dir/0.png")"
  for ((i = 1; i < n; i++)); do
    printf '\e_Ga=f,f=100,t=f,i=%d,z=%d,q=2;%s\e\\' "$RPG_IMAGE_ID" "${durs[i]}" "$(__rpg_b64 "$dir/$i.png")"
  done
  if ((n > 1)); then
    printf '\e_Ga=a,i=%d,r=1,z=%d,q=2\e\\' "$RPG_IMAGE_ID" "${durs[0]}"   # first frame's duration
    printf '\e_Ga=a,i=%d,s=3,v=1,q=2\e\\' "$RPG_IMAGE_ID"                  # play, loop forever
  fi
}

__rpg_sprite() {
  local status=$?
  __rpg_hide
  [[ -n $RPG_SPRITES_OFF ]] && return $status
  ((COLUMNS < 60)) && return $status

  local had_ng=0
  shopt -q nullglob && had_ng=1
  shopt -s nullglob
  local sprites=("$RPG_SPRITE_DIR"/*.gif "$RPG_SPRITE_DIR"/*.png)
  ((had_ng)) || shopt -u nullglob
  ((${#sprites[@]})) || return $status
  local f=${sprites[RANDOM % ${#sprites[@]}]}

  {
    __rpg_send "$f" || return $status
    # Make sure the rows below exist (scrolls at the bottom of the screen), then come back up
    local i down=$((RPG_SPRITE_H - 1))
    for ((i = 0; i < down; i++)); do printf '\n'; done
    ((down > 0)) && printf '\e[%dA' "$down"
    # Jump to the right edge, place the image at the cursor without moving it (C=1), go back
    printf '\e[%dG\e_Ga=p,i=%d,p=1,c=%d,r=%d,C=1,z=1,q=2\e\\\r' \
      "$((COLUMNS - RPG_SPRITE_W))" "$RPG_IMAGE_ID" "$RPG_SPRITE_W" "$RPG_SPRITE_H"
  } >/dev/tty
  return $status
}

if [[ $TERM == xterm-kitty && -z $CLAUDECODE && $(declare -p PROMPT_COMMAND 2>/dev/null) == "declare -a"* ]]; then
  [[ " ${PROMPT_COMMAND[*]} " == *" __rpg_sprite "* ]] || PROMPT_COMMAND=(__rpg_sprite "${PROMPT_COMMAND[@]}")
  # Hide the portrait as soon as a command starts (ble.sh hook; ble.sh is loaded earlier in ~/.bashrc)
  if [[ ${BLE_VERSION-} ]] && declare -F blehook >/dev/null; then
    blehook PREEXEC+=__rpg_hide
  else
    PS0='$(__rpg_hide)'"${PS0-}"
  fi
fi
