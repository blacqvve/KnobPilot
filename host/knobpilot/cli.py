"""knobpilot CLI. Imports are lazy so `knobpilot hook` starts fast."""
from __future__ import annotations

import argparse
import json
import os
import shlex
import shutil
import sys
import time
from pathlib import Path

SETTINGS = Path.home() / ".claude" / "settings.json"
HOOK_EVENTS = {
    # event: (matcher, timeout seconds)
    "PermissionRequest": ("*", 60),
    "Notification": ("*", 5),
    "Stop": (None, 5),
    "UserPromptSubmit": (None, 5),
    "SessionStart": ("*", 5),
    "SessionEnd": ("*", 5),
}
MARKER = "knobpilot hook"


def hook_command() -> str:
    return f"{shlex.quote(sys.executable)} -m knobpilot hook"


def hooks_block() -> dict:
    block = {}
    for event, (matcher, timeout) in HOOK_EVENTS.items():
        group = {"hooks": [{"type": "command", "command": hook_command(), "timeout": timeout}]}
        if matcher is not None:
            group = {"matcher": matcher, **group}
        block[event] = [group]
    return block


def _strip_ours(groups: list) -> list:
    out = []
    for g in groups:
        hooks = [h for h in g.get("hooks", []) if MARKER not in h.get("command", "")]
        if hooks:
            out.append({**g, "hooks": hooks})
    return out


def cmd_install_hooks(args) -> None:
    block = hooks_block()
    if not args.apply:
        print("Add this under \"hooks\" in ~/.claude/settings.json, or run with --apply to merge it in:\n")
        print(json.dumps(block, indent=2))
        return
    settings = json.loads(SETTINGS.read_text()) if SETTINGS.exists() else {}
    backup = SETTINGS.with_suffix(f".json.knobpilot-backup-{int(time.time())}")
    if SETTINGS.exists():
        shutil.copy2(SETTINGS, backup)
    hooks = settings.setdefault("hooks", {})
    for event, groups in block.items():
        hooks[event] = _strip_ours(hooks.get(event, [])) + groups
    SETTINGS.write_text(json.dumps(settings, indent=2) + "\n")
    print(f"Merged KnobPilot hooks into {SETTINGS}" + (f" (backup: {backup})" if backup.exists() else ""))


def cmd_uninstall_hooks(args) -> None:
    if not SETTINGS.exists():
        return
    settings = json.loads(SETTINGS.read_text())
    hooks = settings.get("hooks", {})
    for event in list(hooks):
        hooks[event] = _strip_ours(hooks[event])
        if not hooks[event]:
            del hooks[event]
    SETTINGS.write_text(json.dumps(settings, indent=2) + "\n")
    print("Removed KnobPilot hooks.")


LAUNCH_LABEL = "com.knobpilot.daemon"
LAUNCH_PLIST = Path.home() / "Library" / "LaunchAgents" / f"{LAUNCH_LABEL}.plist"


APP_PATH = Path("/Applications/KnobPilot.app")


