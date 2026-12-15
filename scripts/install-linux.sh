#!/usr/bin/env bash
# One-shot KnobPilot setup for Omarchy (Arch + Hyprland). Safe to run again.
#   1. packages: playerctl (MPRIS), wtype (key combos); wpctl/hyprctl ship with Omarchy
#   2. udev rules: the logged-in user may use the knob's serial port (ModemManager keeps off it) and
#      /dev/uinput (the Jog page's scroll / zoom / arrow input)
#   3. Python venv + daemon, systemd user service bound to the Hyprland session
#   4. MangoHud for in-game FPS, in every game started from Steam / Battle.net (setup-mangohud.sh)
#   5. Omarchy bar plugin (linux/omarchy-plugin), where the Omarchy shell is present
set -euo pipefail
cd "$(dirname "$0")/.."
root=$PWD

echo "==> packages"
need=()
pkgs=(python playerctl wtype mangohud)
pacman -Qq steam >/dev/null 2>&1 && pkgs+=(lib32-mangohud)   # 32-bit games
for p in "${pkgs[@]}"; do pacman -Qq "$p" >/dev/null 2>&1 || need+=("$p"); done
if ((${#need[@]})); then sudo pacman -S --needed --noconfirm "${need[@]}"; fi

echo "==> udev rules for the knob (303a:1001) and uinput"
rule='SUBSYSTEM=="tty", ATTRS{idVendor}=="303a", ATTRS{idProduct}=="1001", TAG+="uaccess", ENV{ID_MM_DEVICE_IGNORE}="1", SYMLINK+="knobpilot"
KERNEL=="uinput", SUBSYSTEM=="misc", TAG+="uaccess", OPTIONS+="static_node=uinput"'
dst=/etc/udev/rules.d/70-knobpilot.rules
if [[ "$(cat "$dst" 2>/dev/null)" != "$rule" ]]; then
  echo "$rule" | sudo tee "$dst" >/dev/null
  sudo udevadm control --reload-rules
  sudo udevadm trigger --subsystem-match=tty --action=change
  sudo modprobe uinput
  sudo udevadm trigger --subsystem-match=misc --sysname-match=uinput --action=change
fi

echo "==> python venv"
[[ -x host/.venv/bin/python ]] || python -m venv host/.venv
host/.venv/bin/pip install -q --upgrade pip
host/.venv/bin/pip install -q -e host

echo "==> systemd user service"
host/.venv/bin/knobpilot install-service

echo "==> in-game FPS (MangoHud)"
scripts/setup-mangohud.sh

if command -v omarchy >/dev/null; then
  echo "==> Omarchy bar plugin"
  id=io.github.hasanemretonguc.knobpilot
  mkdir -p ~/.config/omarchy/plugins
  ln -sfn "$root/linux/omarchy-plugin" ~/.config/omarchy/plugins/$id
  omarchy bar put $id --section right
fi

echo
echo "Done. Plug the knob in (if the screen stays dark, flip the USB-C plug)."
echo "Logs:   journalctl --user -u knobpilot -f"
echo "Status: $root/host/.venv/bin/knobpilot status"
