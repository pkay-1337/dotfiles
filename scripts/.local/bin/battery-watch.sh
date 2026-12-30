#!/bin/bash

BAT="/sys/class/power_supply/BAT0"
CHECK_INTERVAL=30
LOW=20
CRITICAL=10

notify() {
    notify-send -u "$1" -a "Battery" "$2" "$3"
}

[ -r "$BAT/capacity" ] || exit 0

last_status=$(cat "$BAT/status")
notified_low=""
notified_critical=""

while true; do
    status=$(cat "$BAT/status")
    capacity=$(cat "$BAT/capacity")

    case "$status" in
        Discharging)
            if [ "$capacity" -le "$CRITICAL" ] && [ -z "$notified_critical" ]; then
                notify critical "Battery critical" "${capacity}% — plug in now!"
                notified_critical=1
            elif [ "$capacity" -le "$LOW" ] && [ -z "$notified_low" ]; then
                notify critical "Battery low" "${capacity}% remaining — plug in soon."
                notified_low=1
            fi
            ;;
        Charging)
            notified_low=""
            notified_critical=""
            [ "$last_status" != "Charging" ] && notify normal "Charging" "Battery charging (${capacity}%)."
            ;;
        Full)
            [ "$last_status" != "Full" ] && notify normal "Battery full" "Charged to ${capacity}%."
            ;;
    esac

    last_status="$status"
    sleep "$CHECK_INTERVAL"
done