def build_launcher_app() -> str:
    """Builds the single /Applications/KnobPilot.app: the SwiftUI menu bar app (macos/KnobPilotMenu) as the main
    executable plus the C launcher (host/macos/launcher.c) as the helper Contents/MacOS/knobpilot-daemon that
    launchd runs, so macOS permissions are granted to one findable app and children inherit it. Returns the helper
    path. Rebuilt only when the sources change, because a new binary gets a new code signature (the fixed
    designated requirement keeps grants across rebuilds). Without swift only the launcher is built."""
    import hashlib
    import shutil
    import subprocess
    import tempfile

    root = Path(__file__).resolve().parent.parent
    src = root / "macos" / "launcher.c"
    menu = root.parent / "macos" / "KnobPilotMenu"
    macos_dir = APP_PATH / "Contents" / "MacOS"
    helper = macos_dir / "knobpilot-daemon"
    stamp = APP_PATH / "Contents" / "Resources" / "build.sha256"
    if not src.exists() and helper.exists():
        return str(helper)  # release install: the prebuilt, ad-hoc signed app is shipped in the zip
    with_menu = (menu / "Package.swift").exists() and shutil.which("swift") is not None
    h = hashlib.sha256(src.read_bytes())
    if with_menu:
        for f in sorted([menu / "Info.plist", menu / "Package.swift", *(menu / "Sources").rglob("*.swift")]):
            h.update(f.read_bytes())
    digest = h.hexdigest()
    if helper.exists() and stamp.exists() and stamp.read_text().strip() == digest:
        return str(helper)
    stage = Path(tempfile.mkdtemp()) / "KnobPilot.app"
    (stage / "Contents" / "MacOS").mkdir(parents=True)
    (stage / "Contents" / "Resources").mkdir(parents=True)
    subprocess.run(["clang", "-O2", "-o", str(stage / "Contents/MacOS/knobpilot-daemon"), str(src)], check=True)
    if with_menu:
        subprocess.run(["swift", "build", "-c", "release"], cwd=menu, check=True)
        shutil.copy2(menu / ".build" / "release" / "KnobPilotMenu", stage / "Contents/MacOS/KnobPilot")
        shutil.copy2(menu / "Info.plist", stage / "Contents/Info.plist")
    else:
        import plistlib

        shutil.copy2(stage / "Contents/MacOS/knobpilot-daemon", stage / "Contents/MacOS/KnobPilot")
        (stage / "Contents/Info.plist").write_bytes(plistlib.dumps({
            "CFBundleIdentifier": "com.knobpilot.daemon", "CFBundleName": "KnobPilot",
            "CFBundleExecutable": "KnobPilot", "CFBundlePackageType": "APPL",
            "CFBundleShortVersionString": "0.2.0", "CFBundleVersion": "1", "LSUIElement": True, "LSBackgroundOnly": True,
            "NSBluetoothAlwaysUsageDescription": "KnobPilot talks to the knob over Bluetooth when it is not on the cable or Wi-Fi.",
        }))
    (stage / "Contents/Resources/build.sha256").write_text(digest)
    # The helper must carry the app's identity: launchd runs it, so macOS privacy checks (Desktop,
    # Bluetooth, Accessibility) see its signature. With its own ad-hoc identifier (what --deep gives it)
    # macOS cannot match the stored grant and asks again on every access.
    req = '-r=designated => identifier "com.knobpilot.daemon"'
    subprocess.run(["codesign", "--force", "-s", "-", "--identifier", "com.knobpilot.daemon", req,
                    str(stage / "Contents/MacOS/knobpilot-daemon")], check=True, capture_output=True)
    subprocess.run(["codesign", "--force", "-s", "-", req, str(stage)], check=True, capture_output=True)
    subprocess.run(["osascript", "-e", 'tell application id "com.knobpilot.daemon" to quit'], capture_output=True)
    subprocess.run(["pkill", "-x", "KnobPilot"], capture_output=True)
    shutil.rmtree(APP_PATH, ignore_errors=True)
    subprocess.run(["ditto", str(stage), str(APP_PATH)], check=True)
    shutil.rmtree(stage.parent, ignore_errors=True)
    print(f"Built {APP_PATH}" + (" (menu bar app + daemon helper)" if with_menu else " (daemon helper only: swift not found)"))
    return str(helper)


def remove_old_menu_app() -> None:
    """Migration: the menu bar app used to be a separate ~/Applications/KnobPilot Menu.app."""
    import subprocess

    old = Path.home() / "Applications" / "KnobPilot Menu.app"
    if not old.exists():
        return
    subprocess.run(["osascript", "-e", 'tell application id "com.knobpilot.menu" to quit'], capture_output=True)
    subprocess.run(["pkill", "-x", "KnobPilotMenu"], capture_output=True)
    time.sleep(1)
    shutil.rmtree(old, ignore_errors=True)
    print(f"Removed the old {old} (its login item disappears with it; if it lingers, remove it in System Settings > General > Login Items)")


