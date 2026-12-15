# KnobPilot @VERSION@

Fork release (blacqvve/KnobPilot) with the KnobOS feature port (PR #21) on top of upstream KnobPilot. Two parts: a macOS bundle (daemon + menu bar app) and a firmware image for the knob. Both are built from the same commit; flash the firmware and install the app together.

## What's new

- Native SwiftUI menu bar + Settings app (General, Wi-Fi, Home Assistant, AI limits); the daemon stays headless and talks to it over a local socket.
- Home Assistant page (entities found by HA label "knob") and a 3D printer page (percent, state, ETA, layer, temps, Pause/Stop).
- Jog Dial page (macOS key/scroll injection through CGEvent).
- Wi-Fi: up to 5 saved networks (strongest visible wins), forget, scan, managed from Settings.
- Menu: KnobOS two-layer icon set, spiral knob walk with haptic wrap, finger drag pan.
- Firmware memory work: LVGL objects in PSRAM, internal RAM after Wi-Fi start 25-31 KB -> 88-91 KB.
- `knobpilot deps` / installer set up the `media-control` helper (Now Playing from any app).
- Tokens (HA) are kept in the login Keychain.

## Install (macOS 14+, Apple Silicon or Intel)

1. Download `KnobPilot-@VERSION@-macos.zip` and unzip it.
2. The app is ad-hoc signed, not notarized. Right-click `install.command` > Open (first time), or run:
   `xattr -dr com.apple.quarantine ~/Downloads/KnobPilot-@VERSION@-macos`
3. The installer needs Python 3.11+ (`brew install python` or python.org), creates `~/.knobpilot/venv`, installs the bundled wheel (network needed for dependencies), copies `KnobPilot.app` (menu bar app + daemon helper in one bundle) to /Applications, removes an old separate `KnobPilot Menu.app`, installs the launchd login agent, tries `brew` for `media-control` (optional) and opens KnobPilot.
4. Permissions (System Settings > Privacy & Security): add `/Applications/KnobPilot.app` to Accessibility and to Full Disk Access, then `launchctl kickstart -k gui/$(id -u)/com.knobpilot.daemon`.

CLI: `~/.knobpilot/venv/bin/knobpilot --help`. Uninstall: `knobpilot uninstall-service`, delete /Applications/KnobPilot.app and `~/.knobpilot`.

## Flash the firmware

The knob has no BOOT button: use the USB-JTAG port (the one that shows up as a serial device when plugged in).

```
pip install esptool
esptool.py --chip esp32s3 --port /dev/cu.usbmodemXXXX write_flash 0x0 knobpilot-fw-@VERSION@.bin
```

The image is a merged bootloader + partition table + app for offset 0x0 (16 MB flash). Stored settings such as Wi-Fi networks may be reset; set them again with `knobpilot wifi set` if the knob does not reconnect.

## Known limits / untested

- Not notarized: Gatekeeper warnings are expected.
- Needs network during install (pip) and Homebrew for the optional Now Playing helper.
- Only one Claude 5h/7d usage pair (from the Claude Code statusline); no Codex, multi-account or hub limits yet.
- Home Assistant, printer and Jog pages are verified in the simulator and unit tests; limited testing on real hardware and real printers.
- The universal app and the clean-machine install were not tested on an Intel Mac or a fresh user account.
- Linux is not covered by this release (build from source).

Checksums: `SHA256SUMS.txt`.
