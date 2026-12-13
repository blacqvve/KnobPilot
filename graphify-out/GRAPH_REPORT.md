# Graph Report - KnobPilot  (2026-12-13)

## Corpus Check
- 232 files · ~290,287 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 57 file(s) not represented in the graph (top: .woff2 24, .jsonl 14, (none) 7)

## Summary
- 1900 nodes · 4426 edges · 100 communities (63 shown, 37 thin omitted)
- Extraction: 95% EXTRACTED · 5% INFERRED · 0% AMBIGUOUS · INFERRED: 223 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `6a4bdc7f`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- issue-9/tools/gen.py
- sessions_set
- on_theme
- notifications.py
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
- test_linux_parsers.py
- os
- graphify-autopush.sh
- display.c
- Omarchy test checklist
- install-linux.sh
- linux.py
- boot_anim.c
- resources
- gen_r2.py
- gen_style_fonts.py
- statusline-tee.sh
- ui.c
- gen.py
- ui_on_knob
- issue-7/tools/gen_r2.py
- _hypr_window
- dependencies
- project.yaml
- knobpilot
- proto.c
- idle_refresh
- wifi_link.c
- ui-fit-snap.sh
- issue-7/tools/gen_r1.py
- lv_obj_t
- sim_main.c
- Issue #7 — Temalar · görev listesi
- Issue #7 — Temalar · tasarım özeti
- power_task
- Issue #15 — Apple Watch arayüzü · görev listesi
- sessions.py
- battery.c
- Issue #9 — Farklı tasarımlar · görev listesi
- KnobPilot wire protocol
- Device
- Issue #29 — Uykudan kalkma · görev listesi
- Issue #15 — Apple Watch arayüzü · özet
- Issue #9 — Farklı tasarımlar · tasarım özeti
- run.sh script
- test_jog.py
- idle_refresh
- game_render
- string
- adaylar.md
- gen_runcat.py
- .run
- daemon.py
- .send
- time
- battery_log.py
- BeaconListener
- sim/README.md
- firmware/main/main.c
- DbusNotificationReader
- Issue #6 — Game Modu · tasarım özeti
- ui_on_host_msg
- Issue #29 — Uykudan kalkma · tasarım özeti
- parse_pactl_sinks
- parse_sonora_queue
- .apply_config
- ._battery_loop
- Injector
- setup-mangohud.sh
- Injector

## God Nodes (most connected - your core abstractions)
1. `ui_on_host_msg()` - 45 edges
2. `Daemon` - 43 edges
3. `at()` - 41 edges
4. `label()` - 36 edges
5. `flex()` - 29 edges
6. `lab()` - 27 edges
7. `svg()` - 26 edges
8. `ui_init()` - 22 edges
9. `Device` - 21 edges
10. `anim_run()` - 21 edges

## Surprising Connections (you probably didn't know these)
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `ui_init()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/ui.c
- `Host → knob` --references--> `semantic()`  [INFERRED]
  docs/PROTOCOL.md → host/knobpilot/theme.py
- `Rules` --references--> `kit_bar()`  [INFERRED]
  docs/ADDING-A-PAGE.md → firmware/main/ui.c
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `server_task()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/wifi_link.c
- `6.3 Idle (Sürüş Odak) Yüzü, Tema ve Açılış Animasyonu` --references--> `esp_restart()`  [INFERRED]
  docs/LEGACYMULTIMEDIA-ENTEGRASYON.md → tools/sim/sim_main.c

## Import Cycles
- None detected.

## Communities (100 total, 37 thin omitted)

### Community 0 - "issue-9/tools/gen.py"
Cohesion: 0.08
Nodes (88): arc(), arc_path(), arrow(), ask_body(), at(), build(), cell(), cssvars() (+80 more)

### Community 1 - "sessions_set"
Cohesion: 0.41
Nodes (12): Rules, aud_render(), focus_mark(), kit_inner(), kit_row(), kit_sub(), queue_set(), row_f1() (+4 more)

### Community 2 - "on_theme"
Cohesion: 0.12
Nodes (31): auto_desc(), builtin_find(), color_u32(), current_desc(), entry_name(), fade_mid_cb(), game_strip(), on_theme() (+23 more)