SYSTEMD_UNIT = Path.home() / ".config/systemd/user/knobpilot.service"
UNIT_TEXT = """[Unit]
Description=KnobPilot desk knob daemon
# Bound to the desktop session so hyprctl / playerctl see the Wayland + Hyprland env (uwsm imports it).
PartOf=graphical-session.target
After=graphical-session.target

[Service]
ExecStart={python} -m knobpilot run
Restart=always
RestartSec=3
Environment=PYTHONUNBUFFERED=1

[Install]
WantedBy=graphical-session.target
"""


def _install_systemd() -> None:
    import subprocess

    from .paths import ensure_home

    ensure_home()
    SYSTEMD_UNIT.parent.mkdir(parents=True, exist_ok=True)
    SYSTEMD_UNIT.write_text(UNIT_TEXT.format(python=sys.executable))
    for cmd in (["daemon-reload"], ["enable", "knobpilot.service"], ["restart", "knobpilot.service"]):
        r = subprocess.run(["systemctl", "--user", *cmd], capture_output=True, text=True)
        if r.returncode != 0:
            print(f"systemctl --user {' '.join(cmd)} failed: {r.stderr.strip()}")
            return
    print(f"Installed {SYSTEMD_UNIT}\nLogs: journalctl --user -u knobpilot -f")


def cmd_deps(args) -> None:
    """macOS: installs the media-control helper (Now Playing from any app/browser) via Homebrew."""
    from .deps import ensure_media_control

    sys.exit(ensure_media_control(dry_run=getattr(args, "dry_run", False)))


def cmd_install_service(args) -> None:
    """Runs the daemon at login and keeps it alive (launchd agent on macOS, systemd user unit on Linux)."""
    if sys.platform != "darwin":
        _install_systemd()
        return
    if not getattr(args, "no_deps", False):
        from .deps import ensure_media_control

        if ensure_media_control() != 0:
            print("Warning: media-control not set up; only Spotify/Apple Music will show Now Playing. Fix later with: knobpilot deps")
    import plistlib
    import subprocess

    from .paths import HOME, ensure_home

    ensure_home()
    app_exec = build_launcher_app()
    remove_old_menu_app()
    plist = {
        "Label": LAUNCH_LABEL,
        "ProgramArguments": [app_exec, sys.executable, "-m", "knobpilot", "run"],
        "RunAtLoad": True,
        "KeepAlive": True,
        "ProcessType": "Interactive",
        "StandardOutPath": str(HOME / "daemon.log"),
        "StandardErrorPath": str(HOME / "daemon.log"),
        "EnvironmentVariables": {"PYTHONUNBUFFERED": "1"},
    }
    LAUNCH_PLIST.parent.mkdir(parents=True, exist_ok=True)
    domain = f"gui/{os.getuid()}"
    subprocess.run(["launchctl", "bootout", f"{domain}/{LAUNCH_LABEL}"], capture_output=True)
    LAUNCH_PLIST.write_bytes(plistlib.dumps(plist))
    # Right after bootout launchd may still be tearing the old job down and answers "5: Input/output error".
    for _ in range(10):
        r = subprocess.run(["launchctl", "bootstrap", domain, str(LAUNCH_PLIST)], capture_output=True, text=True)
        if r.returncode == 0:
            break
        time.sleep(0.5)
    if r.returncode != 0:
        print("launchctl bootstrap failed:", r.stderr.strip())
        return
    print(f"Installed {LAUNCH_PLIST}\nLogs: {HOME / 'daemon.log'}")
    import plistlib

    if not plistlib.loads((APP_PATH / "Contents/Info.plist").read_bytes()).get("LSBackgroundOnly"):
        subprocess.run(["open", str(APP_PATH)])  # the menu bar app
    print(f"Grant Full Disk Access + Accessibility to {APP_PATH} (System Settings > Privacy & Security, + > Applications > KnobPilot)")


CLAUDE_SETTINGS = Path.home() / ".claude" / "settings.json"
TEE = Path(__file__).resolve().parent.parent.parent / "scripts" / "statusline-tee.sh"


