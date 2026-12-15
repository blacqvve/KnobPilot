"""Direct link to the knob over Bluetooth LE (#31).

ESP-IDF has no Wi-Fi Direct and macOS has no API for it, so the "direct" link is BLE: this computer keeps
its own Wi-Fi, the knob needs no access point. The knob runs one radio at a time (Wi-Fi or Bluetooth,
firmware link_mgr.c); while it is on Bluetooth it advertises the link service and its id
("KnobPilot kp-xxxxxx"). The service carries the same JSON lines as the cable and the same handshake as
the Wi-Fi link (link.handshake), cut into MTU-sized writes and notifications.

bleak runs on its own asyncio loop in a background thread; BleConn wraps a connection in the small part
of the socket API that link.handshake and the device loop use (settimeout, recv, sendall, close).
"""
from __future__ import annotations

import asyncio
import logging
import os
import plistlib
import socket
import sys
import threading
import time
from pathlib import Path
from typing import Any, Optional

log = logging.getLogger("ble")

# firmware/main/ble_link.h
SVC_UUID = "a3c87500-8ed3-4bdf-8a39-a01bebede295"
RX_UUID = "a3c87501-8ed3-4bdf-8a39-a01bebede295"   # we write
TX_UUID = "a3c87502-8ed3-4bdf-8a39-a01bebede295"   # the knob notifies
NAME_PREFIX = "KnobPilot "
ARRIVAL_GAP_S = 8.0


def app_of(exe: str) -> Optional[Path]:
    """/Applications/X.app/Contents/MacOS/x -> /Applications/X.app"""
    p = Path(exe)
    for parent in p.parents:
        if parent.suffix == ".app":
            return parent
    return None


def macos_bluetooth_ok(pid: Optional[int] = None) -> tuple[bool, str]:
    """macOS kills a process that touches CoreBluetooth when its responsible app has no Bluetooth usage
    description (measured: SIGABRT). The responsible app is the nearest .app among the ancestors (the
    daemon runs under KnobPilot.app, a terminal session under the terminal). Only start bleak when that app
    declares NSBluetoothAlwaysUsageDescription."""
    try:
        import psutil
        proc = psutil.Process(pid or os.getpid())
        chain = [proc] + proc.parents()
    except Exception as e:
        return False, f"cannot inspect the process tree ({e})"
    for pr in chain:
        try:
            app = app_of(pr.exe())
        except Exception:
            continue
        if app is None or app.name == "Python.app":   # Homebrew's Python.app is not the responsible one
            continue
        try:
            info = plistlib.loads((app / "Contents" / "Info.plist").read_bytes())
        except (OSError, ValueError):
            return False, f"{app.name} has no readable Info.plist"
        if info.get("NSBluetoothAlwaysUsageDescription"):
            return True, app.name
        return False, f"{app.name} does not declare Bluetooth use (run `knobpilot install-service` to rebuild /Applications/KnobPilot.app)"
    return False, "not started from an app"


def knob_id_from_name(name: Optional[str]) -> Optional[str]:
    """'KnobPilot kp-4bdb74' -> 'kp-4bdb74'."""
    if name and name.startswith(NAME_PREFIX):
        rest = name[len(NAME_PREFIX):].strip()
        return rest or None
    return None


def is_knob(service_uuids: Any) -> bool:
    return SVC_UUID in [str(u).lower() for u in (service_uuids or [])]


class BleConn:
    """One BLE connection, shaped like the socket the Wi-Fi link uses."""

    def __init__(self, loop: asyncio.AbstractEventLoop, client: Any) -> None:
        self._loop = loop
        self._client = client
        self._rx = bytearray()
        self._cv = threading.Condition()
        self._closed = False
        self._timeout: Optional[float] = None

    # called on the bleak loop
    def _on_notify(self, _char: Any, data: bytearray) -> None:
        with self._cv:
            self._rx += data
            self._cv.notify_all()

    def _on_disconnect(self, _client: Any = None) -> None:
        with self._cv:
            self._closed = True
            self._cv.notify_all()

    @property
    def closed(self) -> bool:
        return self._closed

    def settimeout(self, t: Optional[float]) -> None:
        self._timeout = t

    def pending(self) -> bool:
        with self._cv:
            return bool(self._rx) or self._closed

    def unread(self, data: bytes) -> None:
        """Puts bytes back in front (what the handshake read past its last line)."""
        with self._cv:
            self._rx[:0] = data
            self._cv.notify_all()

    def recv(self, n: int) -> bytes:
        deadline = None if self._timeout is None else time.monotonic() + self._timeout
        with self._cv:
            while not self._rx and not self._closed:
                left = None if deadline is None else deadline - time.monotonic()
                if left is not None and left <= 0:
                    raise socket.timeout("timed out")
                self._cv.wait(left)
            if not self._rx:
                return b""   # closed
            data = bytes(self._rx[:n])
            del self._rx[:n]
            return data

    async def _write(self, data: bytes) -> None:
        size = max(20, int(getattr(self._client, "mtu_size", 23) or 23) - 3)
        for i in range(0, len(data), size):
            await self._client.write_gatt_char(RX_UUID, data[i:i + size], response=False)

    def sendall(self, data: bytes) -> None:
        if self._closed:
            raise OSError("ble closed")
        try:
            asyncio.run_coroutine_threadsafe(self._write(data), self._loop).result(timeout=15)
        except Exception as e:
            raise OSError(f"ble write: {e}") from e

    def shutdown(self, _how: int = 0) -> None:
        self.close()

    def close(self) -> None:
        if self._closed and not self._client.is_connected:
            return
        self._on_disconnect()
        try:
            asyncio.run_coroutine_threadsafe(self._client.disconnect(), self._loop).result(timeout=5)
        except Exception:
            pass


