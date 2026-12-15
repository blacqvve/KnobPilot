#!/bin/bash
# ./build.sh          swift build only (compile check)
# ./build.sh install  builds and installs the single /Applications/KnobPilot.app (menu bar app + daemon helper)
#                     through `knobpilot install-service` (one builder), sets "menubar": false in
#                     ~/.knobpilot/config.json (the daemon's own PyObjC menu bar would be a second icon),
#                     removes the old ~/Applications/KnobPilot Menu.app and launches the app.
#                     Add --no-deps or KNOBPILOT_NO_DEPS=1 to skip the media-control brew step.
set -euo pipefail
cd "$(dirname "$0")"
MODE="${1:-}"; NODEPS="${KNOBPILOT_NO_DEPS:-}"
for a in "$@"; do [ "$a" = "--no-deps" ] && NODEPS=1; done

if [ "$MODE" != "install" ]; then swift build -c release 2>&1 | tail -5; exit 0; fi

KP="$(cd ../.. && pwd)/host/.venv/bin/knobpilot"
[ -x "$KP" ] || { echo "Missing $KP: create the host venv first (see README)."; exit 1; }
mkdir -p "$HOME/.knobpilot"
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
print('config.json: "menubar": false')
PY
"$KP" install-service ${NODEPS:+--no-deps}