def cmd_install_statusline(args) -> None:
    """Routes Claude Code's statusLine through scripts/statusline-tee.sh (keeps the existing one)."""
    data = json.loads(CLAUDE_SETTINGS.read_text()) if CLAUDE_SETTINGS.exists() else {}
    cur = (data.get("statusLine") or {}).get("command", "")
    if str(TEE) in cur:
        print("statusLine already routed through KnobPilot.")
        return
    backup = CLAUDE_SETTINGS.with_name(f"settings.json.knobpilot-{int(time.time())}.bak")
    if CLAUDE_SETTINGS.exists():
        shutil.copy2(CLAUDE_SETTINGS, backup)
    cmd = shlex.quote(str(TEE)) + (" " + shlex.quote(cur) if cur else "")
    data["statusLine"] = {**(data.get("statusLine") or {}), "type": "command", "command": cmd}
    CLAUDE_SETTINGS.write_text(json.dumps(data, indent=2) + "\n")
    print(f"statusLine -> {cmd}\nBackup: {backup}")


def cmd_uninstall_statusline(args) -> None:
    data = json.loads(CLAUDE_SETTINGS.read_text())
    cur = (data.get("statusLine") or {}).get("command", "")
    if str(TEE) not in cur:
        print("statusLine is not routed through KnobPilot.")
        return
    rest = shlex.split(cur)[1:]
    if rest:
        data["statusLine"]["command"] = rest[0]
    else:
        data.pop("statusLine", None)
    CLAUDE_SETTINGS.write_text(json.dumps(data, indent=2) + "\n")
    print("statusLine restored.")


def cmd_uninstall_service(args) -> None:
    import subprocess

    if sys.platform != "darwin":
        subprocess.run(["systemctl", "--user", "disable", "--now", "knobpilot.service"], capture_output=True)
        SYSTEMD_UNIT.unlink(missing_ok=True)
        subprocess.run(["systemctl", "--user", "daemon-reload"], capture_output=True)
        print("Service removed.")
        return

    subprocess.run(["launchctl", "bootout", f"gui/{os.getuid()}/{LAUNCH_LABEL}"], capture_output=True)
    if LAUNCH_PLIST.exists():
        LAUNCH_PLIST.unlink()
    print("Service removed.")


def cmd_run(args) -> None:
    import asyncio
    import logging

    from .daemon import Daemon

    logging.basicConfig(level=logging.DEBUG if args.verbose else logging.INFO,
                        format="%(asctime)s %(name)-7s %(levelname)-5s %(message)s", datefmt="%H:%M:%S")
    try:
        d = Daemon()
        from .ports import menubar   # macOS menu bar item inside this process (config "menubar": false opts out)
        if menubar.enabled(d.cfg, not getattr(args, "no_menubar", False)):
            menubar.run_with_daemon(d)
        else:
            asyncio.run(d.run())
    except KeyboardInterrupt:
        pass


def cmd_hook(args) -> None:
    from .hooks import main as hook_main

    hook_main()


def cmd_status(args) -> None:
    from .hooks import _request

    r = _request({"op": "status"}, wait_reply=True, timeout=2)
    print(json.dumps(r, indent=2) if r else "daemon not running")


def cmd_snap(args) -> None:
    from .hooks import _request

    path = str(Path(args.out).resolve())
    r = _request({"op": "snap", "path": path}, wait_reply=True, timeout=20)
    print(path if r and r.get("ok") else "snapshot failed")


def cmd_send(args) -> None:
    from .hooks import _request

    _request({"op": "raw", "msg": json.loads(args.json)}, wait_reply=True, timeout=3)


