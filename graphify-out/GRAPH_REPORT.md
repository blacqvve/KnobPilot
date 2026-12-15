# Graph Report - KnobPilot  (2026-12-15)

## Corpus Check
- 240 files · ~297,507 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 61 file(s) not represented in the graph (top: .woff2 24, .jsonl 14, (none) 8)

## Summary
- 2410 nodes · 5572 edges · 113 communities (83 shown, 30 thin omitted)
- Extraction: 94% EXTRACTED · 6% INFERRED · 0% AMBIGUOUS · INFERRED: 332 edges (avg confidence: 0.86)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `7f88f0a7`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- issue-9/tools/gen.py
- settings_logic.py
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
- knob.c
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
- idle_refresh
- ui.c
- wifi_link.c
- ui-fit-snap.sh
- issue-7/tools/gen_r1.py
- lv_obj_t
- math
- sim_main.c
- Issue #7 — Temalar · görev listesi
- Issue #7 — Temalar · tasarım özeti
- power_task
- Issue #15 — Apple Watch arayüzü · görev listesi
- daemon.py
- haptic.c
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
- adaylar.md
- on_game
- make
- lv_event_t
- 4. Porting plan
- battery_log.py
- artwork.py
- ha.py
- sim/README.md
- test_wifi_nets.py
- AppDelegate
- theme.py
- DbusNotificationReader
- Daemon
- Issue #6 — Game Modu · tasarım özeti
- ui_on_host_msg
- Msg
- LoginItem
- BatteryLog
- Porting KnobOS features onto KnobPilot
- proto.c
- Settings.swift
- StatusModel
- Injector
- parse_sonora_queue
- parse_pactl_sinks
- kp_icon.h
- KnobPilot playbook
- .request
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
- .apply_config
- now_playing

## God Nodes (most connected - your core abstractions)
1. `Daemon` - 53 edges
2. `ui_on_host_msg()` - 50 edges
3. `at()` - 41 edges
4. `make()` - 38 edges
5. `label()` - 36 edges
6. `haptic_play()` - 32 edges
7. `flex()` - 29 edges
8. `lab()` - 27 edges
9. `svg()` - 26 edges
10. `ui_init()` - 26 edges

