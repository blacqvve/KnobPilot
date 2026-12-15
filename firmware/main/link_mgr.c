// One radio at a time (#31): see link_mgr.h.
#include "link_mgr.h"

#include <string.h>

#include "esp_heap_caps.h"
#include "esp_log.h"
#include "esp_timer.h"
#include "freertos/FreeRTOS.h"
#include "freertos/semphr.h"
#include "freertos/task.h"

#include "ble_link.h"
#include "proto.h"
#include "store.h"
#include "wifi_link.h"

static const char *TAG = "link";

// How long a radio gets to bring a host before the other one has a go. Wi-Fi: scan + join + the daemon
// hearing the beacon; Bluetooth: the computer's scan + connect + handshake.
#define WIFI_SLOT_US (30 * 1000 * 1000)
#define BLE_SLOT_US  (20 * 1000 * 1000)

static TaskHandle_t s_task;
static volatile radio_t s_radio = RADIO_OFF;
static volatile int s_pause;
static int64_t s_since;           // the current radio is up (or linked) since
static int64_t s_retry_at;        // a radio failed to start: no new attempt before this
static volatile radio_t s_want;   // link_mgr_prefer(): switch to this one at the next turn
static SemaphoreHandle_t s_mx;    // one radio change at a time (the scan borrows the radio meanwhile)

bool link_order_valid(const char *o)
{
    return o && (strcmp(o, "auto") == 0 || strcmp(o, "wifi") == 0 || strcmp(o, "ble") == 0);
}

static radio_t first(void) { return strcmp(wifi_link_order(), "ble") == 0 ? RADIO_BLE : RADIO_WIFI; }
static radio_t other(radio_t r) { return r == RADIO_WIFI ? RADIO_BLE : RADIO_WIFI; }

radio_t link_mgr_radio(void) { return s_radio; }

const char *link_mgr_radio_name(void)
{
    return s_radio == RADIO_WIFI ? "wifi" : s_radio == RADIO_BLE ? "ble" : "off";
}

bool link_mgr_can(radio_t r)
{
    if (wifi_link_crashed()) return false;
    if (r == RADIO_WIFI) return wifi_link_usable();
    if (r == RADIO_BLE) return wifi_link_hosts() > 0 && strcmp(ble_link_state(), "nomem") != 0;
    return false;
}

static void send_status(void)
{
    proto_sendf("link", "\"order\":\"%s\",\"radio\":\"%s\",\"via\":\"%s\",\"wifi\":\"%s\",\"ble\":\"%s\",\"sd\":%d,\"dma\":%u",
                wifi_link_order(), link_mgr_radio_name(), proto_link_name(), wifi_link_state(), ble_link_state(),
                store_sd_ok(), (unsigned)heap_caps_get_free_size(MALLOC_CAP_DMA | MALLOC_CAP_INTERNAL));
}

static void go(radio_t r)
{
    if (r == s_radio) return;
    if (s_radio == RADIO_WIFI) wifi_link_down();
    if (s_radio == RADIO_BLE) ble_link_stop();
    s_radio = RADIO_OFF;
    if (r == RADIO_WIFI) {
        wifi_link_up();
        if (wifi_link_is_up()) s_radio = RADIO_WIFI;
    } else if (r == RADIO_BLE) {
        ble_link_start();
        if (ble_link_on()) s_radio = RADIO_BLE;
    }
    s_since = esp_timer_get_time();
    if (r != RADIO_OFF && s_radio == RADIO_OFF) s_retry_at = s_since + 10 * 1000 * 1000;   // back off, no hot loop
    ESP_LOGI(TAG, "radio: %s (internal DMA free %u)", link_mgr_radio_name(),
             (unsigned)heap_caps_get_free_size(MALLOC_CAP_DMA | MALLOC_CAP_INTERNAL));
    send_status();
}

static bool linked(void)
{
    return (s_radio == RADIO_WIFI && wifi_link_linked()) || (s_radio == RADIO_BLE && ble_link_linked());
}

static void turn(void)
{
    if (s_pause) return;
    int64_t now = esp_timer_get_time();
    radio_t want = s_want;
    if (want != RADIO_OFF) {   // chosen on the ring: go there now, whatever is up
        s_want = RADIO_OFF;
        if (link_mgr_can(want)) { go(want); return; }
    }
    // Nothing (more) possible here: the other one, or none.
    if (s_radio != RADIO_OFF && !link_mgr_can(s_radio)) {
        go(link_mgr_can(other(s_radio)) ? other(s_radio) : RADIO_OFF);
        return;
    }
    if (s_radio == RADIO_OFF) {
        if (now < s_retry_at) return;
        radio_t f = first();
        if (link_mgr_can(f)) go(f);
        else if (link_mgr_can(other(f))) go(other(f));
        return;
    }
    if (linked()) {   // a linked radio stays; its slot starts again when the host goes
        s_since = now;
        return;
    }
    int64_t slot = s_radio == RADIO_WIFI ? WIFI_SLOT_US : BLE_SLOT_US;
    if (now - s_since > slot && link_mgr_can(other(s_radio))) {
        ESP_LOGI(TAG, "no host over %s for %llds: trying the other radio", link_mgr_radio_name(),
                 (long long)((now - s_since) / 1000000));
        go(other(s_radio));
    }
}

static void task(void *arg)
{
    for (;;) {
        ulTaskNotifyTake(pdTRUE, pdMS_TO_TICKS(1000));
        xSemaphoreTake(s_mx, portMAX_DELAY);
        turn();
        xSemaphoreGive(s_mx);
    }
}

void link_mgr_start(void)
{
    s_mx = xSemaphoreCreateMutex();
    if (wifi_link_crashed()) return;   // the crash guard: cable only for this boot
    // Internal-RAM stack: raising a radio reads the PHY calibration from flash (NVS) on this task, and a
    // flash read with the cache off asserts on a PSRAM stack (seen with Bluetooth as the first radio).
    xTaskCreatePinnedToCore(task, "link_mgr", 4096, NULL, 4, &s_task, 0);
}

void link_mgr_poke(void)
{
    if (s_task) xTaskNotifyGive(s_task);
}

void link_mgr_pause(bool on)
{
    if (s_mx) xSemaphoreTake(s_mx, portMAX_DELAY);   // not in the middle of go()
    s_pause += on ? 1 : -1;
    if (s_pause < 0) s_pause = 0;
    if (!on && !s_pause) {   // lent for a scan: raise the same radio again, not the order's first
        if (s_radio == RADIO_BLE && !ble_link_on()) { s_radio = RADIO_OFF; s_want = RADIO_BLE; }
        if (s_radio == RADIO_WIFI && !wifi_link_is_up()) { s_radio = RADIO_OFF; s_want = RADIO_WIFI; }
    }
    if (s_mx) xSemaphoreGive(s_mx);
    if (!on) link_mgr_poke();
}

void link_mgr_prefer(radio_t r)
{
    wifi_link_set_order(r == RADIO_BLE ? "ble" : "wifi");
    s_want = r;
    link_mgr_poke();
}

void link_mgr_cmd(const cJSON *m)
{
    const char *order = cJSON_GetStringValue(cJSON_GetObjectItem(m, "order"));
    if (link_order_valid(order)) {
        wifi_link_set_order(order);
        // A changed order only matters while nothing is linked: the first radio gets its turn now.
        if (!linked() && s_radio != first()) s_want = first();
        link_mgr_poke();
        vTaskDelay(pdMS_TO_TICKS(50));
    }
    send_status();
}
