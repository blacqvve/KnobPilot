#pragma once
#include <stdbool.h>
static inline bool lvgl_port_lock(int t) { (void)t; return true; }
static inline void lvgl_port_unlock(void) {}

// pulled in by the real header
static inline void vTaskDelay(unsigned ticks) { (void)ticks; }
#define pdMS_TO_TICKS(ms) (ms)
