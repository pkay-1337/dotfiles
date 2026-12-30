#!/usr/bin/env bash
# Gruvbox Wallpaper Auto-Changer Daemon

WALLPAPER_DIR="${HOME}/wallpaper"
STATE_FILE="${HOME}/.cache/current_wallpaper"
INTERVAL="${WALLPAPER_INTERVAL:-300}" # Default: 5 minutes (300 seconds)
PID_FILE="${HOME}/.cache/wallpaper_daemon.pid"

mkdir -p "${HOME}/.cache"

set_random_wallpaper() {
    local current=""
    if [[ -f "${STATE_FILE}" ]]; then
        current=$(cat "${STATE_FILE}")
    fi

    # Find all images
    mapfile -t walls < <(find "${WALLPAPER_DIR}" -maxdepth 1 -type f \( -iname "*.png" -o -iname "*.jpg" -o -iname "*.jpeg" \))

    if [[ ${#walls[@]} -eq 0 ]]; then
        exit 1
    fi

    # Pick a random one different from current
    local chosen=""
    local attempts=0
    while [[ $attempts -lt 10 ]]; do
        local idx=$((RANDOM % ${#walls[@]}))
        chosen="${walls[$idx]}"
        if [[ "${chosen}" != "${current}" || ${#walls[@]} -le 1 ]]; then
            break
        fi
        ((attempts++))
    done

    # Apply wallpaper
    feh --bg-fill "${chosen}"
    echo "${chosen}" > "${STATE_FILE}"

    # Notify (optional low priority notification)
    if [[ "$1" == "--notify" ]]; then
        local bname
        bname=$(basename "${chosen}" | sed -E 's/^(gruvbox_|custom_gruvbox_)//; s/\.[^.]+$//; s/_/ /g')
        notify-send -u low "Wallpaper" "${bname}" 2>/dev/null || true
    fi
}

case "$1" in
    next)
        set_random_wallpaper --notify
        ;;
    current)
        if [[ -f "${STATE_FILE}" ]]; then
            cat "${STATE_FILE}"
        fi
        ;;
    daemon)
        # Avoid duplicate daemons
        if [[ -f "${PID_FILE}" ]]; then
            old_pid=$(cat "${PID_FILE}")
            if kill -0 "${old_pid}" 2>/dev/null; then
                kill "${old_pid}" 2>/dev/null || true
            fi
        fi
        echo "$$" > "${PID_FILE}"

        # Set first wallpaper immediately
        set_random_wallpaper

        # Loop forever
        while true; do
            sleep "${INTERVAL}"
            set_random_wallpaper
        done
        ;;
    *)
        # Default behavior: run next once
        set_random_wallpaper
        ;;
esac
