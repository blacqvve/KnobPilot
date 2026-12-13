# Graph Report - KnobPilot  (2026-12-13)

## Corpus Check
- 233 files · ~293,540 words
- Verdict: corpus is large enough that graph structure adds value.
- Unclassified: 57 file(s) not represented in the graph (top: .woff2 24, .jsonl 14, (none) 7)

## Summary
- 1915 nodes · 4517 edges · 105 communities (62 shown, 43 thin omitted)
- Extraction: 93% EXTRACTED · 7% INFERRED · 0% AMBIGUOUS · INFERRED: 297 edges (avg confidence: 0.85)
- Token cost: 0 input · 0 output

## Graph Freshness
- Built from commit: `bf5891d3`
- Run `git rev-parse HEAD` and compare to check if the graph is stale.
- Run `graphify update .` after code changes (no API cost).

## Community Hubs (Navigation)
- issue-9/tools/gen.py
- sessions_set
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
- haptic_play
- gen.py
- battery.c
- issue-7/tools/gen_r2.py
- _hypr_window
- dependencies
- project.yaml
- knobpilot
- proto.c
- anim_run
- ui.c
- wifi_link.c
- ui-fit-snap.sh
- issue-7/tools/gen_r1.py
- lv_obj_t
- hw.h
- Issue #7 — Temalar · görev listesi
- Issue #7 — Temalar · tasarım özeti
- power_task
- Issue #15 — Apple Watch arayüzü · görev listesi
- sessions.py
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
- test_linux_parsers.py
- adaylar.md
- gen_runcat.py
- Daemon
- typing
- time
- battery_log.py
- BeaconListener
- sim/README.md
- firmware/main/main.c
- DbusNotificationReader
- Issue #6 — Game Modu · tasarım özeti
- ui_on_host_msg
- pwr_count
- ._sessions_loop
- NotificationReader
- parse_sonora_queue
- parse_pactl_sinks
- now_playing
- .apply_config
- parse_wpctl_volume
- ._battery_loop
- Injector
- setup-mangohud.sh

## God Nodes (most connected - your core abstractions)
1. `ui_on_host_msg()` - 49 edges
2. `Daemon` - 43 edges
3. `at()` - 41 edges
4. `label()` - 36 edges
5. `haptic_play()` - 31 edges
6. `flex()` - 29 edges
7. `lab()` - 27 edges
8. `svg()` - 26 edges
9. `ui_init()` - 24 edges
10. `Device` - 22 edges

## Surprising Connections (you probably didn't know these)
- `Host → knob` --references--> `semantic()`  [INFERRED]
  docs/PROTOCOL.md → host/knobpilot/theme.py
- `Rules` --references--> `kit_bar()`  [INFERRED]
  docs/ADDING-A-PAGE.md → firmware/main/ui.c
- `Hızlandırma (tasarımdan bağımsız, her yönde aynı)` --references--> `ui_init()`  [INFERRED]
  design/issue-29/OZET.md → firmware/main/ui.c
- `Host → knob` --references--> `art_begin()`  [INFERRED]
  docs/PROTOCOL.md → firmware/main/ui.c
- `Host → knob` --references--> `art_end()`  [INFERRED]
  docs/PROTOCOL.md → firmware/main/ui.c

## Import Cycles
- None detected.

## Communities (105 total, 43 thin omitted)

### Community 0 - "issue-9/tools/gen.py"
Cohesion: 0.08
Nodes (88): arc(), arc_path(), arrow(), ask_body(), at(), build(), cell(), cssvars() (+80 more)

### Community 1 - "sessions_set"
Cohesion: 0.17
Nodes (24): Rules, arc_glide(), aud_render(), bt_color(), bt_draw(), bt_idle_fill(), bt_pct_str(), ctx_render() (+16 more)

### Community 2 - "on_theme"
Cohesion: 0.12
Nodes (35): auto_desc(), build_style_tab(), build_theme(), builtin_find(), color_u32(), current_desc(), disc(), entry_name() (+27 more)

### Community 3 - "sim_main.c"
Cohesion: 0.08
Nodes (27): pct_load(), pct_store_task(), palette_load(), style_apply(), style_load(), style_restarted(), theme_store_save(), load_settings() (+19 more)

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
Cohesion: 0.11
Nodes (26): load(), _bat_text(), cmd_battery(), cmd_ha(), cmd_hook(), cmd_install_hooks(), cmd_install_statusline(), cmd_send() (+18 more)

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
Cohesion: 0.22
Nodes (6): battery_devices(), parse_bluetoothctl_info(), parse_headsetcontrol(), test_bluetoothctl_battery(), test_headsetcontrol_battery(), test_headsetcontrol_charging_keeps_last_level()

### Community 17 - "os"
Cohesion: 0.08
Nodes (22): build_launcher_app(), cmd_install_service(), _install_systemd(), handshake(), host_answer(), knob_ok(), load_key(), mac() (+14 more)

### Community 19 - "display.c"
Cohesion: 0.11
Nodes (11): backlight_init(), cpu_boost_cb(), display_backlight_on(), display_init(), display_panel_sleep(), display_set_backlight_cap(), display_set_brightness(), flush_cb() (+3 more)