### Community 3 - "notifications.py"
Cohesion: 0.26
Nodes (16): pct_store_task(), palette_load(), style_apply(), style_load(), theme_store_save(), load_settings(), nets_persist(), nets_save_locked() (+8 more)

### Community 4 - "resources"
Cohesion: 0.05
Nodes (41): confirm, danger, effects, estimate, group, id, name, params (+33 more)

### Community 5 - "resources"
Cohesion: 0.05
Nodes (39): abort_warning, confirm, cwd, danger, effects, estimate, group, holds (+31 more)

### Community 6 - "macos.py"
Cohesion: 0.09
Nodes (18): fetch(), _music_art(), _spotify_art(), to_rgb565(), _url_art(), _applescript_now_playing(), audio_outputs(), battery_devices() (+10 more)

### Community 8 - "cli.py"
Cohesion: 0.10
Nodes (29): _bat_text(), build_launcher_app(), cmd_battery(), cmd_ha(), cmd_hook(), cmd_install_hooks(), cmd_install_service(), cmd_install_statusline() (+21 more)

### Community 9 - "gen_r1.py"
Cohesion: 0.15
Nodes (29): arc_path(), bezel_bottom(), bezel_full(), btn(), bubble(), card(), cell(), dots() (+21 more)

### Community 10 - "theme.py"
Cohesion: 0.08
Nodes (29): builtin(), contrast(), lin(), rel(), current(), _derive(), from_alacritty(), from_colors_toml() (+21 more)

### Community 11 - "issue-15/gen.py"
Cohesion: 0.08
Nodes (49): ax_px(), badge2(), bub(), close_btn(), durum_page(), dyn(), fam(), fisheye() (+41 more)

### Community 12 - "resources"
Cohesion: 0.09
Nodes (21): confirm, danger, effects, id, name, run, resources, actions (+13 more)

### Community 13 - "Issue #6 — Game Modu · görev listesi"
Cohesion: 0.29
Nodes (6): Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #6 — Game Modu · görev listesi, Ortak sahte durum, Ölçülmüş tık sayısı (Tur 2 — v1, v2, v3 düzeltildi; v4 Tur 1'de elendi)

### Community 14 - "KnobPilot"
Cohesion: 0.40
Nodes (4): Adding a screen (page framework, #13), graphify, KnobPilot, UI fit review (mandatory, all agents)

### Community 16 - "test_linux_parsers.py"
Cohesion: 0.12
Nodes (12): battery_devices(), parse_bluetoothctl_info(), parse_headsetcontrol(), parse_upower(), match_app(), parse_notify(), test_bluetoothctl_battery(), test_headsetcontrol_battery() (+4 more)

### Community 17 - "os"
Cohesion: 0.12
Nodes (18): handshake(), host_answer(), knob_ok(), load_key(), mac(), read_line(), signature(), fake_knob() (+10 more)

### Community 19 - "display.c"
Cohesion: 0.13
Nodes (8): backlight_init(), display_backlight_on(), display_init(), display_set_backlight_cap(), display_set_brightness(), flush_wait_cb(), perf_cb(), rounder_cb()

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

### Community 26 - "gen_style_fonts.py"
Cohesion: 0.23
Nodes (4): check(), main(), tidy(), ttf()

### Community 28 - "ui.c"
Cohesion: 0.05
Nodes (69): anim_run(), art_xfade_done(), aud_swipe_cb(), aud_tap_cb(), aud_timer_cb(), backlight_on_cb(), boot_done(), bright_hide_cb() (+61 more)

### Community 29 - "gen.py"
Cohesion: 0.07
Nodes (61): actions(), arc(), arc_path(), badge(), box(), btn(), card(), cell() (+53 more)

### Community 30 - "ui_on_knob"
Cohesion: 0.15
Nodes (18): ask_remove(), aud_can_pull(), aud_open(), aud_open_now(), aud_pull_cb(), aud_touch(), choice_pos(), home_render_volume() (+10 more)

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

### Community 37 - "proto.c"
Cohesion: 0.15
Nodes (11): log_vprintf(), proto_host_alive(), proto_link(), proto_link_name(), proto_send(), proto_sendf(), proto_usb_alive(), recent() (+3 more)

### Community 38 - "idle_refresh"
Cohesion: 0.29
Nodes (10): arc_glide(), bt_pct_str(), ctx_render(), ctx_value(), idle_refresh(), idle_styled(), usage_main(), usage_render() (+2 more)

### Community 40 - "wifi_link.c"
Cohesion: 0.07
Nodes (38): Hızlandırma (tasarımdan bağımsız, her yönde aynı), dispatch_task(), proto_set_tcp(), usb_rx_task(), apply_ps(), auth_name(), authenticate(), beacon() (+30 more)

### Community 43 - "issue-7/tools/gen_r1.py"
Cohesion: 0.09
Nodes (51): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+43 more)

