cmake_minimum_required(VERSION 3.16)
include($ENV{IDF_PATH}/tools/cmake/project.cmake)
if(KP_PERF)   # idf.py -DKP_PERF=1: frame timing in the log (display.c)
    idf_build_set_property(COMPILE_DEFINITIONS KP_PERF=1 APPEND)
endif()
# The frame is rendered in the panel's byte order (display.c). LVGL 9.4 has no Kconfig entry for that
# blender, so it is switched on here.
idf_build_set_property(COMPILE_DEFINITIONS LV_DRAW_SW_SUPPORT_RGB565_SWAPPED=1 APPEND)
project(knobpilot)