### Community 20 - "Omarchy test checklist"
Cohesion: 0.17
Nodes (11): 1. Install, 2. Theme, 3. Home page (playerctl / wpctl), 4. System page, 5. Inbox (D-Bus notifications), 6. Claude page, 7. Recovery, Home PC (Omarchy) setup state (2026-12-05) (+3 more)

### Community 22 - "linux.py"
Cohesion: 0.23
Nodes (10): get_volume(), media_key(), _osd(), play_queue_item(), _run(), session_env(), set_audio_output(), set_volume() (+2 more)

### Community 23 - "boot_anim.c"
Cohesion: 0.16
Nodes (26): boot_anim_start(), cl(), cyber_build(), cyber_frame(), d20_build(), d20_frame(), dash_build(), dash_frame() (+18 more)

### Community 24 - "resources"
Cohesion: 0.15
Nodes (12): resources, cwd, desc, estimate, group, id, kind, name (+4 more)

### Community 25 - "gen_r2.py"
Cohesion: 0.14
Nodes (29): arc_path(), badge(), bezel_game_bottom(), bezel_game_full(), btn(), card(), cell(), dots() (+21 more)

### Community 26 - "gen_style_fonts.py"
Cohesion: 0.25
Nodes (4): check(), main(), tidy(), ttf()

### Community 28 - "haptic_play"
Cohesion: 0.10
Nodes (37): aud_can_pull(), aud_open(), aud_open_now(), aud_pull_cb(), aud_swipe_cb(), aud_tap_cb(), aud_touch(), btn_event_cb() (+29 more)

### Community 29 - "gen.py"
Cohesion: 0.07
Nodes (61): actions(), arc(), arc_path(), badge(), box(), btn(), card(), cell() (+53 more)

### Community 30 - "battery.c"
Cohesion: 0.13
Nodes (7): battery_mv(), battery_on_cable(), battery_pct_from_mv(), battery_poll(), battery_state(), pct_store(), battery_state()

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
Cohesion: 0.08
Nodes (19): Hızlandırma (tasarımdan bağımsız, her yönde aynı), Issue #29 — Uykudan kalkma · tasarım özeti, Notlar, Puanlar (tek tur, kör inceleyici: claude), Uygulamada yapılacak cila (inceleme bulguları; ekranlara henüz işlenmedi), dispatch_task(), log_vprintf(), proto_init() (+11 more)

### Community 38 - "anim_run"
Cohesion: 0.12
Nodes (21): anim_run(), boot_done(), bright_ramp(), game_orbit(), game_relight(), game_tick_cb(), idle_dim_level(), idle_orbit() (+13 more)

### Community 39 - "ui.c"
Cohesion: 0.06
Nodes (38): ask_remove(), aud_timer_cb(), backlight_on_cb(), bright_hide_cb(), cat_tick_cb(), claude_add_event(), color_dist(), fade_done_cb() (+30 more)

### Community 40 - "wifi_link.c"
Cohesion: 0.08
Nodes (34): proto_set_tcp(), usb_rx_task(), apply_ps(), auth_name(), authenticate(), client_task(), conn_task(), connect_best() (+26 more)

### Community 43 - "issue-7/tools/gen_r1.py"
Cohesion: 0.09
Nodes (51): arc(), arc_path(), badge(), box(), btn(), card(), cell(), cssvars() (+43 more)

### Community 44 - "lv_obj_t"
Cohesion: 0.12
Nodes (38): bt_icon(), build_audio(), build_bright_chip(), build_bt(), build_chrome(), build_claude(), build_claude_kit(), build_game() (+30 more)

### Community 47 - "Issue #7 — Temalar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var (tasarımın üstüne kurulduğu şey), Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #7 — Temalar · görev listesi, Ortak sahte durum, Tur 1 ölçümü (kayıt), Tur 2 ölçümü (kayıt; v1 T2'de Home'dan giriş sayılmamıştı, doğrusu 4) (+1 more)

### Community 48 - "Issue #7 — Temalar · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #7 — Temalar · tasarım özeti, Puanlar (akış puanı · görev ortalaması, 1–5), Tur 3'te v1'de değişenler (Tur 2 bulgularından), Uygulama notları, Uygulamada yapılacak cila (Tur 3 bulgularından), Yönler, Öneri: v1 Kartela

### Community 49 - "power_task"
Cohesion: 0.12
Nodes (26): power_task(), proto_host_alive(), proto_sendf(), recent(), choice_pos(), home_render_volume(), idle_wake(), knob_volume() (+18 more)

### Community 50 - "Issue #15 — Apple Watch arayüzü · görev listesi"
Cohesion: 0.22
Nodes (8): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #15 — Apple Watch arayüzü · görev listesi, Ortak sahte durum, Tur 2 (kullanıcı geri bildirimi: Apple Watch'un uygulama menüsüne sadık olsun, 7 çizim stilinin hepsiyle uyumlu olsun), Ölçülmüş tık sayısı (Home'dan; menüyü açan hareket dahil)

