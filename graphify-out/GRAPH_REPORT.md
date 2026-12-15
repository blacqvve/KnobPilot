# Graph Report - KnobPilot  (2026-12-15)

## Corpus Check
- 258 files · ~312,046 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 63 file(s) not represented in the graph (top: .woff2 24, .jsonl 14, (none) 10)

## Summary
- 2718 nodes · 6187 edges · 145 communities (96 shown, 49 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 382 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `e56aebf4`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- issue-9/tools/gen.py
- subprocess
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
- ._on_device_msg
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
- _wifi
- Issue #29 — Uykudan kalkma · görev listesi
- Issue #15 — Apple Watch arayüzü · özet
- Issue #9 — Farklı tasarımlar · tasarım özeti
- run.sh script
- test_jog.py
- daemon.py
- HAPort
- test_settings_logic.py
- adaylar.md
- os
- menubar.py
- make
- time
- battery_log.py
- pil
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
- deps.py
- Porting KnobOS features onto KnobPilot
- ui_on_knob
- Msg
- StatusModel
- linktest.c
- on_game
- settings_logic.py
- test_usage_and_fps.py
- KnobPilot playbook
- printer_message
- run_with_daemon
- kp_icon.h
- KnobPilot @VERSION@
- Injector
- setup-mangohud.sh
- manifest.json
- NotificationReader
- login_item_enabled
- Issue #29 — Uykudan kalkma · tasarım özeti
- time
- build.sh
- Package.swift
- release.sh
- ._battery_loop
- parse_pactl_sinks
- Client
- ._poll_blocking
- ble_link.c
- ha.py
- ._sessions_loop
- store.c
- update_config
- parse_sonora_queue
- Settings.swift
- test_link_order.py
- wifi_link_cmd

## God Nodes (most connected - your core abstractions)
1. `Daemon` - 51 edges
2. `ui_on_host_msg()` - 44 edges
3. `make()` - 42 edges
4. `at()` - 41 edges
5. `label()` - 36 edges
6. `Device` - 33 edges
7. `flex()` - 29 edges
8. `lab()` - 27 edges
9. `svg()` - 26 edges
10. `ui_init()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `Host → knob` --references--> `semantic()`  [INFERRED]
  docs/PROTOCOL.md → host/knobpilot/theme.py
- `Rules` --references--> `kit_bar()`  [INFERRED]
  docs/ADDING-A-PAGE.md → firmware/main/ui.c
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `ui_init()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/ui.c
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `server_task()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/wifi_link.c
- `1. KnobPilot architecture (what we build on)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py

## Import Cycles
- None detected.

## Communities (145 total, 49 thin omitted)

### Community 0 - "issue-9/tools/gen.py"
Cohesion: 0.08
Nodes (88): arc(), arc_path(), arrow(), ask_body(), at(), build(), cell(), cssvars() (+80 more)

### Community 1 - "subprocess"
Cohesion: 0.13
Nodes (14): check(), delete(), get(), _mac(), _read(), set(), _write(), read_old_hub_token() (+6 more)

### Community 2 - "on_theme"
Cohesion: 0.12
Nodes (32): auto_desc(), builtin_find(), color_u32(), current_desc(), entry_name(), fade_mid_cb(), game_strip(), on_theme() (+24 more)

### Community 3 - "sim_main.c"
Cohesion: 0.05
Nodes (11): battery_state(), display_set_backlight_cap(), flush_cb(), haptic_play(), link_mgr_can(), link_mgr_prefer(), link_mgr_radio(), proto_send() (+3 more)

### Community 4 - "resources"
Cohesion: 0.05
Nodes (41): confirm, danger, effects, estimate, group, id, name, params (+33 more)

### Community 5 - "resources"
Cohesion: 0.05
Nodes (39): abort_warning, confirm, cwd, danger, effects, estimate, group, holds (+31 more)

### Community 6 - "macos.py"
Cohesion: 0.07
Nodes (22): fetch(), _music_art(), _spotify_art(), to_rgb565(), _url_art(), LazyFinder, _applescript_now_playing(), audio_outputs() (+14 more)

### Community 8 - "cli.py"
Cohesion: 0.09
Nodes (35): _bat_text(), build_launcher_app(), cmd_battery(), cmd_deps(), cmd_flash(), cmd_ha(), cmd_hook(), cmd_install_hooks() (+27 more)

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
Cohesion: 0.14
Nodes (11): battery_devices(), parse_bluetoothctl_info(), parse_headsetcontrol(), parse_upower(), parse_accps(), test_bluetoothctl_battery(), test_headsetcontrol_battery(), test_headsetcontrol_charging_keeps_last_level() (+3 more)

### Community 17 - "lv_event_t"
Cohesion: 0.11
Nodes (28): aud_tap_cb(), btn_event_cb(), game_badge_cb(), game_drop(), game_media_cb(), game_queue_cb(), game_swipe_cb(), go_page() (+20 more)

### Community 19 - "display.c"
Cohesion: 0.08
Nodes (16): backlight_init(), cpu_boost_cb(), display_backlight_on(), display_init(), display_set_backlight_cap(), display_set_brightness(), flush_cb(), flush_guard_cb() (+8 more)

### Community 20 - "Omarchy test checklist"
Cohesion: 0.17
Nodes (11): 1. Install, 2. Theme, 3. Home page (playerctl / wpctl), 4. System page, 5. Inbox (D-Bus notifications), 6. Claude page, 7. Recovery, Home PC (Omarchy) setup state (2026-12-05) (+3 more)

### Community 22 - "linux.py"
Cohesion: 0.15
Nodes (19): focus_pid(), get_volume(), hypr_clients(), media_key(), now_playing(), _osd(), parse_players(), parse_wpctl_volume() (+11 more)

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
Cohesion: 0.05
Nodes (26): battery_init(), battery_mv(), battery_on_cable(), battery_pct_from_mv(), battery_poll(), battery_state(), pct_store(), display_panel_sleep() (+18 more)

### Community 28 - "Daemon"
Cohesion: 0.11
Nodes (3): cmd_run(), Daemon, go()

### Community 29 - "gen.py"
Cohesion: 0.07
Nodes (61): actions(), arc(), arc_path(), badge(), box(), btn(), card(), cell() (+53 more)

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

### Community 37 - "firmware/main/main.c"
Cohesion: 0.07
Nodes (23): app_main(), deep_sleep(), on_knob(), power_task(), report_last_panic(), dispatch_task(), log_vprintf(), proto_host_alive() (+15 more)

### Community 38 - "BleConn"
Cohesion: 0.06
Nodes (7): BleConn, BleLink, is_knob(), knob_id_from_name(), BeaconListener, test_name_and_service_filter(), test_second_knob_in_range_does_not_take_over()

### Community 39 - "ui.c"
Cohesion: 0.05
Nodes (53): anim_run(), art_fade_in(), art_xfade_done(), ask_remove(), aud_close(), aud_swipe_cb(), aud_timer_cb(), backlight_on_cb() (+45 more)

### Community 40 - "wifi_link.c"
Cohesion: 0.05
Nodes (68): ble_link_on(), ble_link_power(), ble_link_start(), ble_link_stop(), handle_line(), rx_task(), link_mgr_pause(), link_mgr_start() (+60 more)

### Community 43 - "issue-7/tools/gen_r1.py"
Cohesion: 0.09
Nodes (51): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+43 more)

