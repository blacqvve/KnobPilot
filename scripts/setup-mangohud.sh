#!/usr/bin/env bash
# In-game FPS on the knob with no per-game launch options. Safe to run again.
#   1. MangoHud.conf logs every Vulkan game (Proton included) to the folder the daemon watches
#   2. the game launchers start with MANGOHUD=1, which every game they start inherits.
#      Not set session-wide: GTK and browsers use Vulkan too and would pass for games.
set -euo pipefail

logs=$HOME/.cache/mangohud-logs          # host/knobpilot/gaming.py LOG_DIR
conf=${XDG_CONFIG_HOME:-$HOME/.config}/MangoHud/MangoHud.conf
apps=${XDG_DATA_HOME:-$HOME/.local/share}/applications

mkdir -p "$logs" "$(dirname "$conf")" "$apps"
# A new config only logs (invisible HUD); an existing one keeps its looks and gains the logging keys.
[[ -f $conf ]] || printf 'fps_only\nalpha=0\nbackground_alpha=0\n' >"$conf"
[[ ! -s $conf || -z $(tail -c1 "$conf") ]] || echo >>"$conf"
for kv in "output_folder=$logs" autostart_log=1 log_interval=500; do
  grep -q "^${kv%%=*}\b" "$conf" || echo "$kv" >>"$conf"
done

# a user copy overrides the system entry
[[ -f $apps/steam.desktop || ! -f /usr/share/applications/steam.desktop ]] ||
  cp /usr/share/applications/steam.desktop "$apps/"

# Steam (menu entry and game shortcuts) and Omarchy's Battle.net. Heroic has its own MangoHud switch.
shopt -s nullglob
for f in "$apps"/*.desktop; do
  sed -i -E 's#^Exec=((/usr/bin/)?steam( |$)|omarchy-launch-battlenet)#Exec=env MANGOHUD=1 \1#' "$f"
done
update-desktop-database "$apps" 2>/dev/null || true

echo "MangoHud logging set up. Quit Steam completely and start it again from the app menu."
