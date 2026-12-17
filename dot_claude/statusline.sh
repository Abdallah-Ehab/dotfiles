#!/usr/bin/env bash
# Powerline status line for Claude Code. ANSI 16-color palette (follows terminal theme).
input=$(cat)

IFS=$'\x1f' read -r model cwd pct cost < <(
  echo "$input" | jq -r '[
    (.model.display_name // "Claude"),
    (.workspace.current_dir // .cwd // ""),
    (.context_window.used_percentage // "" | tostring),
    (.cost.total_cost_usd // "" | tostring)
  ] | join("\u001f")'
)

SEP=$''
ICON_MODEL=$'\U000f06a9'
ICON_DIR=$''
ICON_GIT=$''
RESET=$'\e[0m'

out=""
prev=""
# seg BG FG TEXT
seg() {
  local bg=$1 fg=$2 text=$3
  if [ -n "$prev" ]; then
    out+=$'\e[38;5;'"${prev}"';48;5;'"${bg}"'m'"$SEP"
  fi
  out+=$'\e[38;5;'"${fg}"';48;5;'"${bg}"'m'" ${text} "
  prev=$bg
}

seg 4 0 "${ICON_MODEL} ${model}"

[ -z "$cwd" ] && cwd=$PWD
seg 6 0 "${ICON_DIR} $(basename "$cwd")"

if [ -d "$cwd" ] && branch=$(git -C "$cwd" --no-optional-locks symbolic-ref --short -q HEAD 2>/dev/null || git -C "$cwd" --no-optional-locks rev-parse --short HEAD 2>/dev/null); [ -n "$branch" ]; then
  dirty=""
  [ -n "$(git -C "$cwd" --no-optional-locks status --porcelain 2>/dev/null | head -n1)" ] && dirty="*"
  seg 5 0 "${ICON_GIT} ${branch}${dirty}"
fi

if [ -n "$pct" ]; then
  p=$(printf '%.0f' "$pct" 2>/dev/null || echo 0)
  [ "$p" -gt 100 ] && p=100
  [ "$p" -lt 0 ] && p=0
  filled=$(( (p * 10 + 50) / 100 ))
  bar=""
  for ((i = 0; i < 10; i++)); do
    if [ $i -lt $filled ]; then bar+="▰"; else bar+="▱"; fi
  done
  if [ "$p" -lt 50 ]; then c=2; elif [ "$p" -lt 80 ]; then c=3; else c=1; fi
  seg 0 "$c" "${bar} ${p}%"
fi

if [ -n "$cost" ]; then
  seg 8 7 "$(printf '$%.2f' "$cost")"
fi

out+="${RESET}"$'\e[38;5;'"${prev}"'m'"${SEP}${RESET}"
printf '%s\n' "$out"
