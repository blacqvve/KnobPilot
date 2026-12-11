"""Optional macOS helper install: the `media-control` CLI (Now Playing from any app or browser)."""
from __future__ import annotations

import os
import shutil
import subprocess
import sys
import time
from typing import Callable, Optional

BREW_DIRS = ("/opt/homebrew/bin", "/usr/local/bin")
MC_TAP = "ungive/media-control"
MC_FORMULA = "media-control"
RECHECK_S = 30.0

BREW_HELP = (
    "Homebrew is not installed, so media-control (Now Playing from any app/browser) cannot be set up.\n"
    "Install Homebrew from https://brew.sh, then run:  knobpilot deps"
)


def _find(name: str, which=shutil.which, exists=os.path.exists) -> Optional[str]:
    for d in BREW_DIRS:
        p = f"{d}/{name}"
        if exists(p):
            return p
    return which(name)


def find_brew(which=shutil.which, exists=os.path.exists) -> Optional[str]:
    return _find("brew", which, exists)


def find_media_control(which=shutil.which, exists=os.path.exists) -> Optional[str]:
    return _find("media-control", which, exists)


class LazyFinder:
    """Caches a found path forever; while missing, re-checks at most every `interval` seconds."""

    def __init__(self, finder: Callable[[], Optional[str]], interval: float = RECHECK_S, clock=time.monotonic):
        self._finder, self._interval, self._clock = finder, interval, clock
        self._path: Optional[str] = None
        self._last: Optional[float] = None

    def get(self) -> Optional[str]:
        if self._path:
            return self._path
        now = self._clock()
        if self._last is None or now - self._last >= self._interval:
            self._last = now
            self._path = self._finder()
        return self._path


def install_commands(brew: str) -> list[list[str]]:
    return [[brew, "tap", MC_TAP], [brew, "install", MC_FORMULA]]


def ensure_media_control(dry_run: bool = False, run=subprocess.call, out=print,
                         which=shutil.which, exists=os.path.exists) -> int:
    """Returns 0 when media-control is present afterwards (or on non-macOS), else 1."""
    if sys.platform != "darwin" and not dry_run:
        return 0
    have = find_media_control(which, exists)
    if have:
        out(f"media-control: already installed ({have})")
        return 0
    brew = find_brew(which, exists)
    if not brew:
        out(BREW_HELP)
        return 1
    for cmd in install_commands(brew):
        out("+ " + " ".join(cmd))
        if dry_run:
            continue
        if run(cmd) != 0:
            out(f"media-control: `{' '.join(cmd)}` failed. Retry with: knobpilot deps")
            return 1
    if dry_run:
        return 0
    if not find_media_control(which, exists):
        out("media-control: installed but not found in PATH; check `brew doctor`")
        return 1
    out("media-control: installed")
    return 0
