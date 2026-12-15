#pragma once
// Which radio carries the wireless link (#31). Wi-Fi and Bluetooth together leave the display too little
// internal DMA RAM (measured: 16.6 KB free, SPI transfers failed), so exactly one runs at a time.
//
// The order: "auto" (nobody chose: Wi-Fi first), "wifi" or "ble" (chosen in the settings or on the
// connection ring). The first one runs; while no host links over it within its slot the knob switches to
// the other one and back, until a host links. A linked radio stays. The cable does not change this: the
// daemon keeps a standby link over whichever radio is up, so pulling the cable hands over at once.
#include <stdbool.h>
#include "cJSON.h"

typedef enum { RADIO_OFF, RADIO_WIFI, RADIO_BLE } radio_t;

void link_mgr_start(void);          // after wifi_link_init()
void link_mgr_poke(void);           // something changed (network saved, paired, scan done): decide again now
void link_mgr_pause(bool on);       // wifi_link.c borrows the radio for a scan
radio_t link_mgr_radio(void);
const char *link_mgr_radio_name(void);   // "wifi" / "ble" / "off"
bool link_mgr_can(radio_t r);       // that radio could run (network saved / computer paired, RAM, no crash)
// The connection ring's choice: this radio first from now on (persisted), switched to at once.
void link_mgr_prefer(radio_t r);
bool link_order_valid(const char *order);
void link_mgr_cmd(const cJSON *msg);    // {"t":"link"}: status, or {"order":...} (any link)
