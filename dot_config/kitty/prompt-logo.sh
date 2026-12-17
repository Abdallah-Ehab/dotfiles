# Brand of Sacrifice in the prompt, using kitty's Unicode-placeholder images:
# kitty draws image 9109761 wherever text contains U+10EEEE in color #8b0101
# (that color *is* the image id). starship.toml prints two such cells.
# The image is re-sent before every prompt (tiny, from a file) so it survives
# `clear`/`reset`.
__PROMPT_LOGO_FILE="$HOME/.config/kitty/prompt-logo.png"
__PROMPT_LOGO_B64=$(printf '%s' "$__PROMPT_LOGO_FILE" | base64 -w0)

__prompt_logo() {
  local status=$?
  printf '\e_Ga=T,U=1,i=9109761,f=100,t=f,c=2,r=1,q=2;%s\e\\' "$__PROMPT_LOGO_B64"
  return $status
}

if [[ $TERM == xterm-kitty && -z $CLAUDECODE && -f $__PROMPT_LOGO_FILE && $(declare -p PROMPT_COMMAND 2>/dev/null) == "declare -a"* ]]; then
  [[ " ${PROMPT_COMMAND[*]} " == *" __prompt_logo "* ]] || PROMPT_COMMAND=(__prompt_logo "${PROMPT_COMMAND[@]}")
fi