### Community 51 - "sessions.py"
Cohesion: 0.08
Nodes (20): focus_pid(), hypr_clients(), ago(), claude_meta(), context_percent(), context_window(), focus(), _host_app() (+12 more)

### Community 52 - "haptic.c"
Cohesion: 0.33
Nodes (7): haptic_effect(), haptic_init(), haptic_play(), haptic_task(), play_seq(), rd(), wr()

### Community 53 - "Issue #9 — Farklı tasarımlar · görev listesi"
Cohesion: 0.20
Nodes (9): Bugün ne var, Cihaz bağlamı (persona'ya ek), Görevler, İstek (issue), Issue #9 — Farklı tasarımlar · görev listesi, Ortak sahte durum, Stil seçimi (bütün yönlerde aynı mekanizma), Tur 1 ölçümü (kayıt; sayım Home'dan başlar) (+1 more)

### Community 54 - "KnobPilot wire protocol"
Cohesion: 0.06
Nodes (28): Adding a page, Steps, The page kit (`kp_*`), The table entry (`page_def_t`), Battery: where it goes (#20, #22), Behaviour on the battery, Measuring, Not done (+20 more)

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

### Community 62 - "test_linux_parsers.py"
Cohesion: 0.20
Nodes (6): parse_upower(), match_app(), parse_notify(), test_notify_parse(), test_upower_charging_states(), test_upower_peripheral_battery()

### Community 67 - "typing"
Cohesion: 0.15
Nodes (3): Injector, status(), trusted()

### Community 69 - "time"
Cohesion: 0.19
Nodes (13): cmd_power(), _time_now(), _append(), format_live(), format_report(), load(), mark(), report() (+5 more)

### Community 70 - "battery_log.py"
Cohesion: 0.11
Nodes (12): BatteryLog, _cable_time(), _dur(), format_report(), report(), _steps(), write_external(), _k() (+4 more)

### Community 76 - "firmware/main/main.c"
Cohesion: 0.07
Nodes (18): battery_init(), flush_guard_cb(), knob_init(), app_main(), deep_sleep(), on_host_msg(), on_knob(), report_last_panic() (+10 more)

### Community 79 - "Issue #6 — Game Modu · tasarım özeti"
Cohesion: 0.25
Nodes (7): Issue #6 — Game Modu · tasarım özeti, Kullanıcı geri bildirimi (Tur 2 sonrası), Puanlar (akış puanı · görev ortalaması, 1–5), Uygulama notları, Uygulamada yapılacak cila (Tur 2 bulgularından), Yönler, Öneri: v1 Üst kat

### Community 80 - "ui_on_host_msg"
Cohesion: 0.16
Nodes (31): Host → knob, anim_bright_cb(), art_begin(), art_chunk(), art_end(), art_fade_in(), art_xfade_done(), ask_find() (+23 more)

### Community 83 - "pwr_count"
Cohesion: 0.22
Nodes (6): sample_cb(), proto_push_line(), pwr_count(), lv_touch_read_cb(), touch_read(), touch_read_cb()

### Community 89 - "parse_sonora_queue"
Cohesion: 0.40
Nodes (3): parse_sonora_queue(), queue(), test_sonora_queue_parse()

### Community 90 - "parse_pactl_sinks"
Cohesion: 0.33
Nodes (4): audio_outputs(), parse_pactl_sinks(), sink_label(), test_pactl_sinks()

### Community 93 - "now_playing"
Cohesion: 0.50
Nodes (5): now_playing(), parse_players(), pick_player(), _rank(), test_player_pick_prefers_music_over_browser()

## Knowledge Gaps
- **2 isolated node(s):** `PATH`, `knobpilot`
  These have ≤1 connection - possible missing edges or undocumented components. (Counts symbols only; 625 node(s) total have ≤1 connection when file, concept and rationale nodes are included.)
- **43 thin communities (<3 nodes) omitted from report** — run `graphify query` to explore isolated nodes.

## Suggested Questions
_Questions this graph is uniquely positioned to answer:_

- **Why does `esp_restart()` connect `_hypr_window` to `power_task`, `sim_main.c`?**
  _High betweenness centrality (0.048) - this node is a cross-community bridge._
- **Are the 10 inferred relationships involving `ui_on_host_msg()` (e.g. with `on_host_msg()` and `proto_sendf()`) actually correct?**
  _`ui_on_host_msg()` has 10 INFERRED edges - model-reasoned connections that need verification._
- **What connects `PATH`, `knobpilot` to the rest of the system?**
  _2 weakly-connected nodes found - possible documentation gaps or missing edges._
- **Should `issue-9/tools/gen.py` be split into smaller, more focused modules?**
  _Cohesion score 0.07587719298245614 - nodes in this community are weakly interconnected._
- **Should `on_theme` be split into smaller, more focused modules?**
  _Cohesion score 0.11904761904761904 - nodes in this community are weakly interconnected._
- **Should `sim_main.c` be split into smaller, more focused modules?**
  _Cohesion score 0.0821256038647343 - nodes in this community are weakly interconnected._
- **Should `resources` be split into smaller, more focused modules?**
  _Cohesion score 0.047619047619047616 - nodes in this community are weakly interconnected._