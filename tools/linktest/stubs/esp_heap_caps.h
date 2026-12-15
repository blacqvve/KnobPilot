#pragma once
#include <stddef.h>
#define MALLOC_CAP_DMA 1
#define MALLOC_CAP_INTERNAL 2
#define MALLOC_CAP_SPIRAM 4
static inline size_t heap_caps_get_free_size(unsigned caps) { (void)caps; return 40000; }
