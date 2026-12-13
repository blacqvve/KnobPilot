#pragma once
#include "esp_err.h"
typedef void *esp_pm_lock_handle_t;
#define ESP_PM_CPU_FREQ_MAX 0
static inline esp_err_t esp_pm_lock_create(int type, int arg, const char *name, esp_pm_lock_handle_t *out) { (void)type; (void)arg; (void)name; *out = 0; return ESP_OK; }
static inline esp_err_t esp_pm_lock_acquire(esp_pm_lock_handle_t h) { (void)h; return ESP_OK; }
static inline esp_err_t esp_pm_lock_release(esp_pm_lock_handle_t h) { (void)h; return ESP_OK; }
