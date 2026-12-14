# Battery: where it goes (#20, #22)

## The night of 12 Dec 2026
From `~/.knobpilot/{battery,power}.jsonl`: unplugged at 00:13 with 81 % (3926 mV), empty at 02:50 (3428 mV), on Wi-Fi.
From 01:13 on the screen was dark 100 % of the time (0 frames, CPU 1-2 %), and the cell still fell from 3778 to
3432 mV, about as fast as while the screen was partly lit. With the nominal 800 mAh cell that is very roughly
200-250 mA on average. The percent comes from the voltage, so treat this as an estimate, not a measurement.

What stayed on while "asleep":

| Consumer | State then | Now |
|---|---|---|
| Second MCU (ESP32-U4WDH) | factory Bluetooth audio + BLE HID firmware, always on the 3V3 rail | deep sleep (`coprocessor/`) |
| ESP32-S3 + Wi-Fi | awake, 160 MHz fixed | 80 MHz while dark; deep sleep after 10 min untouched |
| LCD controller | scanning with the backlight off | SLPIN while dark |
| DAC, its LDO, CH340, regulators | powered | unchanged (no switch on the board) |

The split between these was not measured (no ammeter).

## Behaviour on the battery
Idle face after 15 s, dark after 1 min, deep sleep after 10 min without knob or touch (not while an approval is
waiting or a game runs). Asleep, nothing from the computer arrives; turning the knob wakes it (it boots to Home and
reconnects). The cable has no wake pin, so the knob looks for it once a minute. It never sleeps with a USB host.

Since #30 the CPU is at 240 MHz only while a frame is rendered and pushed (`display.c` holds the lock) and at
80 MHz between frames, on the screen lit or dark; before that a lit screen ran at a fixed 160 MHz.

## Second MCU
`coprocessor/` is its whole firmware. Flash with the USB-C plug turned the other way round (a CH340 port appears):
`idf.py -C coprocessor -p /dev/ttyUSB0 flash`. The factory image was saved before the first flash
(`~/Projects/_veri/KnobPilot/esp32-companion-factory-4MB.bin`, this machine); restore with
`esptool.py -p /dev/ttyUSB0 write_flash 0 <file>`.

## Measuring
`knobpilot power on`, `knobpilot power mark <label>`, unplug, later `knobpilot power report`; `knobpilot battery`
gives %/h per page and link.

## Not done
Automatic light sleep while dark but still linked (needs level-triggered knob wake and stopping the LVGL tick).
Worth it only if the 10 minutes before deep sleep still costs too much.