def cmd_ha(args) -> None:
    """Home Assistant: set-token (Keychain on macOS, 0600 file elsewhere), status (checks the URL and token)."""
    import getpass

    from . import config as config_mod
    from .ports import ha as ha_port, secrets

    if args.action == "set-token":
        token = getpass.getpass("Home Assistant long-lived access token (input hidden): ").strip()
        if not token:
            sys.exit("no token entered")
        secrets.set(ha_port.TOKEN_NAME, token)
        print("token saved (the daemon reads it on every poll, no restart needed)")
        return
    cfg = config_mod.load().get("ha") or {}
    url, token = str(cfg.get("url") or ""), secrets.get(ha_port.TOKEN_NAME)
    print("url:      %s" % (url or "not set (config.json ha.url)"))
    print("token:    %s" % ("stored" if token else "missing: knobpilot ha set-token"))
    print("entities: %d configured" % len(ha_port.clean_entities(cfg.get("entities"))))
    print("printer:  %s" % (("on, label " + str((cfg.get("printer") or {}).get("label") or ha_port.DEFAULT_PRINTER_LABEL))
                            if (cfg.get("printer") or {}).get("enabled") else "off"))
    if url and token:
        try:
            r = ha_port.Client(url, token, timeout=5).request("GET", "/api/")
            print("link:     ok (%s)" % (r.get("message") if isinstance(r, dict) else "reachable"))
        except ha_port.HAError as e:
            print("link:     %s (%s)" % (e.st, e))
            sys.exit(1)


def cmd_link(args) -> None:
    """Which radio the knob tries first off the cable (#31): auto (Wi-Fi, then Bluetooth), wifi or ble.
    Kept on the knob; works over any link."""
    from . import wifi_view
    from .hooks import _request

    r = _request({"op": "link", "order": args.order}, wait_reply=True, timeout=6)
    if not r:
        sys.exit("daemon not running")
    if not r.get("ok") and not r.get("last"):
        sys.exit(r.get("error", "failed"))
    st = r if r.get("ok") else r["last"]
    names = dict(wifi_view.LINK_ORDERS)
    print(f"order: {names.get(st.get('order'), st.get('order'))}")
    print(wifi_view.link_note(r))
    if r.get("ok"):
        print("linked over: " + {"usb": "USB", "wifi": "Wi-Fi", "ble": "Bluetooth"}.get(r.get("link") or "", "-"))


def cmd_wifi(args) -> None:
    """Wi-Fi networks of the knob (#18). Changes (set, forget, off, scan) need the knob on the USB cable;
    after that the daemon pairs automatically on every cable connect and finds the knob over Wi-Fi without it."""
    import getpass
    import time

    from . import wifi_view
    from .hooks import _request

    scan = args.action == "scan"
    if args.action == "set":
        ssid = args.ssid or input("Wi-Fi network (SSID): ").strip()
        if not ssid:
            sys.exit("no network given")
        password = getpass.getpass(f"Password for {ssid} (empty = open network): ")
        msg = {"ssid": ssid, "pass": password}
    elif args.action == "forget":
        if not args.ssid:
            sys.exit("usage: knobpilot wifi forget <ssid>")
        msg = {"forget": args.ssid}
    elif args.action == "off":
        msg = {"off": 1}
    elif scan:
        msg = {"scan": 1}
    else:
        msg = {}
    r = _request({"op": "wifi", "msg": msg}, wait_reply=True, timeout=11 if scan else 6)
    if not r:
        sys.exit("daemon not running")
    if not r.get("ok"):
        if args.action == "list" and r.get("nets") is not None:   # on Wi-Fi: the list from the last cable session
            print("saved networks (%s):" % wifi_view.cached_note(r.get("nets_ts")))
            for _, line in wifi_view.saved_rows(r) or [("", "   (none)")]:
                print(line)
            return
        if args.action == "status" and r.get("link") == "wifi":
            st = _request({"op": "status"}, wait_reply=True, timeout=2) or {}
            print(f"linked over Wi-Fi to {r.get('knob')}; knob battery: {_bat_text(st.get('knob_battery') or {})}")
            return
        sys.exit(r.get("error", "failed"))
    if scan:
        if r.get("err"):
            sys.exit("scan failed: %s" % r["err"])
        for ssid, line in wifi_view.scan_rows(r.get("aps")) or [("", "(no networks found)")]:
            print(line)
        return
    if args.action == "list":
        print("saved networks:")
        for _, line in wifi_view.saved_rows(r) or [("", "   (none)")]:
            print(line)
        return
    if args.action == "set":   # give it a moment to join, then report where it ended up
        for _ in range(15):
            if r.get("state") in ("up", "linked"):
                break
            time.sleep(1)
            r = _request({"op": "wifi", "msg": {}}, wait_reply=True, timeout=6) or r
    state = {"off": "off (USB only)", "connecting": "connecting…", "up": "connected", "linked": "connected, host linked"}
    print(f"network: {r.get('ssid') or '-'}  state: {state.get(r.get('state'), r.get('state'))}"
          + (f"  ip: {r['ip']}" if r.get("ip") else "") + (f"  rssi: {r['rssi']} dBm" if r.get("rssi") else ""))
    if args.action == "set" and r.get("state") == "connecting":
        print("still connecting: check the name and password, or run `knobpilot wifi` again in a moment")


