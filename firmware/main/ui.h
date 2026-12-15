#pragma once
#include <stdbool.h>
#include "cJSON.h"
#include "lvgl.h"

#define KNOBPILOT_FW_VERSION "0.2.0-knobos"

void ui_init(lv_display_t *disp);
// Called from the protocol RX task (takes the LVGL lock itself).
void ui_on_host_msg(const cJSON *msg);
// Called from the knob task (takes the LVGL lock itself).
void ui_on_knob(int steps);
// Power task (#18): the knob's own battery (pct -1 = unknown; ext = on the cable) and link changes.
// Both take the LVGL lock themselves.
void ui_knob_battery(int pct, bool ext, int ext_min);   // ext_min: time on the cable (#24)
typedef enum { UI_LINK_LOST, UI_LINK_WIFI, UI_LINK_BLE } ui_link_event_t;
void ui_link_event(ui_link_event_t ev);
void ui_battery_empty(void);   // last card before deep sleep
bool ui_sleep_due(void);       // on the battery and untouched long enough for deep sleep (#22)
void ui_sleep(void);           // screen and touch off; never returns the LVGL lock, deep sleep follows

// Power analysis (#20): what the UI is doing right now (screen state, page, refresh period).
typedef struct { const char *screen; const char *page; int backlight; int refresh_ms; } ui_power_info_t;
void ui_power_info(ui_power_info_t *out);
