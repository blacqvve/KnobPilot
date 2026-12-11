#!/bin/bash
# ./build.sh          builds build/KnobPilot Menu.app
# ./build.sh install  (add --no-deps or KNOBPILOT_NO_DEPS=1 to skip the media-control brew step)
#                     also copies it to ~/Applications, sets "menubar": false in ~/.knobpilot/config.json
#                     (the daemon's own PyObjC menu bar would be a second icon) and launches it.
set -euo pipefail
cd "$(dirname "$0")"
APP="build/KnobPilot Menu.app"
swift build -c release 2>&1 | tail -5
rm -rf "$APP"; mkdir -p "$APP/Contents/MacOS"
cp .build/release/KnobPilotMenu "$APP/Contents/MacOS/"
cp Info.plist "$APP/Contents/"
# Fixed designated requirement: a rebuilt binary keeps the same identity for Keychain / login item grants.
codesign --force --deep -s - -r='designated => identifier "com.knobpilot.menu"' "$APP"
echo "Built: $PWD/$APP"

MODE="${1:-}"; NODEPS="${KNOBPILOT_NO_DEPS:-}"
for a in "$@"; do [ "$a" = "--no-deps" ] && NODEPS=1; done

if [ "$MODE" = "install" ]; then
    if [ -z "$NODEPS" ]; then
        # Now Playing helper (non-fatal): the `knobpilot deps` CLI from the repo venv, else brew directly.
        KP="$(cd ../.. && pwd)/host/.venv/bin/knobpilot"
        if [ -x "$KP" ]; then
            "$KP" deps || echo "Warning: media-control not installed; run '$KP deps' later (only Spotify/Apple Music work without it)."
        else
            BREW="$(command -v brew || ls /opt/homebrew/bin/brew /usr/local/bin/brew 2>/dev/null | head -1 || true)"
            if [ -n "$BREW" ] && ! command -v media-control >/dev/null 2>&1 && [ ! -x /opt/homebrew/bin/media-control ] && [ ! -x /usr/local/bin/media-control ]; then
                { "$BREW" tap ungive/media-control && "$BREW" install media-control; } || echo "Warning: media-control install failed."
            elif [ -z "$BREW" ]; then
                echo "Warning: Homebrew missing; install it from https://brew.sh then: brew tap ungive/media-control && brew install media-control"
            fi
        fi
    fi
    DEST="$HOME/Applications/KnobPilot Menu.app"
    mkdir -p "$HOME/Applications" "$HOME/.knobpilot"
    osascript -e 'tell application id "com.knobpilot.menu" to quit' >/dev/null 2>&1 || true
    pkill -x KnobPilotMenu 2>/dev/null || true
    sleep 1
    rm -rf "$DEST"; cp -R "$APP" "$DEST"
    python3 - <<'PY'
import json, os
p = os.path.expanduser("~/.knobpilot/config.json")
try:
    d = json.load(open(p))
except (OSError, ValueError):
    d = {}
d["menubar"] = False
tmp = p + ".tmp"
json.dump(d, open(tmp, "w"), indent=2)
os.replace(tmp, p)
print('config.json: "menubar": false (restart the daemon: launchctl kickstart -k gui/%d/com.knobpilot.daemon)' % os.getuid())
PY
    open "$DEST"
    echo "Installed and launched: $DEST"
fi
