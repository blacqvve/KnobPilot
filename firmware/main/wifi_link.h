#pragma once
// Wireless host link (#18): Wi-Fi station + one authenticated TCP client. See docs/PROTOCOL.md "Wi-Fi".
#include <stdbool.h>
#include "cJSON.h"

#define WIFI_LINK_TCP_PORT    7720   // knob listens
#define WIFI_LINK_BEACON_PORT 7721   // knob broadcasts {"t":"beacon"} here while nobody is connected

void wifi_link_init(void);               // load networks, keys and order (NVS, then the TF card); no radio yet
// The radio is shared with Bluetooth (#31); link_mgr.c raises and lowers it.
bool wifi_link_usable(void);             // a network is saved, the RAM guard did not trip, the last boot did not crash
bool wifi_link_crashed(void);
void wifi_link_up(void);
void wifi_link_down(void);
bool wifi_link_is_up(void);
bool wifi_link_linked(void);             // a host passed the handshake over TCP
const char *wifi_link_order(void);       // "auto" / "wifi" / "ble"
void wifi_link_set_order(const char *order);   // persisted (NVS + TF card)
int wifi_link_hosts(void);               // paired computers
const char *wifi_link_host_name(int i);  // slot 0 = most recently plugged in; "" when unknown
void wifi_link_cmd(const cJSON *msg);    // "wifi" / "pair" messages; the caller makes sure they came over USB
void wifi_link_kick(void);               // drop the TCP client (the host came back on the cable)
void wifi_link_power(bool on_battery);   // modem sleep on battery, full power on the cable
const char *wifi_link_state(void);       // "off" / "nomem" / "connecting" / "up" (has an IP) / "linked" (host connected)
void wifi_link_ip(char *out, int len);   // current IP ("" when not up)
const char *wifi_link_ssid(void);        // network in use or about to be tried ("" = none saved)

// Shared with ble_link.c: the knob id, whether any computer is paired, and the HMAC handshake
// (docs/PROTOCOL.md "Handshake"). link_verify returns the matching computer's slot, or -1.
const char *link_knob_id(void);
bool link_paired(void);
void link_challenge(char nonce[33], char *line, size_t cap);
int link_verify(const char *nonce, const char *reply, char *ok_line, size_t cap);