### Community 44 - "lv_obj_t"
Cohesion: 0.12
Nodes (41): bt_color(), bt_icon(), bt_idle_fill(), build_audio(), build_bright_chip(), build_bt(), build_claude(), build_claude_kit() (+33 more)

### Community 46 - "sim_main.c"
Cohesion: 0.07
Nodes (6): battery_state(), esp_reset_reason(), flush_cb(), proto_send(), run(), snap()

### Community 47 - "Issue #7 — Temalar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var (tasarımın üstüne kurulduğu şey), Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #7 — Temalar · görev listesi, Ortak sahte durum, Tur 1 ölçümü (kayıt), Tur 2 ölçümü (kayıt; v1 T2'de Home'dan giriş sayılmamıştı, doğrusu 4) (+1 more)

### Community 48 - "Issue #7 — Temalar · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #7 — Temalar · tasarım özeti, Puanlar (akış puanı · görev ortalaması, 1–5), Tur 3'te v1'de değişenler (Tur 2 bulgularından), Uygulama notları, Uygulamada yapılacak cila (Tur 3 bulgularından), Yönler, Öneri: v1 Kartela

### Community 49 - "power_task"
Cohesion: 0.17
Nodes (19): power_task(), build_chrome(), build_toast(), sleep_gesture_init(), snap_send(), style_applied_strip(), style_restarted(), toast_show() (+11 more)

### Community 50 - "Issue #15 — Apple Watch arayüzü · görev listesi"
Cohesion: 0.22
Nodes (8): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #15 — Apple Watch arayüzü · görev listesi, Ortak sahte durum, Tur 2 (kullanıcı geri bildirimi: Apple Watch'un uygulama menüsüne sadık olsun, 7 çizim stilinin hepsiyle uyumlu olsun), Ölçülmüş tık sayısı (Home'dan; menüyü açan hareket dahil)

### Community 51 - "sessions.py"
Cohesion: 0.08
Nodes (18): ago(), claude_meta(), context_percent(), context_window(), focus(), _host_app(), _hypr_window(), _is_agy() (+10 more)

### Community 52 - "battery.c"
Cohesion: 0.08
Nodes (15): battery_mv(), battery_on_cable(), battery_pct_from_mv(), battery_poll(), battery_state(), pct_load(), pct_store(), haptic_effect() (+7 more)

### Community 53 - "Issue #9 — Farklı tasarımlar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #9 — Farklı tasarımlar · görev listesi, Ortak sahte durum, Stil seçimi (bütün yönlerde aynı mekanizma), Tur 1 ölçümü (kayıt; sayım Home'dan başlar) (+1 more)