def _bat_text(b: dict) -> str:
    if not b:
        return "unknown"
    if b.get("ext"):
        return f"charging, ~{b['pct']}% (estimate)" if b.get("pct", -1) >= 0 else "on the cable / charger"
    return f"{b.get('pct')}% ({b.get('mv')} mV)" if b.get("pct", -1) >= 0 else f"{b.get('mv')} mV"


def cmd_battery(args) -> None:
    from . import battery_log

    r = battery_log.report(battery_log.load(), args.days)
    if args.json:
        print(json.dumps(r, indent=2))
    else:
        print(battery_log.format_report(r))


def cmd_power(args) -> None:
    """Power analysis (#20): on/off, watch (live table), mark, report."""
    from . import power_log
    from .hooks import _request

    if args.action in ("on", "off"):
        r = _request({"op": "power", "on": args.action == "on", "s": args.every}, wait_reply=True, timeout=3)
        if not r:
            sys.exit("daemon not running")
        print(f"power analysis {'on, a sample every ' + str(args.every) + ' s' if args.action == 'on' else 'off'}")
    elif args.action == "mark":
        if not args.label:
            sys.exit('usage: knobpilot power mark "what you changed"')
        power_log.mark(args.label)
        print(f"mark: {args.label}")
    elif args.action == "watch":
        import time as _t

        pos = power_log.LOG_FILE.stat().st_size if power_log.LOG_FILE.exists() else 0
        print("watching (Ctrl-C to stop); `knobpilot power on` first if nothing shows")
        try:
            while True:
                if power_log.LOG_FILE.exists() and power_log.LOG_FILE.stat().st_size > pos:
                    with open(power_log.LOG_FILE) as f:
                        f.seek(pos)
                        for line in f.read().splitlines():
                            try:
                                x = json.loads(line)
                            except ValueError:
                                continue
                            print(power_log.format_live(x) if x.get("k") == "pwr" else f"-- mark: {x.get('label')}", flush=True)
                        pos = f.tell()
                _t.sleep(1)
        except KeyboardInterrupt:
            pass
    else:
        since = _time_now() - args.minutes * 60 if args.minutes else 0.0
        g = power_log.report(power_log.load(), since)
        print(json.dumps(g, indent=2) if args.json else power_log.format_report(g))


def _time_now() -> float:
    import time as _t

    return _t.time()


def cmd_test(args) -> None:
    from .hooks import handle

    if args.what == "ask":
        ev = {"hook_event_name": "PermissionRequest", "session_id": "test", "cwd": str(Path.cwd()),
              "tool_name": "Bash", "tool_input": {"command": "rm -rf build && idf.py build flash"}}
        print("waiting for the knob…")
        out = handle(ev)
        print(json.dumps(out) if out is not None else "no decision (terminal / timeout / offline)")
    else:
        handle({"hook_event_name": "Stop", "session_id": "test", "cwd": str(Path.cwd()),
                "last_assistant_message": "Build finished, 0 warnings. Ready to flash."})
        print("sent")


