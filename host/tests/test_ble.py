"""Direct link over Bluetooth LE (#31): the BLE connection plays the firmware's ble_link.c side (MTU-sized
pieces, the same HMAC handshake as Wi-Fi), the device loop picks Bluetooth when the knob advertises there,
and wrong keys are refused."""
import asyncio
import hashlib
import hmac
import json
import secrets
import threading
import time

import pytest

from knobpilot import ble, link
from knobpilot import device as device_mod


@pytest.fixture
def loop():
    lp = asyncio.new_event_loop()
    t = threading.Thread(target=lp.run_forever, daemon=True)
    t.start()
    yield lp
    lp.call_soon_threadsafe(lp.stop)
    t.join(2)


class FakeKnob:
    """The firmware end: challenges on subscribe, checks the proof, then exchanges JSON lines.
    Notifies in `mtu - 3` pieces like ble_link.c, and refuses pieces bigger than that from the host."""

    def __init__(self, key: bytes, mtu: int = 64, after_auth=()):
        self.key, self.mtu, self.after_auth = key, mtu, list(after_auth)
        self.conn = None
        self.nonce = secrets.token_hex(16)
        self.authed = False
        self.buf = b""
        self.lines = []          # host lines after the handshake
        self.piece_sizes = []
        self.connected = True

    # bleak's BleakClient surface used by ble.BleConn
    @property
    def mtu_size(self):
        return self.mtu

    @property
    def is_connected(self):
        return self.connected

    async def disconnect(self):
        self.connected = False
        if self.conn:
            self.conn._on_disconnect()

    def notify_line(self, obj):
        data = (json.dumps(obj) + "\n").encode()
        n = self.mtu - 3
        for i in range(0, len(data), n):
            self.conn._on_notify(None, bytearray(data[i:i + n]))

    def subscribe(self, conn):
        self.conn = conn
        self.notify_line({"t": "auth", "v": 1, "id": "kp-ble", "n": self.nonce})

    async def write_gatt_char(self, uuid, data, response=False):
        assert uuid == ble.RX_UUID
        assert len(data) <= self.mtu - 3, "piece bigger than the MTU allows"
        self.piece_sizes.append(len(data))
        self.buf += bytes(data)
        while b"\n" in self.buf:
            line, self.buf = self.buf.split(b"\n", 1)
            m = json.loads(line)
            if not self.authed:
                want = hmac.new(self.key, f"host:{self.nonce}".encode(), hashlib.sha256).hexdigest()
                if not hmac.compare_digest(want, m.get("h", "")):
                    await self.disconnect()   # ble_link.c: "host refused"
                    return
                self.authed = True
                proof = hmac.new(self.key, f"knob:{m['n']}".encode(), hashlib.sha256).hexdigest()
                self.notify_line({"t": "auth_ok", "h": proof})
                for obj in self.after_auth:
                    self.notify_line(obj)
            else:
                self.lines.append(m)


def open_conn(loop, knob):
    conn = ble.BleConn(loop, knob)
    knob.subscribe(conn)
    return conn


def test_name_and_service_filter():
    assert ble.knob_id_from_name("KnobPilot kp-4bdb74") == "kp-4bdb74"
    assert ble.knob_id_from_name("Keyboard") is None
    assert ble.is_knob(["A3C87500-8ED3-4BDF-8A39-A01BEBEDE295"])
    assert not ble.is_knob(["0000180f-0000-1000-8000-00805f9b34fb"])


def test_handshake_over_ble_pieces(loop):
    key = secrets.token_bytes(32)
    knob = FakeKnob(key, mtu=23)   # the smallest MTU: 20-byte pieces both ways
    conn = open_conn(loop, knob)
    assert link.handshake(conn, key, bytearray()) == "kp-ble"
    assert knob.authed
    conn.sendall(b'{"t":"enc","d":1,"pad":"' + b"x" * 300 + b'"}\n')
    assert knob.lines and knob.lines[0]["t"] == "enc"
    assert max(knob.piece_sizes) == 20


def test_wrong_key_refused(loop):
    knob = FakeKnob(secrets.token_bytes(32))
    conn = open_conn(loop, knob)
    assert link.handshake(conn, secrets.token_bytes(32), bytearray()) is None
    assert not knob.authed and conn.closed


