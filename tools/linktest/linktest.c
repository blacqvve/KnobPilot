// Host build of the firmware's radio choice (#31): compiles firmware/main/link_mgr.c as is, with the
// radios, the clock and the link store stubbed, and drives it from a script on stdin. host/tests/
// test_link_order.py runs it.
//
//   creds <0|1>      a Wi-Fi network is saved          paired <0|1>   a computer is paired
//   order <o>        stored order (auto/wifi/ble)       start          link_mgr_start + first turn
//   wait <s>         advance the clock s seconds, one turn per second
//   wlinked <0|1>    a host is linked over Wi-Fi        blinked <0|1>  ... over Bluetooth
//   prefer <wifi|ble>  the connection ring's tap        cmd <o>        {"t":"link","order":o} from a host
//   pause <0|1>      a scan borrows the radio
// After every line it prints "radio=<wifi|ble|off> order=<o>".
#include <stdio.h>
#include <stdlib.h>
#include <string.h>

#include "../../firmware/main/link_mgr.c"

static int64_t s_now_us;
int64_t esp_timer_get_time(void) { return s_now_us; }

static bool s_creds, s_paired, s_wifi_up, s_ble_up, s_wlinked, s_blinked;
static char s_ord[8] = "auto";

bool wifi_link_usable(void) { return s_creds; }
bool wifi_link_crashed(void) { return false; }
void wifi_link_up(void) { if (s_creds && !s_ble_up) s_wifi_up = true; }   // both at once would starve the display
void wifi_link_down(void) { s_wifi_up = false; s_wlinked = false; }
bool wifi_link_is_up(void) { return s_wifi_up; }
bool wifi_link_linked(void) { return s_wifi_up && s_wlinked; }
const char *wifi_link_state(void) { return s_wifi_up ? (s_wlinked ? "linked" : "up") : "off"; }
const char *wifi_link_order(void) { return s_ord; }
void wifi_link_set_order(const char *o) { if (link_order_valid(o)) snprintf(s_ord, sizeof(s_ord), "%s", o); }
int wifi_link_hosts(void) { return s_paired ? 1 : 0; }

void ble_link_start(void) { if (s_paired && !s_wifi_up) s_ble_up = true; }
void ble_link_stop(void) { s_ble_up = false; s_blinked = false; }
bool ble_link_on(void) { return s_ble_up; }
bool ble_link_linked(void) { return s_ble_up && s_blinked; }
const char *ble_link_state(void) { return s_ble_up ? (s_blinked ? "linked" : "adv") : "off"; }

const char *proto_link_name(void) { return "none"; }
void proto_sendf(const char *t, const char *f, ...) { (void)t; (void)f; }
bool store_sd_ok(void) { return false; }

static void step(void)
{
    xSemaphoreTake(s_mx, portMAX_DELAY);
    turn();
    xSemaphoreGive(s_mx);
}

int main(void)
{
    char line[128], a[16];
    int n;
    while (fgets(line, sizeof(line), stdin)) {
        if (sscanf(line, "creds %d", &n) == 1) s_creds = n;
        else if (sscanf(line, "paired %d", &n) == 1) s_paired = n;
        else if (sscanf(line, "order %15s", a) == 1) snprintf(s_ord, sizeof(s_ord), "%s", a);
        else if (strncmp(line, "start", 5) == 0) { link_mgr_start(); step(); }
        else if (sscanf(line, "wait %d", &n) == 1) for (int i = 0; i < n; i++) { s_now_us += 1000000; step(); }
        else if (sscanf(line, "wlinked %d", &n) == 1) s_wlinked = n;
        else if (sscanf(line, "blinked %d", &n) == 1) s_blinked = n;
        else if (sscanf(line, "prefer %15s", a) == 1) { link_mgr_prefer(strcmp(a, "ble") == 0 ? RADIO_BLE : RADIO_WIFI); step(); }
        else if (sscanf(line, "cmd %15s", a) == 1) {
            cJSON *m = cJSON_CreateObject();
            cJSON_AddStringToObject(m, "order", a);
            link_mgr_cmd(m);
            cJSON_Delete(m);
            step();
        }
        else if (sscanf(line, "pause %d", &n) == 1) {
            if (n) { link_mgr_pause(true); if (s_ble_up) ble_link_stop(); }   // what scan_cold does
            else { link_mgr_pause(false); step(); }
        }
        else continue;
        printf("radio=%s order=%s\n", link_mgr_radio_name(), s_ord);
    }
    return 0;
}