def _ensure_daemon() -> bool:
    """Starts the service if it is installed but not running (an earlier `launchctl bootout` for flashing
    that nobody undid). Returns True once the daemon answers."""
    import subprocess

    from .hooks import _request

    if _request({"op": "status"}, wait_reply=True, timeout=2):
        return True
    if sys.platform == "darwin":
        if not LAUNCH_PLIST.exists():
            return False
        subprocess.run(["launchctl", "bootstrap", f"gui/{os.getuid()}", str(LAUNCH_PLIST)], capture_output=True)
        subprocess.run(["launchctl", "kickstart", f"gui/{os.getuid()}/{LAUNCH_LABEL}"], capture_output=True)
    else:
        if not SYSTEMD_UNIT.exists():
            return False
        subprocess.run(["systemctl", "--user", "start", "knobpilot.service"], capture_output=True)
    for _ in range(20):
        time.sleep(0.5)
        if _request({"op": "status"}, wait_reply=True, timeout=2):
            print("daemon was not running: started it")
            return True
    return False


def _esptool_python() -> str | None:
    """A Python that has esptool: this one, $IDF_PYTHON_ENV_PATH, or an ESP-IDF env under ~/.espressif."""
    import subprocess

    cands = [sys.executable]
    if os.environ.get("IDF_PYTHON_ENV_PATH"):
        cands.append(os.path.join(os.environ["IDF_PYTHON_ENV_PATH"], "bin", "python"))
    cands += sorted(str(p) for p in (Path.home() / ".espressif" / "python_env").glob("*/bin/python"))[::-1]
    for py in cands:
        if os.path.exists(py) and subprocess.run([py, "-c", "import esptool"], capture_output=True).returncode == 0:
            return py
    return None


def cmd_flash(args) -> None:
    """Flashes firmware/build onto the plugged-in knob while the daemon keeps running: the daemon lends
    the serial port and takes it back afterwards (no `launchctl bootout` / `systemctl stop` needed)."""
    import subprocess

    from .device import find_port
    from .hooks import _request

    build = Path(args.build or Path(__file__).resolve().parents[2] / "firmware" / "build")
    if not (build / "flash_args").exists():
        sys.exit(f"no {build / 'flash_args'}: build the firmware first (idf.py build)")
    py = _esptool_python()
    if not py:
        sys.exit("esptool not found (install ESP-IDF or `pip install esptool`)")
    up = _ensure_daemon()
    if up and not (_request({"op": "usb_hold", "s": 300}, wait_reply=True, timeout=6) or {}).get("ok"):
        sys.exit("the daemon did not let go of the USB port")
    rc = 1
    try:
        port, warning = find_port()
        for _ in range(20):
            if port:
                break
            time.sleep(0.5)
            port, warning = find_port()
        if not port:
            sys.exit(warning or "knob not found on USB: plug the cable in")
        rc = subprocess.run([py, "-m", "esptool", "--chip", "esp32s3", "-p", port, "-b", "460800",
                             "--before", "default_reset", "--after", "hard_reset", "write_flash", "@flash_args"],
                            cwd=build).returncode
    finally:
        if up:
            _request({"op": "usb_hold", "s": 0}, wait_reply=True, timeout=6)
        elif not _ensure_daemon():
            print("note: daemon not installed (knobpilot install-service); the knob will not pair by itself")
    if rc:
        sys.exit(f"esptool failed ({rc})")
    print(f"flashed {build.parent.name} on {port}; daemon {'kept running' if up else 'started'}")