### Community 54 - "KnobPilot wire protocol"
Cohesion: 0.06
Nodes (27): Adding a page, Steps, The page kit (`kp_*`), The table entry (`page_def_t`), Battery: where it goes (#20, #22), Behaviour on the battery, Measuring, Not done (+19 more)

### Community 55 - "Device"
Cohesion: 0.17
Nodes (4): Device, read(), read(), find_port()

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
Cohesion: 0.17
Nodes (6): menu.sh script, newpage.sh script, pages2.sh script, pages.sh script, run.sh script, thumbs.sh script

### Community 60 - "test_jog.py"
Cohesion: 0.12
Nodes (11): handle(), plan(), FakeDaemon, FakeInj, test_handle_injects_when_trusted(), test_linux_injector_emits_wheel_and_ctrl_keypad(), test_scroll_clockwise_goes_down_and_uses_the_multiplier(), test_untrusted_drops_input_and_logs_once() (+3 more)

### Community 61 - "idle_refresh"
Cohesion: 0.08
Nodes (17): duration(), _newest_live(), _read_header_and_tail(), sample(), short_name(), Tracker, _agy_file_reset(), agy_usage() (+9 more)

### Community 62 - "game_render"
Cohesion: 0.27
Nodes (11): color_dist(), game_badge_render(), game_div_color(), game_preview(), game_render(), game_render_media(), game_render_volume(), game_retint() (+3 more)

### Community 63 - "string"
Cohesion: 0.18
Nodes (7): build_idle(), esp_pm_lock_acquire(), esp_pm_lock_create(), esp_pm_lock_release(), b64v_(), mbedtls_base64_decode(), mbedtls_base64_encode()

### Community 67 - "daemon.py"
Cohesion: 0.08
Nodes (4): NotificationReader, parse_record(), status(), trusted()

### Community 69 - "time"
Cohesion: 0.18
Nodes (13): cmd_power(), _time_now(), _append(), format_live(), format_report(), load(), mark(), report() (+5 more)

### Community 70 - "battery_log.py"
Cohesion: 0.12
Nodes (13): BatteryLog, _cable_time(), _dur(), format_report(), load(), report(), _steps(), write_external() (+5 more)

### Community 76 - "firmware/main/main.c"
Cohesion: 0.07
Nodes (17): battery_init(), flush_guard_cb(), knob_init(), app_main(), deep_sleep(), on_host_msg(), on_knob(), report_last_panic() (+9 more)

### Community 79 - "Issue #6 — Game Modu · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #6 — Game Modu · tasarım özeti, Kullanıcı geri bildirimi (Tur 2 sonrası), Puanlar (akış puanı · görev ortalaması, 1–5), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulgularından), Yönler, Öneri: v1 Üst kat

### Community 80 - "ui_on_host_msg"
Cohesion: 0.21
Nodes (27): Host → knob, art_begin(), art_chunk(), art_end(), art_fade_in(), ask_find(), aud_close(), aud_set() (+19 more)

### Community 83 - "Issue #29 — Uykudan kalkma · tasarım özeti"
Cohesion: 0.40
Nodes (4): Issue #29 — Uykudan kalkma · tasarım özeti, Notlar, Puanlar (tek tur, kör inceleyici: claude), Uygulamada yapılacak cila (inceleme bulguları; ekranlara henüz işlenmedi)

### Community 88 - "parse_pactl_sinks"
Cohesion: 0.33
Nodes (4): audio_outputs(), parse_pactl_sinks(), sink_label(), test_pactl_sinks()

### Community 89 - "parse_sonora_queue"
Cohesion: 0.40
Nodes (3): parse_sonora_queue(), queue(), test_sonora_queue_parse()

### Community 90 - ".apply_config"
Cohesion: 0.22
Nodes (6): sample_cb(), proto_push_line(), pwr_count(), lv_touch_read_cb(), touch_read(), touch_read_cb()

## Knowledge Gaps
- **2 isolated node(s):** `PATH`, `knobpilot`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 625 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **37 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `esp_restart()` connect `_hypr_window` to `ui.c`, `sim_main.c`?**
  _High betweenness centrality (0.039) - this node is a cross-community bridge._
- **Are the 6 inferred relationships involving `ui_on_host_msg()` (e.g. with `on_host_msg()` and `battery_mv()`) actually correct?**
  _`ui_on_host_msg()` has 6 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PATH`, `knobpilot` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `issue-9/tools/gen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07587719298245614 - nodes in this community are weakly interconnected._
- **Why does `style_restart_cb()` connect `ui.c` to `_hypr_window`, `power_task`?**
  _High betweenness centrality (0.032) - this node is a cross-community bridge._
- **Should `on_theme` be split into smaller, more focused modules?**
  _Cohesion score 0.11895161290322581 - nodes in this community are weakly interconnected._
- **Should `resources` be split into smaller, more focused modules?**
  _Cohesion score 0.047619047619047616 - nodes in this community are weakly interconnected._