"""Plug and play: the knob carries this computer's settings and learns its Wi-Fi.

- Wi-Fi: on the cable, a knob that has not joined a network gets one this computer already knows (the
  password comes from the macOS Keychain / NetworkManager; macOS asks once to allow it).
- Profile: the daemon's settings (config.json, only what differs from the defaults) are kept on the knob.
  A computer without its own changes takes the knob's copy; one that changed something writes it back.
  Platform-specific parts (the notification app list) are kept per platform. Secrets stay in each
  computer's Keychain and never go to the knob.
"""
from __future__ import annotations

import json
import logging
import shutil
import subprocess
import sys
import time
from typing import Optional

from . import config as config_mod
from .paths import CONFIG, HOME

log = logging.getLogger("setup")

LOCAL_KEYS = {"knob_host", "wifi", "bluetooth", "menubar"}      # about this computer, never shared
PLATFORM_KEYS = {"notifications"}                  # bundle ids on macOS, app names on Linux
STATE = HOME / "profile_sync.json"
PLAT = "darwin" if sys.platform == "darwin" else "linux"


def _run(cmd: list[str], timeout: float = 5.0) -> str:
    try:
        r = subprocess.run(cmd, capture_output=True, text=True, timeout=timeout)
        return r.stdout if r.returncode == 0 else ""
    except (OSError, subprocess.TimeoutExpired):
        return ""


# ---------- Wi-Fi ----------
def _mac_wifi_iface() -> str:
    lines = _run(["networksetup", "-listallhardwareports"]).splitlines()
    for i, line in enumerate(lines):
        if line.strip() in ("Hardware Port: Wi-Fi", "Hardware Port: AirPort") and i + 1 < len(lines):
            return lines[i + 1].split(":", 1)[1].strip()
    return "en0"


def known_networks() -> list[str]:
    """Wi-Fi networks this computer has a saved password for, most preferred first."""
    if sys.platform == "darwin":
        out = _run(["networksetup", "-listpreferredwirelessnetworks", _mac_wifi_iface()])
        return [ln.strip() for ln in out.splitlines()[1:] if ln.strip()]
    if shutil.which("nmcli"):
        names = []
        for ln in _run(["nmcli", "-t", "-f", "NAME,TYPE", "connection", "show"]).splitlines():
            name, _, typ = ln.rpartition(":")
            if typ == "802-11-wireless":
                ssid = _run(["nmcli", "-g", "802-11-wireless.ssid", "connection", "show", name]).strip()
                names.append(ssid or name)
        return names
    return []


def wifi_password(ssid: str) -> Optional[str]:
    if sys.platform == "darwin":
        # macOS shows "knobpilot wants to use the System keychain" once; Always Allow keeps it quiet.
        out = _run(["security", "find-generic-password", "-D", "AirPort network password", "-a", ssid, "-w"], timeout=60)
        return out.rstrip("\n") if out else None
    if shutil.which("nmcli"):
        for ln in _run(["nmcli", "-t", "-f", "NAME,TYPE", "connection", "show"]).splitlines():
            name, _, typ = ln.rpartition(":")
            if typ != "802-11-wireless":
                continue
            if (_run(["nmcli", "-g", "802-11-wireless.ssid", "connection", "show", name]).strip() or name) == ssid:
                psk = _run(["nmcli", "-s", "-g", "802-11-wireless-security.psk", "connection", "show", name]).strip()
                return psk or None
    return None


def pick_network(knob_saved: list[str], scan: list[dict], tried: set[str]) -> Optional[str]:
    """The strongest network the knob can hear that this computer knows and the knob does not."""
    mine = set(known_networks())
    heard = sorted((a for a in scan if a.get("ssid") in mine), key=lambda a: -int(a.get("rssi", -100)))
    for a in heard:
        if a["ssid"] not in knob_saved and a["ssid"] not in tried:
            return a["ssid"]
    return None


# ---------- profile ----------
def _diff(cfg: dict) -> dict:
    return {k: v for k, v in cfg.items()
            if k not in LOCAL_KEYS and config_mod.DEFAULT_CONFIG.get(k, object()) != v}


def _load_state() -> dict:
    try:
        return json.loads(STATE.read_text())
    except (OSError, ValueError):
        return {}


def _save_state(knob_ts: int) -> None:
    try:
        STATE.write_text(json.dumps({"knob_ts": knob_ts, "mtime": _mtime()}))
    except OSError:
        pass


def _mtime() -> float:
    try:
        return CONFIG.stat().st_mtime
    except OSError:
        return 0.0


def _user_config() -> dict:
    try:
        return json.loads(CONFIG.read_text())
    except (OSError, ValueError):
        return {}


def build_profile(knob_data: Optional[dict]) -> dict:
    """This computer's settings as the knob keeps them; other platforms' parts are left as they were."""
    d = _diff({**config_mod.DEFAULT_CONFIG, **_user_config()})
    prof = {"v": 1, "common": {k: v for k, v in d.items() if k not in PLATFORM_KEYS},
            "plat": dict((knob_data or {}).get("plat") or {})}
    prof["plat"][PLAT] = {k: v for k, v in d.items() if k in PLATFORM_KEYS}
    return prof


def apply_profile(data: dict) -> bool:
    """Writes the knob's settings into config.json (the old file is kept as config.json.bak)."""
    if not isinstance(data, dict) or data.get("v") != 1:
        return False
    user = _user_config()
    new = {k: v for k, v in user.items() if k in LOCAL_KEYS}
    new.update(data.get("common") or {})
    new.update(((data.get("plat") or {}).get(PLAT)) or {k: v for k, v in user.items() if k in PLATFORM_KEYS})
    full = {**config_mod.DEFAULT_CONFIG, **new}
    if full == {**config_mod.DEFAULT_CONFIG, **user}:
        return False
    if CONFIG.exists():
        shutil.copy2(CONFIG, CONFIG.with_suffix(".json.bak"))
    CONFIG.write_text(json.dumps(full, indent=2))
    return True


def decide(knob_ts: int) -> str:
    """'push' (knob gets ours), 'pull' (we take the knob's) or 'none'."""
    st = _load_state()
    local_changed = _mtime() != st.get("mtime")
    knob_changed = knob_ts != st.get("knob_ts", 0)
    if not knob_ts:
        return "push"
    if not st:
        # First sync on this computer: a fresh install (nothing changed from the defaults) takes the knob's;
        # a computer that has its own settings keeps whichever side is newer.
        if not _diff({**config_mod.DEFAULT_CONFIG, **_user_config()}):
            return "pull"
        return "pull" if knob_ts > _mtime() else "push"
    if local_changed and knob_changed:
        return "pull" if knob_ts > _mtime() else "push"
    if knob_changed:
        return "pull"
    if local_changed:
        return "push"
    return "none"


def now_ts() -> int:
    return int(time.time())


def mark_synced(knob_ts: int) -> None:
    _save_state(knob_ts)
