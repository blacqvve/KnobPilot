# Host build of firmware/main/link_mgr.c (#31), driven by host/tests/test_link_order.py.
IDF   ?= $(HOME)/.local/share/toolchains/esp/esp-idf
CJSON := $(IDF)/components/json/cJSON
OUT   := build
FW    := ../../firmware/main

$(OUT)/linktest: linktest.c $(FW)/link_mgr.c $(FW)/link_mgr.h $(wildcard stubs/*.h stubs/freertos/*.h) | $(OUT)
	$(CC) -std=gnu11 -Wall -Wno-unused-function -Istubs -I$(FW) -I$(CJSON) -o $@ linktest.c $(CJSON)/cJSON.c

$(OUT):
	mkdir -p $(OUT)
