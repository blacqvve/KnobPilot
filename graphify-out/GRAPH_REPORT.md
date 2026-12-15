# Graph Report - KnobPilot  (2026-12-15)

## Corpus Check
- 241 files · ~300,867 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 61 file(s) not represented in the graph (top: .woff2 24, .jsonl 14, (none) 8)

## Summary
- 2467 nodes · 5622 edges · 129 communities (89 shown, 40 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 262 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `5ec5edec`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- issue-9/tools/gen.py
- login_item_enabled
- on_theme
- wifi_link_cmd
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
- link.py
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
- battery.c
- issue-7/tools/gen_r2.py
- _hypr_window
- dependencies
- project.yaml
- knobpilot
- firmware/main/main.c
- save
- ui.c
- wifi_link.c
- ui-fit-snap.sh
- issue-7/tools/gen_r1.py
- lv_obj_t
- issue-29/gen.py
- sim_main.c
- Issue #7 — Temalar · görev listesi
- Issue #7 — Temalar · tasarım özeti
- power_task
- Issue #15 — Apple Watch arayüzü · görev listesi
- sessions.py
- autosetup.py
- Issue #9 — Farklı tasarımlar · görev listesi
- KnobPilot wire protocol
- Device
- Issue #29 — Uykudan kalkma · görev listesi
- Issue #15 — Apple Watch arayüzü · özet
- Issue #9 — Farklı tasarımlar · tasarım özeti
- run.sh script
- test_jog.py
- idle_refresh
- HAPort
- settings_logic.py
- adaylar.md
- on_game
- make
- time
- battery_log.py
- gen_runcat.py
- test_ha.py
- sim/README.md
- daemon.py
- AppDelegate
- test_settings_logic.py
- DbusNotificationReader
- Daemon
- Issue #6 — Game Modu · tasarım özeti
- anim_run
- Msg
- LoginItem
- gen_style_fonts.py
- Porting KnobOS features onto KnobPilot
- proto.c
- Msg
- StatusModel
- Injector
- parse_sonora_queue
- parse_pactl_sinks
- kp_icon.h
- KnobPilot playbook
- run_with_daemon
- ._battery_loop
- KnobPilot @VERSION@
- Injector
- setup-mangohud.sh
- manifest.json
- FakeClient
- ui_on_knob
- Issue #29 — Uykudan kalkma · tasarım özeti
- build.sh
- Package.swift
- release.sh
- asyncio
- ._profile_sync
- Client
- ._poll_blocking
- Resp
- ha.py
- update_config
- clean_entities
- .apply_config
- SystemPane

## God Nodes (most connected - your core abstractions)
1. `Daemon` - 50 edges
2. `ui_on_host_msg()` - 44 edges
3. `at()` - 41 edges
4. `make()` - 38 edges
5. `label()` - 36 edges
6. `flex()` - 29 edges
7. `Device` - 28 edges
8. `lab()` - 27 edges
9. `svg()` - 26 edges
10. `ui_init()` - 25 edges

## Surprising Connections (you probably didn't know these)
- `1. KnobPilot architecture (what we build on)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `6. Companion (Swift) -> Python host: what must move` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `Phase 3: AI limits multi-account + gauges (about 6-8 days)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `Rules` --references--> `kit_bar()`  [INFERRED]
  docs/ADDING-A-PAGE.md → firmware/main/ui.c
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `ui_init()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/ui.c

## Import Cycles
- None detected.

## Communities (129 total, 40 thin omitted)

### Community 0 - "issue-9/tools/gen.py"
Cohesion: 0.08
Nodes (88): arc(), arc_path(), arrow(), ask_body(), at(), build(), cell(), cssvars() (+80 more)

### Community 1 - "login_item_enabled"
Cohesion: 0.15
Nodes (5): parse_record(), login_item_enabled(), set_login_item(), toggleLogin_(), test_login_item()

### Community 2 - "on_theme"
Cohesion: 0.12
Nodes (32): auto_desc(), builtin_find(), color_u32(), current_desc(), entry_name(), fade_mid_cb(), game_strip(), on_theme() (+24 more)

### Community 3 - "wifi_link_cmd"
Cohesion: 0.21
Nodes (22): pct_store_task(), on_pages(), pages_load(), pages_mask(), palette_load(), style_apply(), style_load(), theme_store_save() (+14 more)

### Community 4 - "resources"
Cohesion: 0.05
Nodes (41): confirm, danger, effects, estimate, group, id, name, params (+33 more)

### Community 5 - "resources"
Cohesion: 0.05
Nodes (39): abort_warning, confirm, cwd, danger, effects, estimate, group, holds (+31 more)

### Community 6 - "macos.py"
Cohesion: 0.06
Nodes (32): fetch(), _music_art(), _spotify_art(), to_rgb565(), _url_art(), ensure_media_control(), _find(), find_brew() (+24 more)

### Community 8 - "cli.py"
Cohesion: 0.09
Nodes (34): _bat_text(), build_launcher_app(), cmd_battery(), cmd_deps(), cmd_flash(), cmd_ha(), cmd_hook(), cmd_install_hooks() (+26 more)

### Community 9 - "gen_r1.py"
Cohesion: 0.15
Nodes (29): arc_path(), bezel_bottom(), bezel_full(), btn(), bubble(), card(), cell(), dots() (+21 more)

### Community 10 - "theme.py"
Cohesion: 0.08
Nodes (29): builtin(), contrast(), lin(), rel(), current(), _derive(), from_alacritty(), from_colors_toml() (+21 more)

### Community 11 - "issue-15/gen.py"
Cohesion: 0.06
Nodes (60): ax_px(), badge2(), bub(), close_btn(), durum_page(), dyn(), fam(), fisheye() (+52 more)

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
Nodes (13): battery_devices(), parse_bluetoothctl_info(), parse_headsetcontrol(), parse_upower(), parse_wpctl_volume(), parse_accps(), test_bluetoothctl_battery(), test_headsetcontrol_battery() (+5 more)

### Community 17 - "link.py"
Cohesion: 0.12
Nodes (18): handshake(), host_answer(), knob_ok(), load_key(), mac(), read_line(), signature(), fake_knob() (+10 more)

### Community 19 - "display.c"
Cohesion: 0.11
Nodes (10): backlight_init(), cpu_boost_cb(), display_backlight_on(), display_init(), display_set_backlight_cap(), display_set_brightness(), flush_cb(), flush_wait_cb() (+2 more)

### Community 20 - "Omarchy test checklist"
Cohesion: 0.17
Nodes (11): 1. Install, 2. Theme, 3. Home page (playerctl / wpctl), 4. System page, 5. Inbox (D-Bus notifications), 6. Claude page, 7. Recovery, Home PC (Omarchy) setup state (2026-12-05) (+3 more)

### Community 22 - "linux.py"
Cohesion: 0.18
Nodes (15): get_volume(), media_key(), now_playing(), _osd(), parse_players(), pick_player(), play_queue_item(), _rank() (+7 more)

### Community 23 - "boot_anim.c"
Cohesion: 0.16
Nodes (26): boot_anim_start(), cl(), cyber_build(), cyber_frame(), d20_build(), d20_frame(), dash_build(), dash_frame() (+18 more)

### Community 24 - "resources"
Cohesion: 0.15
Nodes (12): resources, cwd, desc, estimate, group, id, kind, name (+4 more)

### Community 25 - "gen_r2.py"
Cohesion: 0.14
Nodes (29): arc_path(), badge(), bezel_game_bottom(), bezel_game_full(), btn(), card(), cell(), dots() (+21 more)

### Community 26 - "battery.c"
Cohesion: 0.09
Nodes (14): display_panel_sleep(), haptic_effect(), haptic_init(), haptic_play(), haptic_task(), play_seq(), rd(), wr() (+6 more)

### Community 29 - "gen.py"
Cohesion: 0.07
Nodes (61): actions(), arc(), arc_path(), badge(), box(), btn(), card(), cell() (+53 more)

### Community 30 - "battery.c"
Cohesion: 0.19
Nodes (8): battery_init(), battery_mv(), battery_on_cable(), battery_pct_from_mv(), battery_poll(), battery_state(), pct_load(), pct_store()

### Community 31 - "issue-7/tools/gen_r2.py"
Cohesion: 0.08
Nodes (55): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+47 more)

### Community 32 - "_hypr_window"
Cohesion: 0.06
Nodes (35): 10. Açık Kararlar ve Pi / Araç Üstü Doğrulama Listesi, 1. Yönetici Özeti, 2. Sistem Mimarisi ve Veri Akışı, 3.1 KnobPilot Donanım Yetenekleri ve Kısıtları, 3.2 Kritik Araç İçi Donanım Riskleri ve Önlemleri, 3.3 Fiziksel Montaj Konumları, 3. Donanım Analizi, Fiziksel Kısıtlar ve Araç İçi Güvenlik, 4.1 Taşıma Katmanları Karşılaştırması (+27 more)

### Community 33 - "dependencies"
Cohesion: 0.33
Nodes (5): dependencies, espressif/esp_lcd_st77916, espressif/esp_lvgl_port, idf, lvgl/lvgl

### Community 34 - "project.yaml"
Cohesion: 0.40
Nodes (4): desc, name, project, root

### Community 37 - "firmware/main/main.c"
Cohesion: 0.06
Nodes (13): flush_guard_cb(), app_main(), deep_sleep(), on_host_msg(), on_knob(), report_last_panic(), proto_init(), pwr_init() (+5 more)

### Community 38 - "save"
Cohesion: 0.28
Nodes (5): _desktop_alert(), clean_nets(), load(), save(), test_cache_roundtrip_drops_extras()

### Community 39 - "ui.c"
Cohesion: 0.05
Nodes (53): art_xfade_done(), aud_can_pull(), aud_close(), aud_open(), aud_open_now(), aud_pull_cb(), aud_swipe_cb(), aud_tap_cb() (+45 more)

### Community 40 - "wifi_link.c"
Cohesion: 0.08
Nodes (36): apply_ps(), auth_name(), authenticate(), beacon(), beacon_wanted(), client_task(), conn_task(), connect_best() (+28 more)

### Community 43 - "issue-7/tools/gen_r1.py"
Cohesion: 0.09
Nodes (51): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+43 more)

### Community 44 - "lv_obj_t"
Cohesion: 0.10
Nodes (47): bt_color(), bt_icon(), bt_idle_fill(), build_audio(), build_bright_chip(), build_bt(), build_chrome(), build_claude() (+39 more)

### Community 45 - "issue-29/gen.py"
Cohesion: 0.27
Nodes (8): arc(), bridge(), home(), icon(), pt(), ring(), svg(), T()

### Community 46 - "sim_main.c"
Cohesion: 0.06
Nodes (7): battery_state(), flush_cb(), haptic_play(), proto_send(), run(), snap(), touch_read_cb()

### Community 47 - "Issue #7 — Temalar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var (tasarımın üstüne kurulduğu şey), Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #7 — Temalar · görev listesi, Ortak sahte durum, Tur 1 ölçümü (kayıt), Tur 2 ölçümü (kayıt; v1 T2'de Home'dan giriş sayılmamıştı, doğrusu 4) (+1 more)

### Community 48 - "Issue #7 — Temalar · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #7 — Temalar · tasarım özeti, Puanlar (akış puanı · görev ortalaması, 1–5), Tur 3'te v1'de değişenler (Tur 2 bulgularından), Uygulama notları, Uygulamada yapılacak cila (Tur 3 bulgularından), Yönler, Öneri: v1 Kartela

### Community 49 - "power_task"
Cohesion: 0.17
Nodes (36): Rules, Host → knob, art_begin(), art_chunk(), art_end(), art_fade_in(), ask_find(), aud_render() (+28 more)

### Community 50 - "Issue #15 — Apple Watch arayüzü · görev listesi"
Cohesion: 0.22
Nodes (8): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #15 — Apple Watch arayüzü · görev listesi, Ortak sahte durum, Tur 2 (kullanıcı geri bildirimi: Apple Watch'un uygulama menüsüne sadık olsun, 7 çizim stilinin hepsiyle uyumlu olsun), Ölçülmüş tık sayısı (Home'dan; menüyü açan hareket dahil)

### Community 51 - "sessions.py"
Cohesion: 0.09
Nodes (20): focus_pid(), hypr_clients(), ago(), claude_meta(), context_percent(), context_window(), focus(), _host_app() (+12 more)

### Community 52 - "autosetup.py"
Cohesion: 0.18
Nodes (14): apply_profile(), build_profile(), decide(), _diff(), known_networks(), _load_state(), _mac_wifi_iface(), mark_synced() (+6 more)

### Community 53 - "Issue #9 — Farklı tasarımlar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #9 — Farklı tasarımlar · görev listesi, Ortak sahte durum, Stil seçimi (bütün yönlerde aynı mekanizma), Tur 1 ölçümü (kayıt; sayım Home'dan başlar) (+1 more)

### Community 54 - "KnobPilot wire protocol"
Cohesion: 0.06
Nodes (30): Adding a page, Steps, The page kit (`kp_*`), The table entry (`page_def_t`), Battery: where it goes (#20, #22), Behaviour on the battery, Measuring, Not done (+22 more)

### Community 55 - "Device"
Cohesion: 0.08
Nodes (4): Device, read(), read(), BeaconListener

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

### Community 61 - "idle_refresh"
Cohesion: 0.07
Nodes (17): duration(), _newest_live(), _read_header_and_tail(), sample(), short_name(), Tracker, _agy_file_reset(), agy_usage() (+9 more)

### Community 63 - "settings_logic.py"
Cohesion: 0.27
Nodes (10): full_disk_access_hint(), ha_test_url(), http_get(), hub_test_url(), normalize_url(), _summary(), test_ha(), test_hub() (+2 more)

### Community 66 - "on_game"
Cohesion: 0.19
Nodes (19): bright_ramp(), color_dist(), game_badge_render(), game_card_set(), game_chrome(), game_div_color(), game_end(), game_open() (+11 more)

### Community 67 - "make"
Cohesion: 0.10
Nodes (22): make(), bg(), run(), buildWifi(), field(), haRemove_(), haTest_(), hubRemove_() (+14 more)

### Community 69 - "time"
Cohesion: 0.16
Nodes (14): write_external(), cmd_power(), _time_now(), _append(), format_live(), format_report(), load(), mark() (+6 more)

### Community 70 - "battery_log.py"
Cohesion: 0.12
Nodes (12): BatteryLog, _cable_time(), _dur(), format_report(), load(), report(), _steps(), _k() (+4 more)

### Community 72 - "test_ha.py"
Cohesion: 0.13
Nodes (13): parse_printer(), service_for(), make(), test_poll_toggle_and_climate_debounce(), go(), test_polling_only_while_visible(), go(), test_printer_actions_press_the_button() (+5 more)

### Community 74 - "daemon.py"
Cohesion: 0.05
Nodes (26): NotificationReader, status(), trusted(), ax_line(), build_model(), enabled(), ha_line(), link_line() (+18 more)

### Community 75 - "AppDelegate"
Cohesion: 0.09
Nodes (10): AppDelegate, SettingsPane, aiLimits, general, homeAssistant, .icon, .id, .title (+2 more)

### Community 76 - "test_settings_logic.py"
Cohesion: 0.22
Nodes (4): ha_save_values(), haSave_(), test_ha_save_values(), test_settings_request()

### Community 77 - "DbusNotificationReader"
Cohesion: 0.17
Nodes (4): DbusNotificationReader, match_app(), parse_notify(), test_notify_parse()

### Community 78 - "Daemon"
Cohesion: 0.15
Nodes (8): Darwin, Daemon, .configURL, .logURL, .plistURL, .socketPath, SimpleError, .errorDescription

### Community 79 - "Issue #6 — Game Modu · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #6 — Game Modu · tasarım özeti, Kullanıcı geri bildirimi (Tur 2 sonrası), Puanlar (akış puanı · görev ortalaması, 1–5), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulgularından), Yönler, Öneri: v1 Üst kat

### Community 80 - "anim_run"
Cohesion: 0.10
Nodes (26): anim_run(), arc_glide(), boot_done(), bt_pct_str(), ctx_render(), ctx_value(), idle_dim_level(), idle_is_media() (+18 more)

### Community 81 - "Msg"
Cohesion: 0.14
Nodes (12): AppKit, SavedNet, .id, ScanAP, .bars, .id, WifiModel, .live (+4 more)

### Community 82 - "LoginItem"
Cohesion: 0.17
Nodes (7): LoginItem, .enabled, .statusText, GeneralPane, .agentText, .body, .body

### Community 83 - "gen_style_fonts.py"
Cohesion: 0.14
Nodes (15): check(), delete(), get(), _mac(), _read(), set(), _write(), read_old_hub_token() (+7 more)

### Community 84 - "Porting KnobOS features onto KnobPilot"
Cohesion: 0.13
Nodes (14): 1. KnobPilot architecture (what we build on), 2. Baseline build, 3. Feature gap table, 4. Porting plan, 5. Risks, 6. Companion (Swift) -> Python host: what must move, 7. Open questions for the user, 8. Native menu bar + Settings app (macOS) (+6 more)

### Community 85 - "proto.c"
Cohesion: 0.09
Nodes (20): power_task(), dispatch_task(), log_vprintf(), proto_host_alive(), proto_link(), proto_link_name(), proto_push_line(), proto_send() (+12 more)

### Community 86 - "Msg"
Cohesion: 0.21
Nodes (8): AILimitsPane, .body, HomeAssistantPane, .body, Msg, MsgText, .body, .body

### Community 87 - "StatusModel"
Cohesion: 0.15
Nodes (6): Foundation, StatusModel, .axLine, .haLine, .linkLine, ServiceManagement

### Community 89 - "parse_sonora_queue"
Cohesion: 0.40
Nodes (3): parse_sonora_queue(), queue(), test_sonora_queue_parse()

### Community 90 - "parse_pactl_sinks"
Cohesion: 0.33
Nodes (4): audio_outputs(), parse_pactl_sinks(), sink_label(), test_pactl_sinks()

### Community 91 - "kp_icon.h"
Cohesion: 0.27
Nodes (4): kp_icon_create(), kp_icon_draw(), kp_icon_font(), kp_icon_str()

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

### Community 101 - "ui_on_knob"
Cohesion: 0.09
Nodes (30): ask_remove(), choice_pos(), home_render_volume(), idle_wake(), knob_volume(), list_focus_move(), ov_answer(), ov_btn_cb() (+22 more)

### Community 102 - "Issue #29 — Uykudan kalkma · tasarım özeti"
Cohesion: 0.33
Nodes (5): Hızlandırma (tasarımdan bağımsız, her yönde aynı), Issue #29 — Uykudan kalkma · tasarım özeti, Notlar, Puanlar (tek tur, kör inceleyici: claude), Uygulamada yapılacak cila (inceleme bulguları; ekranlara henüz işlenmedi)

### Community 110 - "asyncio"
Cohesion: 0.31
Nodes (4): _daemon(), _Device, test_pages_cmd_needs_a_knob(), test_pages_cmd_sends_off_and_returns_list()

### Community 112 - "Client"
Cohesion: 0.31
Nodes (3): Client, HAError, test_offline_marks_rows_unavailable_and_unconfigured_is_empty()

### Community 113 - "._poll_blocking"
Cohesion: 0.22
Nodes (4): printer_template(), states_template(), test_printer_template_uses_label_and_extra_ids(), test_template_embeds_ids_as_json_list()

### Community 115 - "Resp"
Cohesion: 0.22
Nodes (3): Resp, test_http_get_ok_and_errors(), opener()

### Community 116 - "ha.py"
Cohesion: 0.18
Nodes (12): build_item(), climate_target(), clip(), _fmt_t(), _hm(), _num(), printer_message(), state_label() (+4 more)

### Community 117 - "update_config"
Cohesion: 0.29
Nodes (7): ha_form_values(), read_user_config(), update_config(), buildAI(), buildHA(), hubSave_(), test_update_config_keeps_other_keys()

### Community 118 - "clean_entities"
Cohesion: 0.25
Nodes (5): build_items(), clean_entities(), kind_of(), test_clean_entities_validates_caps_and_infers_kind(), test_items_colours_values_and_unavailable()

### Community 122 - "SystemPane"
Cohesion: 0.40
Nodes (3): SystemPane, accessibility, fullDisk

## Knowledge Gaps
- **31 isolated node(s):** `PackageDescription`, `accessibility`, `fullDisk`, `PATH`, `knobpilot` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 821 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **40 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `SettingsPane` connect `AppDelegate` to `Msg`?**
  _High betweenness centrality (0.046) - this node is a cross-community bridge._
- **Are the 2 inferred relationships involving `Daemon` (e.g. with `Device` and `_daemon()`) actually correct?**
  _`Daemon` has 2 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PackageDescription`, `accessibility`, `fullDisk` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `issue-9/tools/gen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07587719298245614 - nodes in this community are weakly interconnected._
- **Why does `GeneralPane` connect `LoginItem` to `Msg`, `Msg`, `StatusModel`?**
  _High betweenness centrality (0.026) - this node is a cross-community bridge._
- **Are the 4 inferred relationships involving `ui_on_host_msg()` (e.g. with `on_host_msg()` and `lvgl_port_lock()`) actually correct?**
  _`ui_on_host_msg()` has 4 INFERRED edges - model-reasoned connections that need verification._
- **Should `on_theme` be split into smaller, more focused modules?**
  _Cohesion score 0.11553030303030302 - nodes in this community are weakly interconnected._