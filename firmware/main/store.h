#pragma once
// The knob's own record on the TF card (#31): saved networks, the computers it was plugged into and the
// link order, in /sd/knobpilot/link.json. Secrets (Wi-Fi passwords, link keys) are sealed with
// AES-256-GCM under a per-device key kept in NVS, so the card alone gives nothing away. Without a card
// everything keeps living in NVS (wifi_link.c writes both).
#include <stdbool.h>
#include <stddef.h>
#include "cJSON.h"

bool store_init(void);            // mount the card (once); false = no card, NVS only
bool store_sd_ok(void);           // mounted and writable
cJSON *store_load(void);          // the record, NULL when missing or unreadable (caller deletes)
bool store_save(const cJSON *rec);
// Seal / open one secret: "enc:" + hex(iv | tag | ciphertext). open returns false for a foreign card.
bool store_seal(const void *plain, size_t len, char *out, size_t cap);
int store_open(const char *sealed, void *out, size_t cap);   // bytes written, -1 on failure