### Community 44 - "lv_obj_t"
Cohesion: 0.09
Nodes (48): bt_color(), bt_icon(), bt_idle_fill(), build_audio(), build_bright_chip(), build_bt(), build_chrome(), build_claude() (+40 more)

### Community 45 - "Device"
Cohesion: 0.08
Nodes (15): Device, read(), read(), read(), fake_knob(), run(), make_device(), test_cable_wins() (+7 more)

### Community 47 - "Issue #7 — Temalar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var (tasarımın üstüne kurulduğu şey), Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #7 — Temalar · görev listesi, Ortak sahte durum, Tur 1 ölçümü (kayıt), Tur 2 ölçümü (kayıt; v1 T2'de Home'dan giriş sayılmamıştı, doğrusu 4) (+1 more)

### Community 48 - "Issue #7 — Temalar · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #7 — Temalar · tasarım özeti, Puanlar (akış puanı · görev ortalaması, 1–5), Tur 3'te v1'de değişenler (Tur 2 bulgularından), Uygulama notları, Uygulamada yapılacak cila (Tur 3 bulgularından), Yönler, Öneri: v1 Kartela

### Community 49 - "ui_on_host_msg"
Cohesion: 0.14
Nodes (34): Host → knob, art_begin(), art_chunk(), art_end(), ask_find(), aud_set(), bt_render(), bt_set() (+26 more)

