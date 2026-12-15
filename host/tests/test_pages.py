"""Daemon side of the knob's page switches: the knob stores them, the daemon only relays."""
import asyncio

from knobpilot import daemon


class _Device:
    connected = True

    def __init__(self):
        self.sent = []

    def send(self, m):
        self.sent.append(m)


def _daemon():
    d = daemon.Daemon.__new__(daemon.Daemon)
    d.device, d._pages_fut = _Device(), None
    return d


def test_pages_cmd_sends_off_and_returns_list():
    d = _daemon()

    async def go():
        d.loop = asyncio.get_running_loop()
        task = asyncio.ensure_future(d._pages_cmd(["ha"]))
        await asyncio.sleep(0.01)
        d._on_device_msg({"t": "pages", "items": [["ha", "Smart home", 0]]})
        return await task

    r = asyncio.run(go())
    assert d.device.sent == [{"t": "pages", "off": ["ha"]}]
    assert r == {"ok": True, "pages": [{"name": "ha", "title": "Smart home", "on": False}]}


def test_pages_cmd_needs_a_knob():
    d = _daemon()
    d.device.connected = False
    assert asyncio.run(d._pages_cmd())["ok"] is False and d.device.sent == []
