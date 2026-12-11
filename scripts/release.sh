#!/bin/bash
# scripts/release.sh <version>   e.g. 0.2.0-knobos   -> dist/<version>/
# SKIP_FW_BUILD=1 reuses firmware/build. Does not push, tag or publish anything.
set -euo pipefail
VER="${1:?usage: scripts/release.sh <version> (e.g. 0.2.0-knobos)}"
BASE="${VER%%-*}"            # numeric part, valid for PEP 440 and CFBundleShortVersionString
ROOT="$(cd "$(dirname "$0")/.." && pwd)"; cd "$ROOT"
OUT="$ROOT/dist/$VER"; STAGE="$(mktemp -d)/KnobPilot-$VER-macos"
rm -rf "$OUT"; mkdir -p "$OUT" "$STAGE"

echo "== versions ($VER, python/plist $BASE)"
sed -i '' -E "s/^version = \".*\"/version = \"$BASE\"/" host/pyproject.toml
sed -i '' -E "s/(KNOBPILOT_FW_VERSION )\".*\"/\1\"$VER\"/" firmware/main/ui.h
sed -i '' -E "s|(<key>CFBundleShortVersionString</key><string>)[^<]*|\1$BASE|" macos/KnobPilotMenu/Info.plist
sed -i '' -E "s/(\"CFBundleShortVersionString\": )\"[^\"]*\"/\1\"$BASE\"/" host/knobpilot/cli.py

echo "== wheel"
WH="$(mktemp -d)"; rm -rf host/build
python3 -m pip wheel ./host --no-deps -w "$WH" -q
rm -rf host/build; cp "$WH"/knobpilot-*.whl "$STAGE/"

echo "== launcher app"
L="$STAGE/KnobPilot.app"; mkdir -p "$L/Contents/MacOS" "$L/Contents/Resources"
clang -O2 -arch arm64 -arch x86_64 -o "$L/Contents/MacOS/KnobPilot" host/macos/launcher.c
shasum -a 256 host/macos/launcher.c | cut -d' ' -f1 > "$L/Contents/Resources/launcher.sha256"
python3 - "$L/Contents/Info.plist" "$BASE" <<'PY'
import plistlib, sys
plistlib.dump({"CFBundleIdentifier": "com.knobpilot.daemon", "CFBundleName": "KnobPilot", "CFBundleExecutable": "KnobPilot",
  "CFBundlePackageType": "APPL", "CFBundleShortVersionString": sys.argv[2], "CFBundleVersion": "1",
  "LSUIElement": True, "LSBackgroundOnly": True}, open(sys.argv[1], "wb"))
PY
codesign --force --sign - --identifier com.knobpilot.daemon "$L"

echo "== menu app (universal)"
( cd macos/KnobPilotMenu
  if swift build -c release --arch arm64 --arch x86_64 2>&1 | tail -3; then BIN=.build/apple/Products/Release/KnobPilotMenu; else BIN=""; fi
  [ -f "${BIN:-/nonexistent}" ] || { echo "universal build failed, falling back to arm64"; swift build -c release 2>&1 | tail -3; BIN=.build/release/KnobPilotMenu; }
  A="$STAGE/KnobPilot Menu.app"; mkdir -p "$A/Contents/MacOS"
  cp "$BIN" "$A/Contents/MacOS/"; cp Info.plist "$A/Contents/"
  codesign --force --deep -s - -r='designated => identifier "com.knobpilot.menu"' "$A"
  lipo -archs "$A/Contents/MacOS/KnobPilotMenu" )

cp scripts/release/install.command "$STAGE/"; chmod +x "$STAGE/install.command"
cat > "$STAGE/README.txt" <<TXT
KnobPilot $VER for macOS. Double-click install.command (first time: right-click > Open, the apps are ad-hoc signed, not notarized).
If macOS says the file is damaged or blocked:  xattr -dr com.apple.quarantine "<this folder>"
TXT
( cd "$(dirname "$STAGE")" && ditto -c -k --keepParent "KnobPilot-$VER-macos" "$OUT/KnobPilot-$VER-macos.zip" )

echo "== firmware"
if [ -z "${SKIP_FW_BUILD:-}" ]; then
  ( cd "$HOME/esp/esp-idf"; export PATH=/usr/bin:$PATH; . ./export.sh >/dev/null 2>&1; cd "$ROOT/firmware"; idf.py build 2>&1 | tail -4 )
fi
( cd "$ROOT/firmware/build"
  ( cd "$HOME/esp/esp-idf"; export PATH=/usr/bin:$PATH; . ./export.sh >/dev/null 2>&1; cd "$ROOT/firmware/build"
    python -m esptool --chip esp32s3 merge_bin -o "$OUT/knobpilot-fw-$VER.bin" @flash_args >/dev/null ) )

if [ -f "$ROOT/scripts/release/RELEASE_NOTES.md" ]; then sed "s/@VERSION@/$VER/g" "$ROOT/scripts/release/RELEASE_NOTES.md" > "$OUT/RELEASE_NOTES.md"; fi
( cd "$OUT" && shasum -a 256 KnobPilot-*.zip knobpilot-fw-*.bin > SHA256SUMS.txt )
ls -l "$OUT"