### Community 50 - "Issue #15 — Apple Watch arayüzü · görev listesi"
Cohesion: 0.22
Nodes (8): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #15 — Apple Watch arayüzü · görev listesi, Ortak sahte durum, Tur 2 (kullanıcı geri bildirimi: Apple Watch'un uygulama menüsüne sadık olsun, 7 çizim stilinin hepsiyle uyumlu olsun), Ölçülmüş tık sayısı (Home'dan; menüyü açan hareket dahil)

### Community 51 - "sessions.py"
Cohesion: 0.16
Nodes (10): context_percent(), focus(), _host_app(), _hypr_window(), _is_agy(), _is_agy_name(), _is_claude(), _osascript() (+2 more)

### Community 52 - "autosetup.py"
Cohesion: 0.16
Nodes (15): apply_profile(), build_profile(), decide(), _diff(), known_networks(), _load_state(), _mac_wifi_iface(), mark_synced() (+7 more)

### Community 53 - "Issue #9 — Farklı tasarımlar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #9 — Farklı tasarımlar · görev listesi, Ortak sahte durum, Stil seçimi (bütün yönlerde aynı mekanizma), Tur 1 ölçümü (kayıt; sayım Home'dan başlar) (+1 more)

### Community 54 - "KnobPilot wire protocol"
Cohesion: 0.06
Nodes (31): Adding a page, Steps, The page kit (`kp_*`), The table entry (`page_def_t`), Battery: where it goes (#20, #22), Behaviour on the battery, Measuring, Not done (+23 more)

### Community 55 - "_wifi"
Cohesion: 0.17
Nodes (15): bg(), run(), haTest_(), hubTest_(), _link(), done(), work(), linkOrder_() (+7 more)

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
Cohesion: 0.14
Nodes (11): handle(), plan(), FakeDaemon, FakeInj, test_handle_injects_when_trusted(), test_linux_injector_emits_wheel_and_ctrl_keypad(), test_scroll_clockwise_goes_down_and_uses_the_multiplier(), test_untrusted_drops_input_and_logs_once() (+3 more)

### Community 61 - "daemon.py"
Cohesion: 0.09
Nodes (11): _desktop_alert(), ago(), SessionTracker, clean_nets(), load(), save(), _daemon(), _Device (+3 more)

### Community 63 - "test_settings_logic.py"
Cohesion: 0.15
Nodes (4): Resp, test_http_get_ok_and_errors(), opener(), test_settings_request()

### Community 65 - "os"
Cohesion: 0.06
Nodes (18): app_of(), macos_bluetooth_ok(), pair_message(), handshake(), host_answer(), knob_ok(), load_key(), mac() (+10 more)

### Community 66 - "menubar.py"
Cohesion: 0.11
Nodes (14): Injector, status(), trusted(), ax_line(), build_model(), enabled(), ha_line(), link_line() (+6 more)

### Community 67 - "make"
Cohesion: 0.14
Nodes (11): make(), buildWifi(), field(), haRemove_(), hubImport_(), hubRemove_(), label(), note() (+3 more)

### Community 69 - "time"
Cohesion: 0.18
Nodes (13): cmd_power(), _time_now(), _append(), format_live(), format_report(), load(), mark(), report() (+5 more)

### Community 70 - "battery_log.py"
Cohesion: 0.12
Nodes (13): BatteryLog, _cable_time(), _dur(), format_report(), load(), report(), _steps(), write_external() (+5 more)

### Community 72 - "test_ha.py"
Cohesion: 0.12
Nodes (11): service_for(), FakeClient, make(), test_climate_target_steps_and_clamps(), test_poll_toggle_and_climate_debounce(), go(), test_polling_only_while_visible(), go() (+3 more)

### Community 74 - "test_wifi_nets.py"
Cohesion: 0.12
Nodes (15): done(), bars_text(), cached_note(), link_note(), saved_rows(), scan_rows(), signal_bars(), test_link_note_lines() (+7 more)

### Community 75 - "AppDelegate"
Cohesion: 0.09
Nodes (11): AppDelegate, SettingsPane, aiLimits, general, homeAssistant, .icon, .id, .title (+3 more)

### Community 76 - "link_mgr.c"
Cohesion: 0.19
Nodes (20): ble_link_linked(), ble_link_state(), first(), go(), link_mgr_can(), link_mgr_cmd(), link_mgr_poke(), link_mgr_prefer() (+12 more)

### Community 77 - "DbusNotificationReader"
Cohesion: 0.17
Nodes (4): DbusNotificationReader, match_app(), parse_notify(), test_notify_parse()

### Community 78 - "Daemon"
Cohesion: 0.12
Nodes (8): Darwin, Daemon, .configURL, .logURL, .plistURL, .socketPath, SimpleError, .errorDescription

### Community 79 - "Issue #6 — Game Modu · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #6 — Game Modu · tasarım özeti, Kullanıcı geri bildirimi (Tur 2 sonrası), Puanlar (akış puanı · görev ortalaması, 1–5), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulgularından), Yönler, Öneri: v1 Üst kat

### Community 80 - "idle_refresh"
Cohesion: 0.18
Nodes (23): Rules, arc_glide(), aud_render(), bt_draw(), bt_pct_str(), ctx_render(), ctx_value(), focus_mark() (+15 more)

### Community 81 - "Msg"
Cohesion: 0.17
Nodes (12): Msg, SavedNet, .id, ScanAP, .bars, .id, WifiModel, .live (+4 more)

### Community 82 - "LoginItem"
Cohesion: 0.25
Nodes (6): LoginItem, .enabled, .statusText, GeneralPane, .agentText, .body

### Community 83 - "deps.py"
Cohesion: 0.23
Nodes (10): ensure_media_control(), _find(), find_brew(), find_media_control(), install_commands(), test_ensure_already_installed(), test_ensure_no_brew(), test_ensure_runs_commands_and_stops_on_failure() (+2 more)

### Community 84 - "Porting KnobOS features onto KnobPilot"
Cohesion: 0.14
Nodes (14): 1. KnobPilot architecture (what we build on), 2. Baseline build, 3. Feature gap table, 4. Porting plan, 5. Risks, 6. Companion (Swift) -> Python host: what must move, 7. Open questions for the user, 8. Native menu bar + Settings app (macOS) (+6 more)

### Community 85 - "ui_on_knob"
Cohesion: 0.22
Nodes (11): aud_can_pull(), aud_open(), aud_open_now(), aud_pull_cb(), aud_touch(), choice_pos(), home_render_volume(), knob_volume() (+3 more)

### Community 86 - "Msg"
Cohesion: 0.26
Nodes (6): AILimitsPane, .body, HomeAssistantPane, .body, MsgText, .body

### Community 87 - "StatusModel"
Cohesion: 0.21
Nodes (4): StatusModel, .axLine, .haLine, .linkLine

### Community 89 - "on_game"
Cohesion: 0.23
Nodes (14): color_dist(), game_badge_render(), game_card_set(), game_chrome(), game_div_color(), game_end(), game_preview(), game_render() (+6 more)

### Community 90 - "settings_logic.py"
Cohesion: 0.27
Nodes (10): full_disk_access_hint(), ha_test_url(), http_get(), hub_test_url(), normalize_url(), _summary(), test_ha(), test_hub() (+2 more)

### Community 91 - "test_usage_and_fps.py"
Cohesion: 0.21
Nodes (8): _agy_file_reset(), agy_usage(), _span(), _agy_log(), test_agy_quota_reached_then_reset(), test_agy_without_quota_error_reports_nothing(), test_mangohud_sample_live_and_stale(), test_ring_track_is_not_the_selection_colour()

### Community 92 - "KnobPilot playbook"
Cohesion: 0.25
Nodes (7): arastirma, arayuz, cihaz, genel, hata, KnobPilot playbook, ozellik

### Community 93 - "printer_message"
Cohesion: 0.24
Nodes (8): _hm(), parse_printer(), printer_message(), _state_num(), _temp(), test_printer_message_from_bambu_template_result(), test_printer_not_found_and_offline(), test_printer_paused_offers_resume_and_idle_offers_nothing()

### Community 94 - "run_with_daemon"
Cohesion: 0.15
Nodes (9): _launchctl(), run_with_daemon(), glyph(), init(), menuNeedsUpdate_(), openSettings_(), quit_(), restart_() (+1 more)

### Community 95 - "kp_icon.h"
Cohesion: 0.27
Nodes (4): kp_icon_create(), kp_icon_draw(), kp_icon_font(), kp_icon_str()

### Community 96 - "KnobPilot @VERSION@"
Cohesion: 0.33
Nodes (5): Flash the firmware, Install (macOS 14+, Apple Silicon or Intel), KnobPilot @VERSION@, Known limits / untested, What's new

### Community 99 - "manifest.json"
Cohesion: 0.12
Nodes (15): author, barWidget, allowMultiple, category, defaultSection, description, displayName, description (+7 more)

### Community 101 - "login_item_enabled"
Cohesion: 0.33
Nodes (4): login_item_enabled(), set_login_item(), toggleLogin_(), test_login_item()

### Community 102 - "Issue #29 — Uykudan kalkma · tasarım özeti"
Cohesion: 0.33
Nodes (5): Hızlandırma (tasarımdan bağımsız, her yönde aynı), Issue #29 — Uykudan kalkma · tasarım özeti, Notlar, Puanlar (tek tur, kör inceleyici: claude), Uygulamada yapılacak cila (inceleme bulguları; ekranlara henüz işlenmedi)

### Community 103 - "time"
Cohesion: 0.13
Nodes (10): duration(), _newest_live(), _read_header_and_tail(), sample(), short_name(), Tracker, _rate(), Stats (+2 more)

### Community 111 - "parse_pactl_sinks"
Cohesion: 0.33
Nodes (4): audio_outputs(), parse_pactl_sinks(), sink_label(), test_pactl_sinks()

### Community 112 - "Client"
Cohesion: 0.31
Nodes (3): Client, HAError, test_offline_marks_rows_unavailable_and_unconfigured_is_empty()

### Community 113 - "._poll_blocking"
Cohesion: 0.22
Nodes (4): printer_template(), states_template(), test_printer_template_uses_label_and_extra_ids(), test_template_embeds_ids_as_json_list()

### Community 114 - "ble_link.c"
Cohesion: 0.13
Nodes (10): adv_start(), auth_timeout(), ble_link_kick(), ble_link_send(), chr_access(), gap_event(), notify(), on_sync() (+2 more)

### Community 116 - "ha.py"
Cohesion: 0.16
Nodes (12): build_item(), build_items(), clean_entities(), climate_target(), clip(), _fmt_t(), kind_of(), _num() (+4 more)

### Community 117 - "._sessions_loop"
Cohesion: 0.17
Nodes (4): claude_meta(), context_window(), read_status(), _scan_transcript()

### Community 118 - "store.c"
Cohesion: 0.14
Nodes (7): hex(), nib(), store_init(), store_open(), store_save(), store_seal(), sd_save()

### Community 119 - "update_config"
Cohesion: 0.18
Nodes (10): ha_form_values(), ha_save_values(), read_user_config(), update_config(), buildAI(), buildHA(), haSave_(), hubSave_() (+2 more)

### Community 120 - "parse_sonora_queue"
Cohesion: 0.40
Nodes (3): parse_sonora_queue(), queue(), test_sonora_queue_parse()

### Community 122 - "Settings.swift"
Cohesion: 0.17
Nodes (7): AppKit, Foundation, SystemPane, accessibility, fullDisk, ServiceManagement, SwiftUI

### Community 123 - "test_link_order.py"
Cohesion: 0.24
Nodes (11): linktest(), radios(), run(), test_auto_wifi_first_then_alternates(), test_ble_order_starts_on_bluetooth(), test_host_order_applies_when_not_linked(), test_linked_radio_stays(), test_only_what_is_possible() (+3 more)

### Community 135 - "wifi_link_cmd"
Cohesion: 0.21
Nodes (22): pct_load(), pct_store_task(), device_key(), on_pages(), pages_load(), pages_mask(), style_apply(), style_load() (+14 more)

## Knowledge Gaps
- **31 isolated node(s):** `PackageDescription`, `accessibility`, `fullDisk`, `ServiceManagement`, `PATH` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 908 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **49 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Device` connect `Device` to `os`, `Daemon`, `daemon.py`, `BleConn`?**
  _High betweenness centrality (0.042) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Daemon` (e.g. with `Device` and `_daemon()`) actually correct?**
  _`Daemon` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `accessibility`, `fullDisk` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `issue-9/tools/gen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07587719298245614 - nodes in this community are weakly interconnected._
- **Why does `Host → knob` connect `ui_on_host_msg` to `theme.py`, `KnobPilot wire protocol`?**
  _High betweenness centrality (0.025) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `ui_on_host_msg()` (e.g. with `on_host_msg()` and `lvgl_port_lock()`) actually correct?**
  _`ui_on_host_msg()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `subprocess` be split into smaller, more focused modules?**
  _Cohesion score 0.1330049261083744 - nodes in this community are weakly interconnected._