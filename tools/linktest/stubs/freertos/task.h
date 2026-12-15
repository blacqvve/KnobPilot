#pragma once
#include "freertos/FreeRTOS.h"
static inline void vTaskDelay(TickType_t t) { (void)t; }
static inline uint32_t ulTaskNotifyTake(BaseType_t c, TickType_t t) { (void)c; (void)t; return 0; }
static inline void xTaskNotifyGive(TaskHandle_t t) { (void)t; }
static inline BaseType_t xTaskCreatePinnedToCoreWithCaps(void (*f)(void *), const char *n, uint32_t s, void *a, int p,
                                                         TaskHandle_t *h, int c, uint32_t caps)
{ (void)f; (void)n; (void)s; (void)a; (void)p; (void)c; (void)caps; if (h) *h = (void *)1; return pdTRUE; }
static inline BaseType_t xTaskCreatePinnedToCore(void (*f)(void *), const char *n, uint32_t s, void *a, int p,
                                                 TaskHandle_t *h, int c)
{ return xTaskCreatePinnedToCoreWithCaps(f, n, s, a, p, h, c, 0); }