class BleLink:
    """Background scan for knobs on Bluetooth, and connecting to one."""

    def __init__(self) -> None:
        self._lock = threading.Lock()
        self._seen: dict[str, tuple[Any, float]] = {}   # knob id -> (BLEDevice, last seen)
        self.arrived = threading.Event()
        self.error: Optional[str] = None
        self.available = True
        self._loop: Optional[asyncio.AbstractEventLoop] = None
        self._ready = threading.Event()

    def start(self) -> None:
        threading.Thread(target=self._thread, name="ble", daemon=True).start()
        self._ready.wait(5)

    def _thread(self) -> None:
        if sys.platform == "darwin":
            ok, why = macos_bluetooth_ok()
            if not ok:
                self.available = False
                self.error = why
                log.warning("Bluetooth link off: %s", why)
                self._ready.set()
                return
        try:
            import bleak  # noqa: F401
        except ImportError:
            self.available = False
            self.error = "bleak not installed"
            log.warning("Bluetooth link off: the bleak package is missing (pip install bleak)")
            self._ready.set()
            return
        self._loop = asyncio.new_event_loop()
        asyncio.set_event_loop(self._loop)
        self._ready.set()
        self._loop.run_until_complete(self._scan_forever())

    def _heard(self, device: Any, adv: Any) -> None:
        if not is_knob(getattr(adv, "service_uuids", None)):
            return
        knob_id = knob_id_from_name(getattr(adv, "local_name", None) or getattr(device, "name", None))
        if not knob_id:   # the name comes with the scan response: the first advert may lack it
            return
        now = time.monotonic()
        with self._lock:
            prev = self._seen.get(knob_id)
            if not prev or now - prev[1] > ARRIVAL_GAP_S:
                log.info("knob %s advertises over Bluetooth", knob_id)
                self.arrived.set()
            self._seen[knob_id] = (device, now)

    async def _scan_forever(self) -> None:
        from bleak import BleakScanner
        warned = False
        while True:
            try:
                async with BleakScanner(detection_callback=self._heard, service_uuids=[SVC_UUID]):
                    self.error = None
                    warned = False
                    while True:
                        await asyncio.sleep(1.0)
            except Exception as e:   # Bluetooth off, no permission, no adapter
                self.error = str(e) or type(e).__name__
                if not warned:
                    log.warning("Bluetooth scan unavailable (%s); retrying", self.error)
                    warned = True
                await asyncio.sleep(10)

    def latest(self, max_age: float = 6.0, prefer: Optional[str] = None) -> Optional[tuple[Any, str]]:
        """A knob heard within max_age: (device, knob id). `prefer` (the knob we were linked to) wins when it
        is there, so another knob in range does not take its place."""
        now = time.monotonic()
        with self._lock:
            fresh = {k: v for k, v in self._seen.items() if now - v[1] < max_age}
        if prefer and prefer in fresh:
            return fresh[prefer][0], prefer
        best = max(fresh.items(), key=lambda kv: kv[1][1], default=None)
        return (best[1][0], best[0]) if best else None

    def seen_after(self, t: float, knob_id: Optional[str] = None) -> bool:
        """That knob (any, without an id) advertised after monotonic time t: it has no host, so it is not
        talking to us."""
        with self._lock:
            if knob_id is not None:
                v = self._seen.get(knob_id)
                return bool(v and v[1] > t)
            return any(seen > t for _, seen in self._seen.values())

    def forget(self, knob_id: str) -> None:
        with self._lock:
            self._seen.pop(knob_id, None)

    def connect(self, device: Any, timeout: float = 12.0) -> Optional[BleConn]:
        if not self._loop:
            return None
        fut = asyncio.run_coroutine_threadsafe(self._connect(device), self._loop)
        try:
            return fut.result(timeout + 3)
        except Exception as e:
            fut.cancel()   # a late connect must not leave a connection nobody owns
            log.debug("connect failed: %s", e)
            return None

    async def _connect(self, device: Any) -> Optional[BleConn]:
        from bleak import BleakClient
        conn: Optional[BleConn] = None
        client = BleakClient(device, disconnected_callback=lambda c: conn and conn._on_disconnect(c), timeout=10.0)
        conn = BleConn(self._loop, client)
        try:
            await client.connect()
            await client.start_notify(TX_UUID, conn._on_notify)   # the knob sends its challenge now
        except BaseException:   # also a cancel after the caller gave up
            try:
                await client.disconnect()
            except Exception:
                pass
            raise
        return conn
