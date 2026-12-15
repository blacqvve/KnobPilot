#pragma once
// Host build of firmware/main/link_mgr.c (tools/linktest): just enough FreeRTOS to compile it.
#include <stdint.h>
#include <stdbool.h>
typedef void *TaskHandle_t;
typedef void *SemaphoreHandle_t;
typedef uint32_t TickType_t;
typedef int BaseType_t;
#define pdTRUE 1
#define pdFALSE 0
#define portMAX_DELAY 0xffffffffu
#define pdMS_TO_TICKS(ms) (ms)