def test_device_picks_bluetooth_and_exchanges_lines(loop, monkeypatch):
    """Real call chain: Device._run -> _ble_target -> _ble_session -> handshake -> _read_loop -> on_message,
    and Device.send() reaching the knob over the BLE connection."""
    key = secrets.token_bytes(32)
    knob = FakeKnob(key, mtu=185, after_auth=[{"t": "hello", "fw": "test", "page": "home"}])
    got, connected = [], threading.Event()
    dev = device_mod.Device(on_message=got.append, on_connect=connected.set, wifi=False, bluetooth=True)
    dev._key = key
    monkeypatch.setattr(device_mod, "find_port", lambda: (None, None))
    monkeypatch.setattr(dev.ble, "latest", lambda max_age=6.0, prefer=None: ("dev", "kp-ble"))
    monkeypatch.setattr(dev.ble, "available", True)
    monkeypatch.setattr(dev.ble, "connect", lambda device, timeout=12.0: open_conn(loop, knob))
    threading.Thread(target=dev._run, daemon=True).start()
    try:
        assert connected.wait(5)
        deadline = time.monotonic() + 5
        while not got and time.monotonic() < deadline:
            time.sleep(0.05)
        assert got and got[0]["t"] == "hello"
        assert dev.transport == "ble" and dev.knob_id == "kp-ble"
        assert dev.send({"t": "state", "title": "Song"})
        deadline = time.monotonic() + 3
        while not knob.lines and time.monotonic() < deadline:
            time.sleep(0.05)
        assert knob.lines == [{"t": "state", "title": "Song"}]
    finally:
        dev.stop()
        knob.connected = False
        if knob.conn:
            knob.conn._on_disconnect()


def test_pair_message_says_who_we_are():
    m = device_mod.pair_message(b"\x01" * 32)
    assert m["t"] == "pair" and m["key"] == "01" * 32
    assert m["os"] in ("darwin", "linux") and 0 < len(m["name"]) <= 31


def test_no_bluetooth_without_usage_description(tmp_path):
    """macOS kills a process whose responsible app lacks NSBluetoothAlwaysUsageDescription (SIGABRT):
    the daemon only starts bleak when that app declares it."""
    import plistlib
    app = tmp_path / "KnobPilot.app" / "Contents"
    (app / "MacOS").mkdir(parents=True)
    assert ble.app_of(str(app / "MacOS" / "KnobPilot")) == tmp_path / "KnobPilot.app"
    assert ble.app_of("/usr/bin/python3") is None
    (app / "Info.plist").write_bytes(plistlib.dumps({"CFBundleIdentifier": "x"}))

    class P:
        def __init__(self, exe): self._exe = exe
        def exe(self): return self._exe
        def parents(self): return []

    import psutil
    orig = psutil.Process
    try:
        psutil.Process = lambda pid=None: P(str(app / "MacOS" / "KnobPilot"))
        ok, why = ble.macos_bluetooth_ok()
        assert not ok and "does not declare Bluetooth" in why
        (app / "Info.plist").write_bytes(plistlib.dumps({"NSBluetoothAlwaysUsageDescription": "knob"}))
        assert ble.macos_bluetooth_ok() == (True, "KnobPilot.app")
    finally:
        psutil.Process = orig


def test_link_note_lines():
    from knobpilot.wifi_view import link_note
    assert link_note({"ok": True, "radio": "ble", "sd": 1}) == "Radio now: Bluetooth · TF card: yes"
    assert link_note({"ok": False, "error": "knob not connected"}) == "knob not connected"
    assert link_note({"ok": False, "last": {"radio": "wifi", "sd": 0}}).endswith("(last seen)")


def test_second_knob_in_range_does_not_take_over():
    """Another knob advertising nearby: the linked one is preferred, and its adverts alone mean a restart."""
    b = ble.BleLink()

    class Adv:
        def __init__(self, name):
            self.service_uuids, self.local_name = [ble.SVC_UUID], name

    class Dev:
        def __init__(self, a):
            self.address, self.name = a, None

    b._heard(Dev("A"), Adv("KnobPilot kp-mine"))
    t = time.monotonic()
    time.sleep(0.01)
    b._heard(Dev("B"), Adv("KnobPilot kp-other"))
    assert b.latest()[1] == "kp-other"
    assert b.latest(prefer="kp-mine")[1] == "kp-mine"
    assert b.seen_after(t) and not b.seen_after(t, "kp-mine") and b.seen_after(t, "kp-other")
