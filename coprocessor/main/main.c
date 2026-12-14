// The board's second MCU (ESP32-U4WDH, audio / classic Bluetooth). KnobPilot does not use it, it sits on the same
// 3V3 rail as the S3 and the S3 cannot switch it off, so it puts itself to sleep for good (#22).
// Flashing it again: plug the USB-C cable the other way round (CH340); auto-reset wakes it into the bootloader.
#include "driver/rtc_io.h"
#include "esp_sleep.h"

#define PIN_DAC_XSMT 32   // PCM5100A soft mute, low = muted

void app_main(void)
{
    rtc_gpio_init(PIN_DAC_XSMT);
    rtc_gpio_set_direction(PIN_DAC_XSMT, RTC_GPIO_MODE_OUTPUT_ONLY);
    rtc_gpio_set_level(PIN_DAC_XSMT, 0);
    rtc_gpio_hold_en(PIN_DAC_XSMT);
    esp_deep_sleep_start();   // no wake source on purpose
}