## Surprising Connections (you probably didn't know these)
- `1. KnobPilot architecture (what we build on)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `6. Companion (Swift) -> Python host: what must move` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `Phase 3: AI limits multi-account + gauges (about 6-8 days)` --references--> `plan_usage()`  [INFERRED]
  docs/KNOBOS_PORT.md → host/knobpilot/sessions.py
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `ui_init()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/ui.c
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `server_task()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/wifi_link.c

## Import Cycles
- None detected.

## Communities (113 total, 30 thin omitted)

### Community 0 - "issue-9/tools/gen.py"
Cohesion: 0.08
Nodes (88): arc(), arc_path(), arrow(), ask_body(), at(), build(), cell(), cssvars() (+80 more)

### Community 1 - "settings_logic.py"
Cohesion: 0.08
Nodes (25): ha_form_values(), ha_save_values(), ha_test_url(), http_get(), hub_test_url(), login_item_enabled(), normalize_url(), read_user_config() (+17 more)

### Community 2 - "on_theme"
Cohesion: 0.15
Nodes (26): auto_desc(), builtin_find(), color_u32(), current_desc(), game_strip(), on_theme(), pal_light(), pal_normalize() (+18 more)

### Community 3 - "wifi_link_cmd"
Cohesion: 0.19
Nodes (23): pct_load(), pct_store_task(), on_pages(), pages_load(), pages_mask(), palette_load(), style_apply(), style_load() (+15 more)

### Community 4 - "resources"
Cohesion: 0.05
Nodes (41): confirm, danger, effects, estimate, group, id, name, params (+33 more)

### Community 5 - "resources"
Cohesion: 0.05
Nodes (39): abort_warning, confirm, cwd, danger, effects, estimate, group, holds (+31 more)

### Community 6 - "macos.py"
Cohesion: 0.06
Nodes (31): fetch(), _music_art(), _spotify_art(), _url_art(), ensure_media_control(), _find(), find_brew(), find_media_control() (+23 more)

### Community 8 - "cli.py"
Cohesion: 0.10
Nodes (33): load(), _bat_text(), build_launcher_app(), cmd_battery(), cmd_deps(), cmd_ha(), cmd_hook(), cmd_install_hooks() (+25 more)

### Community 9 - "gen_r1.py"
Cohesion: 0.15
Nodes (29): arc_path(), bezel_bottom(), bezel_full(), btn(), bubble(), card(), cell(), dots() (+21 more)

### Community 10 - "theme.py"
Cohesion: 0.07
Nodes (28): builtin(), contrast(), lin(), rel(), _derive(), from_alacritty(), from_colors_toml(), _hex() (+20 more)

### Community 11 - "issue-15/gen.py"
Cohesion: 0.11
Nodes (41): ax_px(), badge2(), bub(), close_btn(), durum_page(), dyn(), fam(), fisheye() (+33 more)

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

### Community 17 - "link.py"
Cohesion: 0.09
Nodes (9): handshake(), host_answer(), knob_ok(), load_key(), mac(), read_line(), NotificationReader, parse_record() (+1 more)

### Community 19 - "display.c"
Cohesion: 0.12
Nodes (9): backlight_init(), cpu_boost_cb(), display_init(), flush_cb(), flush_guard_cb(), flush_wait_cb(), perf_cb(), rounder_cb() (+1 more)

### Community 20 - "Omarchy test checklist"
Cohesion: 0.17
Nodes (11): 1. Install, 2. Theme, 3. Home page (playerctl / wpctl), 4. System page, 5. Inbox (D-Bus notifications), 6. Claude page, 7. Recovery, Home PC (Omarchy) setup state (2026-12-05) (+3 more)

### Community 22 - "linux.py"
Cohesion: 0.17
Nodes (14): focus_pid(), get_volume(), hypr_clients(), media_key(), _osd(), parse_wpctl_volume(), play_queue_item(), _run() (+6 more)

### Community 23 - "boot_anim.c"
Cohesion: 0.16
Nodes (26): boot_anim_start(), cl(), cyber_build(), cyber_frame(), d20_build(), d20_frame(), dash_build(), dash_frame() (+18 more)

### Community 24 - "resources"
Cohesion: 0.15
Nodes (12): resources, cwd, desc, estimate, group, id, kind, name (+4 more)

### Community 25 - "gen_r2.py"
Cohesion: 0.14
Nodes (29): arc_path(), badge(), bezel_game_bottom(), bezel_game_full(), btn(), card(), cell(), dots() (+21 more)

### Community 26 - "knob.c"
Cohesion: 0.11
Nodes (7): knob_init(), sample_cb(), pwr_count(), i2c_bus_init(), lv_touch_read_cb(), touch_init(), touch_read()

### Community 29 - "gen.py"
Cohesion: 0.07
Nodes (61): actions(), arc(), arc_path(), badge(), box(), btn(), card(), cell() (+53 more)

### Community 30 - "battery.c"
Cohesion: 0.12
Nodes (12): battery_init(), battery_mv(), battery_on_cable(), battery_pct_from_mv(), battery_poll(), pct_store(), app_main(), deep_sleep() (+4 more)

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
Cohesion: 0.09
Nodes (5): on_host_msg(), on_knob(), pwr_set(), take(), esp_random()

### Community 38 - "idle_refresh"
Cohesion: 0.39
Nodes (8): arc_glide(), ctx_render(), ctx_value(), idle_refresh(), usage_main(), usage_render(), usage_select(), usage_text()

### Community 39 - "ui.c"
Cohesion: 0.05
Nodes (41): display_backlight_on(), ask_remove(), aud_can_pull(), aud_close(), aud_open(), aud_open_now(), aud_pull_cb(), aud_timer_cb() (+33 more)

### Community 40 - "wifi_link.c"
Cohesion: 0.07
Nodes (36): proto_push_line(), proto_set_tcp(), usb_rx_task(), apply_ps(), auth_name(), authenticate(), beacon(), client_task() (+28 more)

### Community 43 - "issue-7/tools/gen_r1.py"
Cohesion: 0.09
Nodes (51): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+43 more)

### Community 44 - "lv_obj_t"
Cohesion: 0.09
Nodes (53): bt_color(), bt_icon(), bt_idle_fill(), bt_pct_str(), build_audio(), build_bright_chip(), build_bt(), build_chrome() (+45 more)

### Community 45 - "math"
Cohesion: 0.08
Nodes (27): arc(), bridge(), home(), icon(), pt(), ring(), svg(), T() (+19 more)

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
Cohesion: 0.09
Nodes (41): battery_state(), display_panel_sleep(), display_set_backlight_cap(), display_set_brightness(), power_task(), dispatch_task(), proto_host_alive(), proto_link() (+33 more)

### Community 50 - "Issue #15 — Apple Watch arayüzü · görev listesi"
Cohesion: 0.22
Nodes (8): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #15 — Apple Watch arayüzü · görev listesi, Ortak sahte durum, Tur 2 (kullanıcı geri bildirimi: Apple Watch'un uygulama menüsüne sadık olsun, 7 çizim stilinin hepsiyle uyumlu olsun), Ölçülmüş tık sayısı (Home'dan; menüyü açan hareket dahil)

### Community 51 - "daemon.py"
Cohesion: 0.06
Nodes (22): status(), trusted(), ago(), claude_meta(), context_percent(), context_window(), focus(), _host_app() (+14 more)

### Community 52 - "haptic.c"
Cohesion: 0.42
Nodes (6): haptic_effect(), haptic_init(), haptic_task(), play_seq(), rd(), wr()

### Community 53 - "Issue #9 — Farklı tasarımlar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #9 — Farklı tasarımlar · görev listesi, Ortak sahte durum, Stil seçimi (bütün yönlerde aynı mekanizma), Tur 1 ölçümü (kayıt; sayım Home'dan başlar) (+1 more)

### Community 54 - "KnobPilot wire protocol"
Cohesion: 0.06
Nodes (30): Adding a page, Steps, The page kit (`kp_*`), The table entry (`page_def_t`), Battery: where it goes (#20, #22), Behaviour on the battery, Measuring, Not done (+22 more)

### Community 55 - "Device"
Cohesion: 0.07
Nodes (15): Device, read(), read(), find_port(), BeaconListener, fake_knob(), run(), make_device() (+7 more)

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
Cohesion: 0.13
Nodes (11): handle(), plan(), FakeDaemon, FakeInj, test_handle_injects_when_trusted(), test_linux_injector_emits_wheel_and_ctrl_keypad(), test_scroll_clockwise_goes_down_and_uses_the_multiplier(), test_untrusted_drops_input_and_logs_once() (+3 more)

### Community 61 - "idle_refresh"
Cohesion: 0.09
Nodes (18): duration(), _newest_live(), _read_header_and_tail(), sample(), short_name(), Tracker, _agy_file_reset(), agy_usage() (+10 more)

### Community 62 - "HAPort"
Cohesion: 0.07
Nodes (16): build_items(), clean_entities(), Client, HAError, HAPort, kind_of(), make(), test_clean_entities_validates_caps_and_infers_kind() (+8 more)

### Community 66 - "on_game"
Cohesion: 0.11
Nodes (25): display_get_brightness(), anim_run(), art_fade_in(), boot_done(), bright_ramp(), game_badge_render(), game_card_set(), game_chrome() (+17 more)

### Community 67 - "make"
Cohesion: 0.07
Nodes (36): ax_line(), link_line(), delete(), get(), _mac(), _read(), set(), _write() (+28 more)

### Community 68 - "lv_event_t"
Cohesion: 0.12
Nodes (31): haptic_play(), aud_swipe_cb(), aud_tap_cb(), btn_event_cb(), game_badge_cb(), game_drop(), game_handle_cb(), game_media_cb() (+23 more)

### Community 69 - "4. Porting plan"
Cohesion: 0.22
Nodes (5): 4. Porting plan, Phase 1: Tally + Jog Dial (about 4-6 days), Phase 2: HA Home + Printer (about 6-9 days), Phase 3: AI limits multi-account + gauges (about 6-8 days), Phase 4: The rest (about 4-7 days, each item independent)

### Community 70 - "battery_log.py"
Cohesion: 0.08
Nodes (21): _cable_time(), _dur(), format_report(), report(), _steps(), write_external(), _append(), format_live() (+13 more)

### Community 71 - "artwork.py"
Cohesion: 0.08
Nodes (8): check(), to_rgb565(), frame_a8(), main(), main(), tidy(), ttf(), draw()

### Community 72 - "ha.py"
Cohesion: 0.10
Nodes (22): build_item(), climate_target(), clip(), _fmt_t(), _hm(), _num(), parse_printer(), printer_message() (+14 more)

### Community 74 - "test_wifi_nets.py"
Cohesion: 0.15
Nodes (13): done(), bars_text(), cached_note(), saved_rows(), scan_rows(), signal_bars(), _daemon(), test_bars_thresholds() (+5 more)

### Community 75 - "AppDelegate"
Cohesion: 0.09
Nodes (9): AppDelegate, SettingsPane, aiLimits, general, homeAssistant, .icon, .id, .title (+1 more)

### Community 76 - "theme.py"
Cohesion: 0.28
Nodes (3): current(), macos_dark(), signature()

### Community 78 - "Daemon"
Cohesion: 0.12
Nodes (8): Darwin, Daemon, .configURL, .logURL, .plistURL, .socketPath, SimpleError, .errorDescription

### Community 79 - "Issue #6 — Game Modu · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #6 — Game Modu · tasarım özeti, Kullanıcı geri bildirimi (Tur 2 sonrası), Puanlar (akış puanı · görev ortalaması, 1–5), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulgularından), Yönler, Öneri: v1 Üst kat

### Community 80 - "ui_on_host_msg"
Cohesion: 0.15
Nodes (37): Rules, Host → knob, art_begin(), art_chunk(), art_end(), art_xfade_done(), ask_find(), aud_render() (+29 more)

### Community 81 - "Msg"
Cohesion: 0.17
Nodes (12): Msg, SavedNet, .id, ScanAP, .bars, .id, WifiModel, .live (+4 more)

### Community 82 - "LoginItem"
Cohesion: 0.12
Nodes (11): AppKit, Foundation, LoginItem, .enabled, .statusText, SystemPane, accessibility, fullDisk (+3 more)

### Community 84 - "Porting KnobOS features onto KnobPilot"
Cohesion: 0.20
Nodes (9): 1. KnobPilot architecture (what we build on), 2. Baseline build, 3. Feature gap table, 5. Risks, 6. Companion (Swift) -> Python host: what must move, 7. Open questions for the user, 8. Native menu bar + Settings app (macOS), Porting KnobOS features onto KnobPilot (+1 more)

### Community 85 - "proto.c"
Cohesion: 0.10
Nodes (6): log_vprintf(), proto_init(), proto_send(), send_json(), tcp_write_all(), tx_raw()

### Community 86 - "Settings.swift"
Cohesion: 0.23
Nodes (8): GeneralPane, .agentText, HomeAssistantPane, .body, MsgText, .body, SettingsView, .body

### Community 87 - "StatusModel"
Cohesion: 0.20
Nodes (4): StatusModel, .axLine, .haLine, .linkLine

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
Cohesion: 0.09
Nodes (18): build_model(), enabled(), ha_line(), _launchctl(), run_with_daemon(), glyph(), init(), menuNeedsUpdate_() (+10 more)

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
Cohesion: 0.31
Nodes (4): _daemon(), _Device, test_pages_cmd_needs_a_knob(), test_pages_cmd_sends_off_and_returns_list()

### Community 114 - "now_playing"
Cohesion: 0.50
Nodes (5): now_playing(), parse_players(), pick_player(), _rank(), test_player_pick_prefers_music_over_browser()

## Knowledge Gaps
- **31 isolated node(s):** `knobpilot`, `PackageDescription`, `Darwin`, `.socketPath`, `.configURL` (+26 more)
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 792 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **30 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `Host → knob` connect `ui_on_host_msg` to `theme.py`, `KnobPilot wire protocol`?**
  _High betweenness centrality (0.052) - this node is a cross-community bridge._
- **Are the 8 inferred relationships involving `Daemon` (e.g. with `BatteryLog` and `Device`) actually correct?**
  _`Daemon` has 8 INFERRED edges - model-reasoned connections that need verification._
- **What connects `knobpilot`, `PackageDescription`, `Darwin` to the rest of the system?**
  _31 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `issue-9/tools/gen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07587719298245614 - nodes in this community are weakly interconnected._
- **Why does `Daemon` connect `Daemon` to `.send`, `4. Porting plan`, `cli.py`, `test_wifi_nets.py`, `DbusNotificationReader`, `.apply_config`, `link.py`, `BatteryLog`, `daemon.py`, `Device`, `._on_device_msg`, `HAPort`, `._battery_loop`?**
  _High betweenness centrality (0.043) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ui_on_host_msg()` (e.g. with `on_host_msg()` and `battery_mv()`) actually correct?**
  _`ui_on_host_msg()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **Should `settings_logic.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07862679955703211 - nodes in this community are weakly interconnected._