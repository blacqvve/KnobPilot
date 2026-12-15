#!/bin/bash
# KnobPilot macOS installer (double-click). Works from the unzipped release folder, no git checkout needed.
# Test mode: KP_DRY_RUN=1 (with HOME=/tmp/x) installs only the venv + wheel and copies the apps to $KP_APPS,
# without touching /Applications, launchd, brew or opening anything.
set -uo pipefail
HERE="$(cd "$(dirname "$0")" && pwd)"
DRY="${KP_DRY_RUN:-}"
KP_HOME="$HOME/.knobpilot"
VENV="$KP_HOME/venv"
if [ -n "$DRY" ]; then APPS_DST="${KP_APPS:-$HOME/kp-apps}"; USER_APPS="$APPS_DST/user"; else APPS_DST="/Applications"; USER_APPS="$HOME/Applications"; fi

say() { printf '\n==> %s\n' "$*"; }
die() { printf '\nERROR: %s\n' "$*" >&2; [ -z "$DRY" ] && read -r -p "Press Return to close." _; exit 1; }

say "Looking for Python >= 3.11"
PY=""
for c in python3.14 python3.13 python3.12 python3.11 python3 /opt/homebrew/bin/python3 /usr/local/bin/python3; do
  p="$(command -v "$c" 2>/dev/null || true)"; [ -x "$p" ] || continue
  if "$p" -c 'import sys; sys.exit(0 if sys.version_info >= (3,11) else 1)' 2>/dev/null; then PY="$p"; break; fi
done
[ -n "$PY" ] || die "Python 3.11 or newer not found. Install it with Homebrew (brew install python) or from https://www.python.org/downloads/macos/ and run this again."
echo "Using $PY ($("$PY" -V))"

WHEEL="$(ls "$HERE"/knobpilot-*.whl 2>/dev/null | head -1)"
[ -n "$WHEEL" ] || die "knobpilot wheel not found next to install.command."

say "Creating the virtual environment in $VENV"
mkdir -p "$KP_HOME"
"$PY" -m venv "$VENV" || die "venv creation failed."
"$VENV/bin/python" -m pip install --quiet --upgrade pip >/dev/null 2>&1 || true
"$VENV/bin/python" -m pip install --upgrade "$WHEEL" || die "pip install failed (network needed to fetch dependencies)."
"$VENV/bin/knobpilot" --help >/dev/null || die "knobpilot does not start."

say "Installing the app"
mkdir -p "$APPS_DST" "$USER_APPS"
if [ -z "$DRY" ]; then
  osascript -e 'tell application id "com.knobpilot.daemon" to quit' >/dev/null 2>&1 || true
  osascript -e 'tell application id "com.knobpilot.menu" to quit' >/dev/null 2>&1 || true   # old separate menu app
  pkill -x KnobPilot 2>/dev/null || true; pkill -x KnobPilotMenu 2>/dev/null || true
  launchctl bootout "gui/$(id -u)/com.knobpilot.daemon" >/dev/null 2>&1 || true
  sleep 1
fi
rm -rf "$APPS_DST/KnobPilot.app" "$USER_APPS/KnobPilot Menu.app"   # the old menu app is merged into KnobPilot.app
ditto "$HERE/KnobPilot.app" "$APPS_DST/KnobPilot.app" || die "Could not copy KnobPilot.app to $APPS_DST (permissions?)."
xattr -dr com.apple.quarantine "$APPS_DST/KnobPilot.app" 2>/dev/null || true

say "Config: menubar false (the Swift menu app replaces the daemon's own menu bar)"
"$VENV/bin/python" - <<'PYEOF'
import json, os
p = os.path.expanduser("~/.knobpilot/config.json")
try: d = json.load(open(p))
except (OSError, ValueError): d = {}
d["menubar"] = False
tmp = p + ".tmp"; json.dump(d, open(tmp, "w"), indent=2); os.replace(tmp, p)
print("config.json updated")
PYEOF

if [ -n "$DRY" ]; then
  echo "DRY RUN done: venv $VENV, apps in $APPS_DST and $USER_APPS (launchd, brew and app launch skipped)."
  exit 0
fi

say "Installing the login service (launchd agent using $VENV)"
"$VENV/bin/knobpilot" install-service --no-deps || echo "Warning: service install failed."

say "Now Playing helper (media-control via Homebrew, optional)"
"$VENV/bin/knobpilot" deps || echo "Warning: media-control not installed. Later: $VENV/bin/knobpilot deps (only Spotify/Apple Music work without it)."

open "$APPS_DST/KnobPilot.app"

cat <<MSG

Done. Two permissions are still needed (System Settings > Privacy & Security):
  1. Accessibility          -> + -> /Applications/KnobPilot.app
  2. Full Disk Access       -> + -> /Applications/KnobPilot.app
Then restart the daemon:  launchctl kickstart -k gui/$(id -u)/com.knobpilot.daemon
CLI: $VENV/bin/knobpilot --help   (add $VENV/bin to your PATH if you like)
MSG
read -r -p "Press Return to close." _
