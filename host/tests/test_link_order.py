"""Which radio the knob runs (#31): firmware/main/link_mgr.c built for the host (tools/linktest) with the
radios and the clock stubbed. One radio at a time; Wi-Fi first unless an order was chosen; the other
radio after a slot without a host; a linked radio stays; the ring's tap and a host's order are kept."""
import shutil
import subprocess
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
HARNESS = ROOT / "tools" / "linktest"
IDF = Path.home() / ".local/share/toolchains/esp/esp-idf/components/json/cJSON/cJSON.c"

pytestmark = pytest.mark.skipif(not shutil.which("cc") or not IDF.exists(), reason="needs cc and the ESP-IDF cJSON source")


@pytest.fixture(scope="module")
def linktest():
    subprocess.run(["make", "-s", "-C", str(HARNESS)], check=True)
    return HARNESS / "build" / "linktest"


def run(binary, script: str) -> list[str]:
    out = subprocess.run([str(binary)], input=script, capture_output=True, text=True, check=True).stdout
    return out.split("\n")[:-1]


def radios(binary, script: str) -> list[str]:
    return [ln.split()[0].split("=")[1] for ln in run(binary, script)]


def test_auto_wifi_first_then_alternates(linktest):
    # creds, paired, start, 29 s, 3 s (past the 30 s Wi-Fi slot), 21 s (past the 20 s Bluetooth slot)
    assert radios(linktest, "creds 1\npaired 1\nstart\nwait 29\nwait 3\nwait 21\n") == \
        ["off", "off", "wifi", "wifi", "ble", "wifi"]


def test_ble_order_starts_on_bluetooth(linktest):
    assert radios(linktest, "creds 1\npaired 1\norder ble\nstart\nwait 21\n")[-2:] == ["ble", "wifi"]


def test_linked_radio_stays(linktest):
    out = radios(linktest, "creds 1\npaired 1\nstart\nwlinked 1\nwait 120\nwlinked 0\nwait 29\nwait 2\n")
    assert out[-4:] == ["wifi", "wifi", "wifi", "ble"]   # 2 min linked, then its slot starts over


def test_only_what_is_possible(linktest):
    assert radios(linktest, "creds 0\npaired 1\nstart\nwait 60\n")[-2:] == ["ble", "ble"]    # no network: Bluetooth only
    assert radios(linktest, "creds 1\npaired 0\nstart\nwait 60\n")[-2:] == ["wifi", "wifi"]  # never paired: Wi-Fi only
    assert radios(linktest, "creds 0\npaired 0\nstart\n")[-1] == "off"


def test_ring_tap_switches_and_is_kept(linktest):
    out = run(linktest, "creds 1\npaired 1\nstart\nprefer ble\nwait 19\n")
    assert out[-2] == "radio=ble order=ble" and out[-1] == "radio=ble order=ble"


def test_host_order_applies_when_not_linked(linktest):
    assert run(linktest, "creds 1\npaired 1\nstart\ncmd ble\n")[-1] == "radio=ble order=ble"
    # linked over Wi-Fi: the order is stored, the link is not dropped
    assert run(linktest, "creds 1\npaired 1\nstart\nwlinked 1\ncmd ble\nwait 5\n")[-1] == "radio=wifi order=ble"
    assert run(linktest, "cmd nonsense\n")[-1] == "radio=off order=auto"


def test_scan_borrows_the_radio_and_gives_it_back(linktest):
    out = radios(linktest, "creds 1\npaired 1\norder ble\nstart\npause 1\nwait 30\npause 0\n")
    assert out[-3:] == ["ble", "ble", "ble"]   # paused: no switch; afterwards Bluetooth again


def test_scan_gives_back_the_same_radio_not_the_first(linktest):
    # order auto (Wi-Fi first), on Bluetooth after the Wi-Fi slot; a scan lends the radio and Bluetooth comes back
    assert radios(linktest, "creds 1\npaired 1\nstart\nwait 31\npause 1\npause 0\n")[-3:] == ["ble", "ble", "ble"]
