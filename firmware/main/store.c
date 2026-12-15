// TF card record (#31). The slot is wired to the S3 in SDMMC 4-bit mode (schematic sheet 2/4:
// CLK 4, CMD 3, D0 5, D1 6, D2 42, D3 2, 10k pull-ups, no card-detect line).
#include "store.h"

#include <stdio.h>
#include <string.h>
#include <sys/stat.h>

#include "driver/sdmmc_host.h"
#include "esp_heap_caps.h"
#include "esp_log.h"
#include "esp_random.h"
#include "esp_vfs_fat.h"
#include "mbedtls/gcm.h"
#include "nvs.h"
#include "sdmmc_cmd.h"

static const char *TAG = "store";

#define MOUNT    "/sd"
#define DIR_PATH MOUNT "/knobpilot"
#define FILE_PATH DIR_PATH "/link.json"
#define TMP_PATH  DIR_PATH "/link.tmp"
#define REC_MAX  8192
#define IV_LEN   12
#define TAG_LEN  16

static bool s_ok, s_tried;
static uint8_t s_dk[32];
static bool s_have_dk;

static bool device_key(void)
{
    if (s_have_dk) return true;
    nvs_handle_t h;
    if (nvs_open("kpstore", NVS_READWRITE, &h) != ESP_OK) return false;
    size_t l = sizeof(s_dk);
    if (nvs_get_blob(h, "dk", s_dk, &l) != ESP_OK || l != sizeof(s_dk)) {
        esp_fill_random(s_dk, sizeof(s_dk));
        if (nvs_set_blob(h, "dk", s_dk, sizeof(s_dk)) != ESP_OK || nvs_commit(h) != ESP_OK) {
            nvs_close(h);
            return false;
        }
    }
    nvs_close(h);
    s_have_dk = true;
    return true;
}

bool store_init(void)
{
    if (s_tried) return s_ok;
    s_tried = true;
    sdmmc_host_t host = SDMMC_HOST_DEFAULT();
    host.max_freq_khz = SDMMC_FREQ_DEFAULT;   // 20 MHz: a few small writes, no need for more
    sdmmc_slot_config_t slot = SDMMC_SLOT_CONFIG_DEFAULT();
    slot.width = 4;
    slot.clk = 4;
    slot.cmd = 3;
    slot.d0 = 5;
    slot.d1 = 6;
    slot.d2 = 42;
    slot.d3 = 2;
    esp_vfs_fat_sdmmc_mount_config_t mc = {
        .format_if_mount_failed = false,   // never wipe somebody's card
        .max_files = 2,
        .allocation_unit_size = 16 * 1024,
    };
    sdmmc_card_t *card = NULL;
    esp_err_t e = esp_vfs_fat_sdmmc_mount(MOUNT, &host, &slot, &mc, &card);
    if (e != ESP_OK) {
        ESP_LOGW(TAG, "no TF card (%s): settings stay in NVS", esp_err_to_name(e));
        return false;
    }
    mkdir(DIR_PATH, 0775);
    s_ok = device_key();
    ESP_LOGI(TAG, "TF card mounted (%llu MB)%s", (unsigned long long)((uint64_t)card->csd.capacity *
             card->csd.sector_size / (1024 * 1024)), s_ok ? "" : ", no device key");
    return s_ok;
}

bool store_sd_ok(void) { return s_ok; }

static void hex(const uint8_t *in, size_t n, char *out)
{
    static const char *d = "0123456789abcdef";
    for (size_t i = 0; i < n; i++) { out[2 * i] = d[in[i] >> 4]; out[2 * i + 1] = d[in[i] & 15]; }
    out[2 * n] = 0;
}

static int nib(char c)
{
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return c - 'a' + 10;
    return -1;
}

bool store_seal(const void *plain, size_t len, char *out, size_t cap)
{
    size_t total = IV_LEN + TAG_LEN + len;
    if (!device_key() || len > 128 || cap < 4 + 2 * total + 1) return false;
    uint8_t buf[IV_LEN + TAG_LEN + 128];
    esp_fill_random(buf, IV_LEN);
    mbedtls_gcm_context g;
    mbedtls_gcm_init(&g);
    bool ok = mbedtls_gcm_setkey(&g, MBEDTLS_CIPHER_ID_AES, s_dk, 256) == 0 &&
              mbedtls_gcm_crypt_and_tag(&g, MBEDTLS_GCM_ENCRYPT, len, buf, IV_LEN, NULL, 0, plain,
                                        buf + IV_LEN + TAG_LEN, TAG_LEN, buf + IV_LEN) == 0;
    mbedtls_gcm_free(&g);
    if (!ok) return false;
    memcpy(out, "enc:", 4);
    hex(buf, total, out + 4);
    return true;
}

int store_open(const char *sealed, void *out, size_t cap)
{
    if (!sealed || strncmp(sealed, "enc:", 4) != 0 || !device_key()) return -1;
    const char *h = sealed + 4;
    size_t hl = strlen(h);
    if (hl % 2 || hl / 2 < IV_LEN + TAG_LEN || hl / 2 > IV_LEN + TAG_LEN + 128) return -1;
    uint8_t buf[IV_LEN + TAG_LEN + 128];
    size_t n = hl / 2;
    for (size_t i = 0; i < n; i++) {
        int a = nib(h[2 * i]), b = nib(h[2 * i + 1]);
        if (a < 0 || b < 0) return -1;
        buf[i] = (uint8_t)(a << 4 | b);
    }
    size_t len = n - IV_LEN - TAG_LEN;
    if (len > cap) return -1;
    mbedtls_gcm_context g;
    mbedtls_gcm_init(&g);
    bool ok = mbedtls_gcm_setkey(&g, MBEDTLS_CIPHER_ID_AES, s_dk, 256) == 0 &&
              mbedtls_gcm_auth_decrypt(&g, len, buf, IV_LEN, NULL, 0, buf + IV_LEN, TAG_LEN,
                                       buf + IV_LEN + TAG_LEN, out) == 0;
    mbedtls_gcm_free(&g);
    return ok ? (int)len : -1;
}

cJSON *store_load(void)
{
    if (!s_ok) return NULL;
    FILE *f = fopen(FILE_PATH, "r");
    if (!f) return NULL;
    char *buf = heap_caps_malloc(REC_MAX, MALLOC_CAP_SPIRAM);
    size_t n = buf ? fread(buf, 1, REC_MAX - 1, f) : 0;
    fclose(f);
    cJSON *rec = NULL;
    if (n) {
        buf[n] = 0;
        rec = cJSON_Parse(buf);
        if (!cJSON_IsObject(rec)) { cJSON_Delete(rec); rec = NULL; }
    }
    free(buf);
    if (!rec) ESP_LOGW(TAG, "%s unreadable", FILE_PATH);
    return rec;
}

bool store_save(const cJSON *rec)
{
    if (!s_ok || !rec) return false;
    char *js = cJSON_Print(rec);   // indented: someone may read it on a computer
    if (!js) return false;
    FILE *f = fopen(TMP_PATH, "w");
    bool ok = f && fputs(js, f) >= 0;
    if (f) ok = (fclose(f) == 0) && ok;
    cJSON_free(js);
    // FAT has no atomic replace: remove, then rename. A crash in between leaves link.tmp, which the
    // next save overwrites; NVS still holds the same data meanwhile.
    if (ok) {
        remove(FILE_PATH);
        ok = rename(TMP_PATH, FILE_PATH) == 0;
    }
    if (!ok) ESP_LOGW(TAG, "write failed");
    return ok;
}
