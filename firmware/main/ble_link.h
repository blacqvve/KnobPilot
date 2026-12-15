#pragma once
// Direct link over Bluetooth LE (#31): the computer keeps its own Wi-Fi while it talks to the knob.
// One GATT service, JSON lines in both directions, the same HMAC handshake as the Wi-Fi link.
// See docs/PROTOCOL.md "Direct link (BLE)".
#include <stdbool.h>
#include <stddef.h>

// 128-bit UUIDs, also in host/knobpilot/ble.py
#define BLE_LINK_SVC_UUID "a3c87500-8ed3-4bdf-8a39-a01bebede295"
#define BLE_LINK_RX_UUID  "a3c87501-8ed3-4bdf-8a39-a01bebede295"   // host writes lines here
#define BLE_LINK_TX_UUID  "a3c87502-8ed3-4bdf-8a39-a01bebede295"   // knob notifies lines here

void ble_link_start(void);      // raise the stack and advertise (no-op when unpaired or already on)
void ble_link_stop(void);       // drop the host and take the stack down (frees its RAM)
bool ble_link_on(void);
bool ble_link_linked(void);     // a host passed the handshake
const char *ble_link_state(void);   // "off" / "nomem" / "adv" / "linked"
void ble_link_power(bool on_battery);   // slower advertising on the battery
void ble_link_kick(void);       // drop the host (it reconnects)
// Called by proto.c under its TX lock: one line, the newline is added. False = the link is gone.
bool ble_link_send(const char *buf, size_t len);
