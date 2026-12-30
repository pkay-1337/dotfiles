#!/usr/bin/env bash
set -u

lock="Lock"
logout="Logout (return to ly)"
suspend="Suspend"
reboot="Reboot"
shutdown="Shutdown"

chosen=$(printf '%s\n' "$lock" "$logout" "$suspend" "$reboot" "$shutdown" \
  | rofi -dmenu -i -p "Power") || exit 0
[ -z "$chosen" ] && exit 0

confirm() {
  local answer
  answer=$(printf 'No\nYes\n' | rofi -dmenu -i -p "$1") || exit 0
  [ "$answer" = "Yes" ]
}

case "$chosen" in
  "$lock")     slock ;;
  "$logout")   qtile cmd-obj -o cmd -f shutdown || loginctl terminate-session "$XDG_SESSION_ID" ;;
  "$suspend")  slock & sleep 0.3; systemctl suspend ;;
  "$reboot")   confirm "Reboot now?" && systemctl reboot ;;
  "$shutdown") confirm "Power off now?" && systemctl poweroff ;;
esac