def main() -> None:
    p = argparse.ArgumentParser(prog="knobpilot")
    sub = p.add_subparsers(dest="cmd", required=True)
    r = sub.add_parser("run", help="run the daemon")
    r.add_argument("-v", "--verbose", action="store_true")
    r.add_argument("--no-menubar", action="store_true", help="macOS: no menu bar item")
    r.set_defaults(fn=cmd_run)
    sub.add_parser("hook", help="Claude Code hook entry (reads JSON on stdin)").set_defaults(fn=cmd_hook)
    sub.add_parser("status", help="daemon status").set_defaults(fn=cmd_status)
    i = sub.add_parser("install-hooks", help="print or merge Claude Code hooks")
    i.add_argument("--apply", action="store_true", help="merge into ~/.claude/settings.json (backup is made)")
    i.set_defaults(fn=cmd_install_hooks)
    sub.add_parser("uninstall-hooks").set_defaults(fn=cmd_uninstall_hooks)
    isv = sub.add_parser("install-service", help="start the daemon at login (launchd / systemd --user)")
    isv.add_argument("--no-deps", action="store_true", help="skip installing the media-control helper (macOS)")
    isv.set_defaults(fn=cmd_install_service)
    dp = sub.add_parser("deps", help="macOS: install the media-control helper (Now Playing from any app/browser)")
    dp.add_argument("--dry-run", action="store_true", help="print the commands without running them")
    dp.set_defaults(fn=cmd_deps)
    sub.add_parser("uninstall-service").set_defaults(fn=cmd_uninstall_service)
    sub.add_parser("install-statusline", help="tee Claude Code's status line JSON (usage, context) to the knob").set_defaults(fn=cmd_install_statusline)
    sub.add_parser("uninstall-statusline").set_defaults(fn=cmd_uninstall_statusline)
    sn = sub.add_parser("snap", help="save a screenshot of the knob display")
    sn.add_argument("out", nargs="?", default="knob.png")
    sn.set_defaults(fn=cmd_snap)
    sd = sub.add_parser("send", help="debug: send a raw JSON message to the knob")
    sd.add_argument("json")
    sd.set_defaults(fn=cmd_send)
    w = sub.add_parser("wifi", help="knob Wi-Fi: status, list, scan, set, forget, off (changes over USB)")
    w.add_argument("action", nargs="?", choices=["status", "list", "scan", "set", "forget", "off"], default="status")
    w.add_argument("ssid", nargs="?", help="network name for `set` / `forget` (prompted if missing; password is always prompted)")
    w.set_defaults(fn=cmd_wifi)
    lk = sub.add_parser("link", help="knob radio order off the cable: auto (Wi-Fi, then Bluetooth), wifi, ble")
    lk.add_argument("order", nargs="?", choices=["auto", "wifi", "ble"], help="set it; without: show it")
    lk.set_defaults(fn=cmd_link)
    b = sub.add_parser("battery", help="battery history: knob + device drain rates, where the knob's cell goes")
    b.add_argument("--days", type=float, default=7)
    b.add_argument("--json", action="store_true")
    b.set_defaults(fn=cmd_battery)
    pw = sub.add_parser("power", help="power analysis: on/off, watch, mark \"label\", report (compare set-ups per mark)")
    pw.add_argument("action", choices=["on", "off", "watch", "mark", "report"], nargs="?", default="report")
    pw.add_argument("label", nargs="?", help="text for `mark`")
    pw.add_argument("--every", type=int, default=5, help="seconds between samples (on)")
    pw.add_argument("--minutes", type=float, default=0, help="report only the last N minutes")
    pw.add_argument("--json", action="store_true")
    pw.set_defaults(fn=cmd_power)
    h = sub.add_parser("ha", help="Home Assistant: set-token (hidden prompt, stored in the Keychain) or status")
    h.add_argument("action", choices=["set-token", "status"], nargs="?", default="status")
    h.set_defaults(fn=cmd_ha)
    fl = sub.add_parser("flash", help="flash firmware/build onto the plugged-in knob; the daemon keeps running")
    fl.add_argument("--build", help="build directory (default: the repo's firmware/build)")
    fl.set_defaults(fn=cmd_flash)
    sub.add_parser("ensure", help="start the daemon service if it is installed but not running").set_defaults(
        fn=lambda a: sys.exit(0 if _ensure_daemon() else "daemon not running and not installed"))
    t = sub.add_parser("test", help="send a fake approval or notification to the knob")
    t.add_argument("what", choices=["ask", "notify"])
    t.set_defaults(fn=cmd_test)
    args = p.parse_args()
    args.fn(args)
