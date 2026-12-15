# Graph Report - KnobPilot  (2026-12-15)

## Corpus Check
- 258 files · ~310,858 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 63 file(s) not represented in the graph (top: .woff2 24, .jsonl 14, (none) 10)

## Summary
- 2703 nodes · 6245 edges · 141 communities (94 shown, 47 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 450 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `0c346683`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- issue-9/tools/gen.py
- device.py
- on_theme
- sim_main.c
- resources
- resources
- macos.py
- ui-fit-gate.sh
- cli.py
- gen_r1.py
- theme.py
- issue-15/gen.py
- resources
- Issue #6 — Game Modu · görev listesi
- KnobPilot
- graphify-bootstrap.sh
- notifications.py
- lv_event_t
- graphify-autopush.sh
- display.c
- Omarchy test checklist
- install-linux.sh
- linux.py
- boot_anim.c
- resources
- gen_r2.py
- battery.c
- statusline-tee.sh
- Daemon
- gen.py
- app_main
- issue-7/tools/gen_r2.py
- _hypr_window
- dependencies
- project.yaml
- knobpilot
- firmware/main/main.c
- BleConn
- ui.c
- wifi_link.c
- ui-fit-snap.sh
- issue-7/tools/gen_r1.py
- lv_obj_t
- Device
- Issue #7 — Temalar · görev listesi
- Issue #7 — Temalar · tasarım özeti
- ui_on_host_msg
- Issue #15 — Apple Watch arayüzü · görev listesi
- sessions.py
- autosetup.py
- Issue #9 — Farklı tasarımlar · görev listesi
- KnobPilot wire protocol
- test_ble.py
- Issue #29 — Uykudan kalkma · görev listesi
- Issue #15 — Apple Watch arayüzü · özet
- Issue #9 — Farklı tasarımlar · tasarım özeti
- run.sh script
- test_jog.py
- idle_refresh
- HAPort
- settings_logic.py
- adaylar.md
- menubar.py
- make
- time
- battery_log.py
- gen_runcat.py
- test_ha.py
- sim/README.md
- test_wifi_nets.py
- AppDelegate
- link_mgr.c
- DbusNotificationReader
- Daemon
- Issue #6 — Game Modu · tasarım özeti
- idle_refresh
- Msg
- LoginItem
- gen_style_fonts.py
- Porting KnobOS features onto KnobPilot
- proto.c
- Msg
- StatusModel
- linktest.c
- parse_sonora_queue
- parse_pactl_sinks
- xSemaphoreTake
- KnobPilot playbook
- run_with_daemon
- ._battery_loop
- KnobPilot @VERSION@
- Injector
- setup-mangohud.sh
- manifest.json
- FakeClient
- base64.h
- Issue #29 — Uykudan kalkma · tasarım özeti
- build.sh
- Package.swift
- release.sh
- asyncio
- ._profile_sync
- Client
- ._poll_blocking
- ble_link.c
- 4. Porting plan
- ha.py
- gen_style_fonts.py
- store.c
- update_config
- sessions_set
- Settings.swift
- test_link_order.py
- game_render
- printer_message
- now_playing

## God Nodes (most connected - your core abstractions)
1. `Daemon` - 51 edges
2. `ui_on_host_msg()` - 50 edges
3. `make()` - 42 edges
4. `at()` - 41 edges
5. `label()` - 36 edges
6. `Device` - 32 edges
7. `haptic_play()` - 31 edges
8. `flex()` - 29 edges
9. `lab()` - 27 edges
10. `ui_init()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `1. KnobPilot architecture (what we build on)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `6. Companion (Swift) -> Python host: what must move` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `Phase 3: AI limits multi-account + gauges (about 6-8 days)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `Host → knob` --references--> `semantic()`  [INFERRED]
  docs/PROTOCOL.md → host/knobpilot/theme.py
- `Rules` --references--> `kit_bar()`  [INFERRED]
  docs/ADDING-A-PAGE.md → firmware/main/ui.c

## Import Cycles
- None detected.

## Communities (141 total, 47 thin omitted)

### Community 0 - "issue-9/tools/gen.py"
Cohesion: 0.08
Nodes (88): arc(), arc_path(), arrow(), ask_body(), at(), build(), cell(), cssvars() (+80 more)

### Community 1 - "device.py"
Cohesion: 0.07
Nodes (7): app_of(), macos_bluetooth_ok(), pair_message(), NotificationReader, parse_record(), test_no_bluetooth_without_usage_description(), test_pair_message_says_who_we_are()

### Community 2 - "on_theme"
Cohesion: 0.13
Nodes (30): auto_desc(), builtin_find(), color_u32(), current_desc(), entry_name(), fade_mid_cb(), game_strip(), on_theme() (+22 more)

### Community 3 - "sim_main.c"
Cohesion: 0.05
Nodes (40): pct_store_task(), kp_icon_create(), kp_icon_draw(), kp_icon_font(), kp_icon_str(), device_key(), on_pages(), pages_load() (+32 more)

### Community 4 - "resources"
Cohesion: 0.05
Nodes (41): confirm, danger, effects, estimate, group, id, name, params (+33 more)

### Community 5 - "resources"
Cohesion: 0.05
Nodes (39): abort_warning, confirm, cwd, danger, effects, estimate, group, holds (+31 more)

### Community 6 - "macos.py"
Cohesion: 0.05
Nodes (34): fetch(), _music_art(), _spotify_art(), to_rgb565(), _url_art(), ensure_media_control(), _find(), find_brew() (+26 more)

### Community 8 - "cli.py"
Cohesion: 0.09
Nodes (34): _bat_text(), build_launcher_app(), cmd_battery(), cmd_deps(), cmd_flash(), cmd_hook(), cmd_install_hooks(), cmd_install_service() (+26 more)

### Community 9 - "gen_r1.py"
Cohesion: 0.15
Nodes (29): arc_path(), bezel_bottom(), bezel_full(), btn(), bubble(), card(), cell(), dots() (+21 more)

### Community 10 - "theme.py"
Cohesion: 0.08
Nodes (30): builtin(), contrast(), lin(), rel(), current(), _derive(), from_alacritty(), from_colors_toml() (+22 more)

### Community 11 - "issue-15/gen.py"
Cohesion: 0.05
Nodes (68): ax_px(), badge2(), bub(), close_btn(), durum_page(), dyn(), fam(), fisheye() (+60 more)

### Community 12 - "resources"
Cohesion: 0.09
Nodes (21): confirm, danger, effects, id, name, run, resources, actions (+13 more)

### Community 13 - "Issue #6 — Game Modu · görev listesi"
Cohesion: 0.29
Nodes (6): Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #6 — Game Modu · görev listesi, Ortak sahte durum, Ölçülmüş tık sayısı (Tur 2 — v1, v2, v3 düzeltildi; v4 Tur 1'de elendi)

### Community 14 - "KnobPilot"
Cohesion: 0.40
Nodes (4): Adding a screen (page framework, #13), graphify, KnobPilot, UI fit review (mandatory, all agents)

### Community 16 - "notifications.py"
Cohesion: 0.12
Nodes (12): battery_devices(), parse_bluetoothctl_info(), parse_headsetcontrol(), parse_upower(), match_app(), parse_notify(), test_bluetoothctl_battery(), test_headsetcontrol_battery() (+4 more)

### Community 17 - "lv_event_t"
Cohesion: 0.11
Nodes (33): aud_swipe_cb(), aud_tap_cb(), btn_event_cb(), game_badge_cb(), game_card_set(), game_chrome(), game_drop(), game_end() (+25 more)

### Community 19 - "display.c"
Cohesion: 0.07
Nodes (18): backlight_init(), cpu_boost_cb(), display_backlight_on(), display_init(), display_set_backlight_cap(), display_set_brightness(), flush_cb(), flush_guard_cb() (+10 more)

### Community 20 - "Omarchy test checklist"
Cohesion: 0.17
Nodes (11): 1. Install, 2. Theme, 3. Home page (playerctl / wpctl), 4. System page, 5. Inbox (D-Bus notifications), 6. Claude page, 7. Recovery, Home PC (Omarchy) setup state (2026-12-05) (+3 more)

### Community 22 - "linux.py"
Cohesion: 0.18
Nodes (14): focus_pid(), get_volume(), hypr_clients(), media_key(), _osd(), parse_wpctl_volume(), play_queue_item(), _run() (+6 more)

### Community 23 - "boot_anim.c"
Cohesion: 0.14
Nodes (27): boot_anim_start(), cl(), cyber_build(), cyber_frame(), d20_build(), d20_frame(), dash_build(), dash_frame() (+19 more)

### Community 24 - "resources"
Cohesion: 0.15
Nodes (12): resources, cwd, desc, estimate, group, id, kind, name (+4 more)

### Community 25 - "gen_r2.py"
Cohesion: 0.14
Nodes (29): arc_path(), badge(), bezel_game_bottom(), bezel_game_full(), btn(), card(), cell(), dots() (+21 more)

### Community 26 - "battery.c"
Cohesion: 0.07
Nodes (18): battery_mv(), battery_on_cable(), battery_pct_from_mv(), battery_poll(), battery_state(), pct_load(), pct_store(), haptic_effect() (+10 more)

### Community 29 - "gen.py"
Cohesion: 0.07
Nodes (61): actions(), arc(), arc_path(), badge(), box(), btn(), card(), cell() (+53 more)

### Community 30 - "app_main"
Cohesion: 0.12
Nodes (11): battery_init(), display_panel_sleep(), knob_init(), app_main(), deep_sleep(), report_last_panic(), proto_init(), store_init() (+3 more)

### Community 31 - "issue-7/tools/gen_r2.py"
Cohesion: 0.08
Nodes (55): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+47 more)

### Community 32 - "_hypr_window"
Cohesion: 0.06
Nodes (34): 10. Açık Kararlar ve Pi / Araç Üstü Doğrulama Listesi, 1. Yönetici Özeti, 2. Sistem Mimarisi ve Veri Akışı, 3.1 KnobPilot Donanım Yetenekleri ve Kısıtları, 3.2 Kritik Araç İçi Donanım Riskleri ve Önlemleri, 3.3 Fiziksel Montaj Konumları, 3. Donanım Analizi, Fiziksel Kısıtlar ve Araç İçi Güvenlik, 4.1 Taşıma Katmanları Karşılaştırması (+26 more)

### Community 33 - "dependencies"
Cohesion: 0.33
Nodes (5): dependencies, espressif/esp_lcd_st77916, espressif/esp_lvgl_port, idf, lvgl/lvgl

### Community 34 - "project.yaml"
Cohesion: 0.40
Nodes (4): desc, name, project, root

### Community 38 - "BleConn"
Cohesion: 0.06
Nodes (6): BleConn, BleLink, is_knob(), knob_id_from_name(), BeaconListener, test_name_and_service_filter()

### Community 39 - "ui.c"
Cohesion: 0.05
Nodes (44): anim_run(), art_xfade_done(), ask_remove(), aud_can_pull(), aud_open(), aud_open_now(), aud_pull_cb(), aud_timer_cb() (+36 more)

### Community 40 - "wifi_link.c"
Cohesion: 0.07
Nodes (36): proto_set_tcp(), style_restart_cb(), apply_ps(), authenticate(), beacon(), beacon_wanted(), client_task(), eq_const() (+28 more)

### Community 43 - "issue-7/tools/gen_r1.py"
Cohesion: 0.09
Nodes (51): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+43 more)

### Community 44 - "lv_obj_t"
Cohesion: 0.09
Nodes (49): bt_color(), bt_icon(), bt_idle_fill(), build_audio(), build_bright_chip(), build_bt(), build_chrome(), build_claude() (+41 more)

### Community 45 - "Device"
Cohesion: 0.11
Nodes (5): Device, read(), read(), read(), find_port()

### Community 47 - "Issue #7 — Temalar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var (tasarımın üstüne kurulduğu şey), Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #7 — Temalar · görev listesi, Ortak sahte durum, Tur 1 ölçümü (kayıt), Tur 2 ölçümü (kayıt; v1 T2'de Home'dan giriş sayılmamıştı, doğrusu 4) (+1 more)

### Community 48 - "Issue #7 — Temalar · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #7 — Temalar · tasarım özeti, Puanlar (akış puanı · görev ortalaması, 1–5), Tur 3'te v1'de değişenler (Tur 2 bulgularından), Uygulama notları, Uygulamada yapılacak cila (Tur 3 bulgularından), Yönler, Öneri: v1 Kartela

### Community 49 - "ui_on_host_msg"
Cohesion: 0.12
Nodes (41): Host → knob, power_task(), proto_sendf(), anim_bright_cb(), art_begin(), art_chunk(), art_end(), art_fade_in() (+33 more)

### Community 50 - "Issue #15 — Apple Watch arayüzü · görev listesi"
Cohesion: 0.22
Nodes (8): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #15 — Apple Watch arayüzü · görev listesi, Ortak sahte durum, Tur 2 (kullanıcı geri bildirimi: Apple Watch'un uygulama menüsüne sadık olsun, 7 çizim stilinin hepsiyle uyumlu olsun), Ölçülmüş tık sayısı (Home'dan; menüyü açan hareket dahil)

### Community 51 - "sessions.py"
Cohesion: 0.08
Nodes (23): ago(), _agy_file_reset(), agy_usage(), claude_meta(), context_percent(), focus(), _host_app(), _hypr_window() (+15 more)

### Community 52 - "autosetup.py"
Cohesion: 0.15
Nodes (15): apply_profile(), build_profile(), decide(), _diff(), known_networks(), _load_state(), _mac_wifi_iface(), mark_synced() (+7 more)

### Community 53 - "Issue #9 — Farklı tasarımlar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #9 — Farklı tasarımlar · görev listesi, Ortak sahte durum, Stil seçimi (bütün yönlerde aynı mekanizma), Tur 1 ölçümü (kayıt; sayım Home'dan başlar) (+1 more)

### Community 54 - "KnobPilot wire protocol"
Cohesion: 0.06
Nodes (31): Adding a page, Steps, The page kit (`kp_*`), The table entry (`page_def_t`), Battery: where it goes (#20, #22), Behaviour on the battery, Measuring, Not done (+23 more)

### Community 55 - "test_ble.py"
Cohesion: 0.08
Nodes (24): handshake(), host_answer(), knob_ok(), load_key(), mac(), read_line(), signature(), FakeKnob (+16 more)

### Community 56 - "Issue #29 — Uykudan kalkma · görev listesi"
Cohesion: 0.25
Nodes (7): Cihaz bağlamı, Görevler, İstek, Issue #29 — Uykudan kalkma · görev listesi, Ortak sahte durum, Süre (koddan tahmin, cihazda ölçülmedi), Tık sayısı (uyandıran çevirme dahil değil)

### Community 57 - "Issue #15 — Apple Watch arayüzü · özet"
Cohesion: 0.29
Nodes (6): Araştırma (Apple Watch uygulama menüsü), Issue #15 — Apple Watch arayüzü · özet, Puanlar (claude · 1–5), Uygulamada yapılacak cila, Yönler (Tur 2), Öneri: v6 Petek · düğme yakınlaştırır (v4'ün gezintisiyle birlikte)

### Community 58 - "Issue #9 — Farklı tasarımlar · tasarım özeti"
Cohesion: 0.25
Nodes (7): Ekrana sığma düzeltmesi (Tur 2'den sonra), Issue #9 — Farklı tasarımlar · tasarım özeti, Puanlar (akış puanı · görev ortalaması, 1–5; yalnız claude), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulguları), Yönler, Öneri: önce v3 Manşet, sonra sırayla diğerleri

### Community 59 - "run.sh script"
Cohesion: 0.14
Nodes (7): menu.sh script, menuwalk.sh script, newpage.sh script, pages2.sh script, pages.sh script, run.sh script, thumbs.sh script

### Community 60 - "test_jog.py"
Cohesion: 0.09
Nodes (14): handle(), Injector, plan(), status(), trusted(), FakeDaemon, FakeInj, test_handle_injects_when_trusted() (+6 more)

### Community 61 - "idle_refresh"
Cohesion: 0.07
Nodes (16): load(), _desktop_alert(), duration(), _newest_live(), _read_header_and_tail(), sample(), short_name(), Tracker (+8 more)

### Community 63 - "settings_logic.py"
Cohesion: 0.10
Nodes (17): full_disk_access_hint(), ha_save_values(), ha_test_url(), http_get(), hub_test_url(), normalize_url(), _summary(), test_ha() (+9 more)

### Community 66 - "menubar.py"
Cohesion: 0.19
Nodes (11): ax_line(), build_model(), enabled(), ha_line(), link_line(), fake(), test_enabled(), test_ha_lines() (+3 more)

### Community 67 - "make"
Cohesion: 0.09
Nodes (24): make(), bg(), run(), buildWifi(), field(), haTest_(), hubTest_(), label() (+16 more)

### Community 69 - "time"
Cohesion: 0.21
Nodes (11): _append(), format_live(), format_report(), load(), mark(), report(), sample(), _slope_mv_per_h() (+3 more)

### Community 70 - "battery_log.py"
Cohesion: 0.12
Nodes (13): BatteryLog, _cable_time(), _dur(), format_report(), load(), report(), _steps(), write_external() (+5 more)

### Community 72 - "test_ha.py"
Cohesion: 0.16
Nodes (10): service_for(), make(), test_clean_entities_validates_caps_and_infers_kind(), test_poll_toggle_and_climate_debounce(), go(), test_polling_only_while_visible(), go(), test_printer_actions_press_the_button() (+2 more)

### Community 74 - "test_wifi_nets.py"
Cohesion: 0.15
Nodes (13): done(), bars_text(), cached_note(), saved_rows(), scan_rows(), signal_bars(), _daemon(), test_bars_thresholds() (+5 more)

### Community 75 - "AppDelegate"
Cohesion: 0.09
Nodes (11): AppDelegate, SettingsPane, aiLimits, general, homeAssistant, .icon, .id, .title (+3 more)

### Community 76 - "link_mgr.c"
Cohesion: 0.13
Nodes (27): ble_link_linked(), ble_link_start(), ble_link_state(), ble_link_stop(), first(), go(), link_mgr_can(), link_mgr_cmd() (+19 more)

### Community 78 - "Daemon"
Cohesion: 0.12
Nodes (8): Darwin, Daemon, .configURL, .logURL, .plistURL, .socketPath, SimpleError, .errorDescription

### Community 79 - "Issue #6 — Game Modu · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #6 — Game Modu · tasarım özeti, Kullanıcı geri bildirimi (Tur 2 sonrası), Puanlar (akış puanı · görev ortalaması, 1–5), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulgularından), Yönler, Öneri: v1 Üst kat

### Community 80 - "idle_refresh"
Cohesion: 0.11
Nodes (28): arc_glide(), bright_ramp(), bt_pct_str(), ctx_render(), ctx_value(), game_orbit(), game_relight(), game_tick_cb() (+20 more)

### Community 81 - "Msg"
Cohesion: 0.17
Nodes (12): Msg, SavedNet, .id, ScanAP, .bars, .id, WifiModel, .live (+4 more)

### Community 82 - "LoginItem"
Cohesion: 0.25
Nodes (6): LoginItem, .enabled, .statusText, GeneralPane, .agentText, .body

### Community 83 - "gen_style_fonts.py"
Cohesion: 0.23
Nodes (14): cmd_ha(), delete(), get(), _mac(), _read(), set(), _write(), read_old_hub_token() (+6 more)

### Community 84 - "Porting KnobOS features onto KnobPilot"
Cohesion: 0.20
Nodes (9): 1. KnobPilot architecture (what we build on), 2. Baseline build, 3. Feature gap table, 5. Risks, 6. Companion (Swift) -> Python host: what must move, 7. Open questions for the user, 8. Native menu bar + Settings app (macOS), Porting KnobOS features onto KnobPilot (+1 more)

### Community 85 - "proto.c"
Cohesion: 0.13
Nodes (14): dispatch_task(), log_vprintf(), proto_host_alive(), proto_link(), proto_link_name(), proto_push_line(), proto_send(), proto_usb_alive() (+6 more)

### Community 86 - "Msg"
Cohesion: 0.26
Nodes (6): AILimitsPane, .body, HomeAssistantPane, .body, MsgText, .body

### Community 87 - "StatusModel"
Cohesion: 0.21
Nodes (4): StatusModel, .axLine, .haLine, .linkLine

### Community 88 - "linktest.c"
Cohesion: 0.07
Nodes (4): ble_link_stop(), main(), step(), wifi_link_set_order()

### Community 89 - "parse_sonora_queue"
Cohesion: 0.40
Nodes (3): parse_sonora_queue(), queue(), test_sonora_queue_parse()

### Community 90 - "parse_pactl_sinks"
Cohesion: 0.33
Nodes (4): audio_outputs(), parse_pactl_sinks(), sink_label(), test_pactl_sinks()

### Community 91 - "xSemaphoreTake"
Cohesion: 0.15
Nodes (19): ble_link_on(), link_mgr_pause(), auth_name(), conn_task(), connect_best(), ensure_sync(), scan_cold(), scan_job() (+11 more)

### Community 92 - "KnobPilot playbook"
Cohesion: 0.25
Nodes (7): arastirma, arayuz, cihaz, genel, hata, KnobPilot playbook, ozellik

### Community 94 - "run_with_daemon"
Cohesion: 0.15
Nodes (9): _launchctl(), run_with_daemon(), glyph(), init(), menuNeedsUpdate_(), openSettings_(), quit_(), restart_() (+1 more)

### Community 96 - "KnobPilot @VERSION@"
Cohesion: 0.33
Nodes (5): Flash the firmware, Install (macOS 14+, Apple Silicon or Intel), KnobPilot @VERSION@, Known limits / untested, What's new

### Community 99 - "manifest.json"
Cohesion: 0.12
Nodes (15): author, barWidget, allowMultiple, category, defaultSection, description, displayName, description (+7 more)

### Community 101 - "base64.h"
Cohesion: 0.67
Nodes (3): b64v_(), mbedtls_base64_decode(), mbedtls_base64_encode()

### Community 102 - "Issue #29 — Uykudan kalkma · tasarım özeti"
Cohesion: 0.33
Nodes (5): Hızlandırma (tasarımdan bağımsız, her yönde aynı), Issue #29 — Uykudan kalkma · tasarım özeti, Notlar, Puanlar (tek tur, kör inceleyici: claude), Uygulamada yapılacak cila (inceleme bulguları; ekranlara henüz işlenmedi)

### Community 110 - "asyncio"
Cohesion: 0.22
Nodes (4): _daemon(), _Device, test_pages_cmd_needs_a_knob(), test_pages_cmd_sends_off_and_returns_list()

### Community 112 - "Client"
Cohesion: 0.31
Nodes (3): Client, HAError, test_offline_marks_rows_unavailable_and_unconfigured_is_empty()

### Community 113 - "._poll_blocking"
Cohesion: 0.22
Nodes (4): printer_template(), states_template(), test_printer_template_uses_label_and_extra_ids(), test_template_embeds_ids_as_json_list()

### Community 114 - "ble_link.c"
Cohesion: 0.14
Nodes (13): adv_start(), auth_timeout(), ble_link_kick(), ble_link_power(), ble_link_send(), chr_access(), gap_event(), handle_line() (+5 more)

### Community 115 - "4. Porting plan"
Cohesion: 0.22
Nodes (5): 4. Porting plan, Phase 1: Tally + Jog Dial (about 4-6 days), Phase 2: HA Home + Printer (about 6-9 days), Phase 3: AI limits multi-account + gauges (about 6-8 days), Phase 4: The rest (about 4-7 days, each item independent)

### Community 116 - "ha.py"
Cohesion: 0.16
Nodes (12): build_item(), build_items(), clean_entities(), climate_target(), clip(), _fmt_t(), kind_of(), _num() (+4 more)

### Community 117 - "gen_style_fonts.py"
Cohesion: 0.16
Nodes (6): check(), context_window(), main(), tidy(), ttf(), draw()

### Community 118 - "store.c"
Cohesion: 0.16
Nodes (9): hex(), nib(), store_load(), store_open(), store_save(), store_sd_ok(), store_seal(), sd_load() (+1 more)

### Community 119 - "update_config"
Cohesion: 0.16
Nodes (11): ha_form_values(), login_item_enabled(), read_user_config(), set_login_item(), update_config(), buildAI(), buildHA(), hubSave_() (+3 more)

### Community 120 - "sessions_set"
Cohesion: 0.38
Nodes (13): Rules, aud_render(), bt_draw(), focus_mark(), kit_inner(), kit_row(), kit_sub(), queue_set() (+5 more)

### Community 122 - "Settings.swift"
Cohesion: 0.17
Nodes (7): AppKit, Foundation, SystemPane, accessibility, fullDisk, ServiceManagement, SwiftUI

### Community 123 - "test_link_order.py"
Cohesion: 0.26
Nodes (10): linktest(), radios(), run(), test_auto_wifi_first_then_alternates(), test_ble_order_starts_on_bluetooth(), test_host_order_applies_when_not_linked(), test_linked_radio_stays(), test_only_what_is_possible() (+2 more)

### Community 125 - "game_render"
Cohesion: 0.31
Nodes (10): color_dist(), game_badge_render(), game_div_color(), game_preview(), game_render(), game_render_media(), game_render_volume(), game_retint() (+2 more)

### Community 126 - "printer_message"
Cohesion: 0.24
Nodes (8): _hm(), parse_printer(), printer_message(), _state_num(), _temp(), test_printer_message_from_bambu_template_result(), test_printer_not_found_and_offline(), test_printer_paused_offers_resume_and_idle_offers_nothing()

### Community 129 - "now_playing"
Cohesion: 0.50
Nodes (5): now_playing(), parse_players(), pick_player(), _rank(), test_player_pick_prefers_music_over_browser()

## Knowledge Gaps
- **31 isolated node(s):** `knobpilot`, `.linkLine`, `.haLine`, `.axLine`, `PackageDescription` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 889 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **47 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Daemon` connect `Daemon` to `.send`, `cli.py`, `test_wifi_nets.py`, `Device`, `._profile_sync`, `4. Porting plan`, `sessions.py`, `._on_device_msg`, `idle_refresh`, `._battery_loop`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Daemon` (e.g. with `Device` and `_daemon()`) actually correct?**
  _`Daemon` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `knobpilot`, `.linkLine`, `.haLine` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `issue-9/tools/gen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07587719298245614 - nodes in this community are weakly interconnected._
- **Why does `ui_init()` connect `lv_obj_t` to `sim_main.c`, `Issue #29 — Uykudan kalkma · tasarım özeti`, `ui.c`, `ui_on_host_msg`, `app_main`?**
  _High betweenness centrality (0.022) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ui_on_host_msg()` (e.g. with `on_host_msg()` and `proto_sendf()`) actually correct?**
  _`ui_on_host_msg()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `device.py` be split into smaller, more focused modules?**
  _Cohesion score 0.06707317073170732 - nodes in this community are weakly interconnected._