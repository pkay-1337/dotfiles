#!/bin/bash

start_if_missing() {
    local name=$1
    shift
    if ! pgrep -x "$name" >/dev/null 2>&1; then
        "$@" &
    fi
}

# Start the compositor (fixes the pavucontrol freeze)
start_if_missing picom picom

# Auto-changing wallpaper daemon
if ! pgrep -f "wallpaper-daemon.sh daemon" >/dev/null 2>&1; then
    ~/.config/qtile/wallpaper-daemon.sh daemon &
fi

# Lock the screen after 5 minutes of inactivity using slock (blank display while locked)
start_if_missing xautolock xautolock -time 5 -detectsleep -notify 20 \
    -notifier "sh -c 'notify-send -u normal \"Screen locking in 20 seconds\"'" \
    -locker "sh -c 'xset dpms force off; exec slock'"

# Any other apps you want on boot
start_if_missing nm-applet nm-applet
start_if_missing dunst dunst

if ! pgrep -f battery-watch.sh >/dev/null 2>&1; then
    ~/.local/bin/battery-watch.sh &
fi
