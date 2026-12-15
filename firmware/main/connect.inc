// ---------- wake from deep sleep: the connection ring (#29) ----------
// A wake is a reboot, so instead of the boot animation a full-screen ring says where the link is:
// three slices (radio, computer, data), filled only from what the knob really knows. It sits outside the
// display styles. It stays until a computer is there (#31): without one the knob has nothing to do. A tap
// switches the radio (Wi-Fi <-> Bluetooth) and keeps that choice. Only on the battery does it give up
// after a minute (so the knob can sleep); Home then carries a badge that brings the ring back.
#define CN_WAKE_MS     400        // "Waking up" (the Wi-Fi settings are loading meanwhile)
#define CN_TURN_MS     500        // the turn that woke the knob may go on this long without a remark
#define CN_NOTE_MS     1200       // "Not ready yet" after a turn
#define CN_SKIP_MS     2000       // "tap to skip" from here on
#define CN_ERR_MS      8000       // the slice we are stuck on turns red...
#define CN_ERR_MIN_MS  3000       // ...but never right after it started
#define CN_DIM_MS      20000      // then the screen dims and the animation stops (battery)
#define CN_GIVEUP_MS   60000      // on the battery: then the knob goes its normal idle way (badge on Home)
#define CN_READY_MS    400
#define CN_D           344
#define CN_SPAN        108        // degrees of one slice
#define CN_DOT         36         // the travelling light

typedef enum { CN_WAKING, CN_WIFI, CN_FIND, CN_SYNC, CN_READY, CN_NOWIFI } cn_stage_t;
typedef enum { CN_I_NONE, CN_I_POWER, CN_I_WIFI, CN_I_PC, CN_I_USB, CN_I_CHECK, CN_I_TURN, CN_I_BT } cn_icon_t;

static const int16_t CN_A0[3] = {276, 36, 156};   // slice starts, LVGL angles: top right, bottom, top left
static lv_obj_t *s_cn, *s_cn_arc[3], *s_cn_icon, *s_cn_title, *s_cn_sub, *s_cn_step, *s_cn_hint;
static lv_obj_t *s_cn_wifi[2], *s_cn_badge, *s_cn_badge_lbl;
static lv_timer_t *s_cn_timer;
static cn_stage_t s_cn_stage;
static cn_icon_t s_cn_icon_kind;
static uint32_t s_cn_t0, s_cn_stage_t0, s_cn_note_t0;
static int s_cn_bright;           // brightness to give back after the 20 s dim (0 = not dimmed)
static bool s_cn_woke;            // this boot is a wake: the ring reports the link, not a toast
static bool s_cn_data;            // a "state" from the computer arrived
static char s_cn_host[64];        // computer name from its "hello" (a hostname label: 63 at most)

static bool cn_active(void) { return s_cn != NULL; }

// Something to connect to (#31): a saved network or a paired computer. Without one the ring has nothing to
// wait for, so it does not show.
static bool cn_possible(void) { return link_mgr_can(RADIO_WIFI) || link_mgr_can(RADIO_BLE); }

static cn_stage_t cn_probe(void)
{
    if (s_cn_data) return CN_READY;
    if (proto_host_alive()) return CN_SYNC;
    if (proto_usb_plugged()) return CN_FIND;
    radio_t r = link_mgr_radio();
    if (r == RADIO_BLE) return CN_FIND;   // advertising: the computer's Bluetooth has to find us
    if (!wifi_link_ssid()[0]) return link_mgr_can(RADIO_BLE) ? CN_FIND : CN_NOWIFI;
    const char *w = wifi_link_state();
    return strcmp(w, "up") == 0 || strcmp(w, "linked") == 0 ? CN_FIND : CN_WIFI;
}

static lv_obj_t *cn_arc(lv_obj_t *parent, int d, int w, int a0, int a1)
{
    lv_obj_t *a = lv_arc_create(parent);
    lv_obj_remove_style(a, NULL, LV_PART_KNOB);
    lv_obj_remove_flag(a, LV_OBJ_FLAG_CLICKABLE);
    lv_obj_set_size(a, d, d);
    lv_arc_set_bg_angles(a, a0, a1);
    lv_obj_set_style_arc_width(a, w, LV_PART_MAIN);
    lv_obj_set_style_arc_width(a, w, LV_PART_INDICATOR);
    lv_obj_set_style_arc_rounded(a, true, LV_PART_MAIN);
    lv_obj_set_style_arc_rounded(a, true, LV_PART_INDICATOR);
    lv_obj_set_style_arc_opa(a, LV_OPA_TRANSP, LV_PART_INDICATOR);
    return a;
}

static void cn_line(const lv_point_precise_t *pts, int n, lv_color_t c)
{
    lv_obj_t *l = lv_line_create(s_cn_icon);
    lv_line_set_points(l, pts, n);
    lv_obj_set_style_line_width(l, 6, 0);
    lv_obj_set_style_line_rounded(l, true, 0);
    lv_obj_set_style_line_color(l, c, 0);
}

// The centre picture, in a 100 x 80 box.
static void cn_icon(cn_icon_t kind, lv_color_t c)
{
    static const lv_point_precise_t stem[2] = {{50, 6}, {50, 36}}, neck[2] = {{50, 54}, {50, 66}},
                                    foot[2] = {{36, 66}, {64, 66}}, tick[3] = {{20, 40}, {40, 60}, {80, 18}};
    lv_obj_clean(s_cn_icon);
    s_cn_wifi[0] = s_cn_wifi[1] = NULL;
    s_cn_icon_kind = kind;
    if (kind == CN_I_POWER) {
        lv_obj_t *a = cn_arc(s_cn_icon, 64, 6, 300, 240);
        lv_obj_set_style_arc_color(a, c, LV_PART_MAIN);
        lv_obj_set_pos(a, 18, 10);
        cn_line(stem, 2, c);
    } else if (kind == CN_I_WIFI) {
        for (int i = 0; i < 2; i++) {
            int d = i ? 100 : 56;
            s_cn_wifi[i] = cn_arc(s_cn_icon, d, 6, 228, 312);
            lv_obj_set_style_arc_color(s_cn_wifi[i], c, LV_PART_MAIN);
            lv_obj_set_pos(s_cn_wifi[i], 50 - d / 2, 62 - d / 2);
        }
        lv_obj_t *dot = plain(s_cn_icon, 13, 13);
        lv_obj_set_style_radius(dot, LV_RADIUS_CIRCLE, 0);
        lv_obj_set_style_bg_color(dot, c, 0);
        lv_obj_set_style_bg_opa(dot, LV_OPA_COVER, 0);
        lv_obj_set_pos(dot, 44, 56);
    } else if (kind == CN_I_PC) {
        lv_obj_t *r = plain(s_cn_icon, 70, 48);
        lv_obj_set_pos(r, 15, 8);
        lv_obj_set_style_radius(r, 8, 0);
        lv_obj_set_style_border_width(r, 6, 0);
        lv_obj_set_style_border_color(r, c, 0);
        cn_line(neck, 2, c);
        cn_line(foot, 2, c);
    } else if (kind == CN_I_CHECK) {
        cn_line(tick, 3, c);
    } else {
        lv_obj_t *l = label(s_cn_icon, &lv_font_montserrat_48, c, kind == CN_I_USB ? LV_SYMBOL_USB
                                                                 : kind == CN_I_BT ? LV_SYMBOL_BLUETOOTH : LV_SYMBOL_REFRESH);
        lv_obj_center(l);
    }
}

static lv_obj_t *cn_text(const lv_font_t *f, lv_color_t c, int y, int w)
{
    lv_obj_t *l = label(s_cn, f, c, "");
    lv_obj_set_width(l, w);
    lv_label_set_long_mode(l, LV_LABEL_LONG_DOT);
    lv_obj_set_height(l, lv_font_get_line_height(f));
    lv_obj_set_style_text_align(l, LV_TEXT_ALIGN_CENTER, 0);
    lv_obj_align(l, LV_ALIGN_CENTER, 0, y);
    return l;
}

static void cn_set(lv_obj_t *l, const char *s)   // no redraw when nothing changed
{
    if (strcmp(lv_label_get_text(l), s) != 0) lv_label_set_text(l, s);
}

static void cn_wake_screen(void)
{
    if (!s_cn_bright) return;
    bright_ramp(s_cn_bright, 250);
    s_cn_bright = 0;
}

static void cn_gone_cb(lv_anim_t *a) { lv_obj_delete((lv_obj_t *)a->var); }

static void cn_grow_cb(void *o, int32_t v)   // the ring widens into Home's arc while it fades
{
    for (int i = 0; i < 3; i++) lv_obj_set_size(lv_obj_get_child((lv_obj_t *)o, i), v, v);
}

static void cn_badge_update(void)
{
    if (!s_cn_badge) return;
    cn_stage_t st = cn_probe();
    cn_set(s_cn_badge_lbl, st == CN_NOWIFI ? "No Wi-Fi saved" : st == CN_WIFI ? "No Wi-Fi · retrying"
                           : link_mgr_radio() == RADIO_BLE ? "Bluetooth · waiting" : "No computer · retrying");
}

// Without a computer Home's media buttons do nothing: they make room for the badge, in any style.
static void cn_buttons(lv_obj_t *o, bool hide)
{
    for (uint32_t i = 0; i < lv_obj_get_child_count(o); i++) {
        lv_obj_t *c = lv_obj_get_child(o, i);
        if (lv_obj_check_type(c, &lv_button_class)) {
            lv_area_t at, home;
            lv_obj_get_coords(c, &at);
            lv_obj_get_coords(lv_obj_get_parent(s_cn_badge), &home);
            if (hide && !lv_obj_has_flag(c, LV_OBJ_FLAG_HIDDEN) && at.y1 - home.y1 > 220) {   // the low row only
                lv_obj_add_flag(c, LV_OBJ_FLAG_HIDDEN | LV_OBJ_FLAG_USER_2);
            } else if (!hide && lv_obj_has_flag(c, LV_OBJ_FLAG_USER_2)) {
                lv_obj_remove_flag(c, LV_OBJ_FLAG_HIDDEN | LV_OBJ_FLAG_USER_2);
            }
        } else {
            cn_buttons(c, hide);
        }
    }
}

static void cn_badge_show(bool on)
{
    lv_obj_update_layout(lv_obj_get_parent(s_cn_badge));
    cn_buttons(lv_obj_get_parent(s_cn_badge), on);
    if (on) lv_obj_remove_flag(s_cn_badge, LV_OBJ_FLAG_HIDDEN);
    else lv_obj_add_flag(s_cn_badge, LV_OBJ_FLAG_HIDDEN);
}

// Home without a computer: say so where the track would be, and do not invent a volume.
static void cn_home(const char *title)
{
    snprintf(s_track, sizeof(s_track), "%s", title);
    s_artist_str[0] = 0;
    if (ST->home_render) {
        ST->home_render();
    } else {
        lv_label_set_text(s_title_lbl, title);
        lv_label_set_text(s_artist_lbl, "");
        home_render_volume();
    }
}

static void cn_close(bool skipped)
{
    if (!s_cn) return;
    cn_wake_screen();
    lv_obj_t *o = s_cn;
    s_cn = NULL;
    lv_obj_remove_flag(o, LV_OBJ_FLAG_CLICKABLE);
    if (s_cn_data) {
        anim_run(o, cn_grow_cb, CN_D, 360, 250, lv_anim_path_ease_out, NULL);
        anim_run(o, anim_opa_cb, LV_OPA_COVER, LV_OPA_TRANSP, 280, lv_anim_path_ease_in, cn_gone_cb);
    } else {
        lv_obj_delete(o);
    }
    s_cn_skipped = skipped && !s_cn_data;
    if (s_cn_skipped) {
        cn_home("Not connected");
        cn_badge_show(true);
        cn_badge_update();
    } else {
        lv_timer_pause(s_cn_timer);
    }
    lv_display_trigger_activity(NULL);
}

static void cn_tick(lv_timer_t *tm)
{
    if (!s_cn) {   // skipped: keep the badge honest until the computer is there
        cn_badge_update();
        return;
    }
    uint32_t t = lv_tick_elaps(s_cn_t0);
    // Linked (cable or radio): the ring has no reason to stay (#31). Nothing to connect to: none either.
    if (!s_cn_data && (proto_host_alive() || proto_usb_alive())) {
        cn_close(false);
        return;
    }
    if (!s_cn_data && !proto_usb_plugged() && !cn_possible()) {
        cn_close(true);
        return;
    }
    cn_stage_t st = t < CN_WAKE_MS && !s_cn_data ? CN_WAKING : cn_probe();
    if (st != s_cn_stage) {
        s_cn_stage = st;
        s_cn_stage_t0 = lv_tick_get();
        if (st == CN_READY) {
            cn_wake_screen();
            haptic_play(HAPTIC_CLICK);
        }
    }
    uint32_t in_stage = lv_tick_elaps(s_cn_stage_t0);
    if (st == CN_READY && in_stage >= CN_READY_MS) {
        cn_close(false);
        return;
    }
    if (st != CN_READY && t >= CN_GIVEUP_MS && !s_kb_ext) {   // on the cable/charger it never gives up
        display_set_brightness(s_cn_bright ? s_cn_bright : display_get_brightness());
        s_cn_bright = 0;
        cn_close(true);
        idle_show();
        return;
    }
    bool err = (st == CN_WIFI || st == CN_FIND) && t >= CN_ERR_MS && in_stage >= CN_ERR_MIN_MS;
    bool still = t >= CN_DIM_MS;
    bool note = s_cn_note_t0 && lv_tick_elaps(s_cn_note_t0) < CN_NOTE_MS && st != CN_READY;
    bool usb = proto_usb_plugged();
    bool ble = !usb && link_mgr_radio() == RADIO_BLE;
    // The other radio, if it could run: a tap switches to it (#31).
    radio_t alt = link_mgr_radio() == RADIO_BLE ? RADIO_WIFI : RADIO_BLE;
    bool can_alt = !usb && st != CN_NOWIFI && link_mgr_can(alt);
    if (still && !s_cn_bright && st != CN_READY && !note) {
        s_cn_bright = display_get_brightness();
        bright_ramp(s_cn_bright / 3 > 10 ? s_cn_bright / 3 : 10, 1000);
    }

    // ring: done slices green, the current one a dim blue with a light running along it, red when stuck
    int cur = st == CN_WIFI || st == CN_NOWIFI ? 0 : st == CN_FIND ? 1 : st == CN_SYNC ? 2 : -1;
    for (int i = 0; i < 3; i++) {
        bool done = st == CN_READY || i < cur;
        if (i == 0 && st == CN_FIND && usb) done = false;   // on the cable the radio was never needed
        bool on = i == cur, bad = on && (err || st == CN_NOWIFI), run = on && !bad;
        lv_color_t c = done ? C_GREEN : bad ? C_RED : run ? C_BLUE : C_TRACK;
        lv_obj_set_style_arc_color(s_cn_arc[i], c, LV_PART_MAIN);
        lv_obj_set_style_arc_opa(s_cn_arc[i], run && !still ? LV_OPA_40 : LV_OPA_COVER, LV_PART_MAIN);
        lv_obj_set_style_arc_color(s_cn_arc[i], C_BLUE, LV_PART_INDICATOR);
        lv_obj_set_style_arc_opa(s_cn_arc[i], run && !still ? LV_OPA_COVER : LV_OPA_TRANSP, LV_PART_INDICATOR);
        if (run && !still) {
            int a = CN_A0[i] + (int)(t % 1100) * (CN_SPAN - CN_DOT) / 1100;
            lv_arc_set_angles(s_cn_arc[i], a % 360, (a + CN_DOT) % 360);
        }
    }

    cn_icon_t icon = CN_I_POWER;
    lv_color_t col = C_TEXT;
    char sub[64] = "";
    const char *title = "Waking up", *hint = "";
    switch (st) {
    case CN_WAKING: {
        battery_state_t b = battery_state();
        if (b.pct >= 0) snprintf(sub, sizeof(sub), "Battery %d%%", b.pct);
        break;
    }
    case CN_WIFI:
        icon = CN_I_WIFI;
        col = err ? C_RED : C_BLUE;
        title = err ? "Wi-Fi not found" : "Joining Wi-Fi";
        snprintf(sub, sizeof(sub), "%s", wifi_link_ssid());
        break;
    case CN_FIND:
        icon = usb && !err ? CN_I_USB : ble && !err ? CN_I_BT : CN_I_PC;
        col = err ? C_RED : C_BLUE;
        title = err ? "No computer" : "Finding computer";
        if (err) snprintf(sub, sizeof(sub), "PC on? KnobPilot running?");
        else if (usb) snprintf(sub, sizeof(sub), "over USB");
        else if (ble) snprintf(sub, sizeof(sub), "over Bluetooth");
        else snprintf(sub, sizeof(sub), "on %s", wifi_link_ssid());
        break;
    case CN_SYNC:
        icon = CN_I_PC;
        title = "Syncing";
        snprintf(sub, sizeof(sub), "%s", s_cn_host);
        break;
    case CN_READY:
        icon = CN_I_CHECK;
        col = C_GREEN;
        title = "Ready";
        snprintf(sub, sizeof(sub), "%s", s_cn_host);
        break;
    case CN_NOWIFI:
        icon = CN_I_WIFI;
        col = C_DIM;
        title = "No Wi-Fi saved";
        snprintf(sub, sizeof(sub), "plug in the USB cable");
        break;
    }
    if (st != CN_READY && t >= CN_SKIP_MS) {
        if (can_alt) hint = alt == RADIO_BLE ? "tap: use Bluetooth" : "tap: use Wi-Fi";
        else if (err) hint = "retrying";
    }
    if (note) {
        icon = CN_I_TURN;
        col = C_AMBER;
        title = "Not ready yet";
        snprintf(sub, sizeof(sub), "volume unchanged");
    }
    // redrawn only on a change: the colour is part of it
    static lv_color_t last_col;
    if (icon != s_cn_icon_kind || !lv_color_eq(col, last_col)) {
        cn_icon(icon, col);
        last_col = col;
    }
    if (s_cn_wifi[0]) {   // the Wi-Fi arcs light one after the other while joining
        int step = st == CN_WIFI && !err && !still ? (int)(t / 300 % 3) : 2;
        for (int i = 0; i < 2; i++) lv_obj_set_style_arc_opa(s_cn_wifi[i], step > i ? LV_OPA_COVER : LV_OPA_30, LV_PART_MAIN);
    }
    cn_set(s_cn_title, title);
    cn_set(s_cn_sub, sub);
    char step[12] = "";
    if (cur >= 0 && st != CN_NOWIFI && !note) snprintf(step, sizeof(step), "%d of 3", cur + 1);
    cn_set(s_cn_step, step);
    cn_set(s_cn_hint, hint);
    lv_timer_set_period(tm, still ? 250 : 33);
}

static void cn_tap_cb(lv_event_t *e)
{
    if (s_cn_stage == CN_READY) return;
    if (s_cn_bright) {   // dimmed: the first touch only lights it
        cn_wake_screen();
        s_cn_t0 = lv_tick_get() - CN_ERR_MS;
        return;
    }
    if (lv_tick_elaps(s_cn_t0) < CN_SKIP_MS || proto_usb_plugged()) return;
    // Switch the radio and keep that choice (#31); the ring stays: there is still no computer.
    radio_t alt = link_mgr_radio() == RADIO_BLE ? RADIO_WIFI : RADIO_BLE;
    if (cn_probe() == CN_NOWIFI || !link_mgr_can(alt)) return;
    haptic_play(HAPTIC_CLICK);
    link_mgr_prefer(alt);
    s_cn_t0 = s_cn_stage_t0 = lv_tick_get() - CN_SKIP_MS;   // fresh error timer, hint stays
}

// wake: from deep sleep (starts at "Waking up"); otherwise reopened from the badge.
static void cn_open(bool wake)
{
    if (s_cn) return;
    if (proto_host_alive() || proto_usb_alive() || (!proto_usb_plugged() && !cn_possible())) return;
    lv_display_trigger_activity(NULL);
    s_cn_data = s_cn_skipped = false;
    s_cn_t0 = s_cn_stage_t0 = lv_tick_get() - (wake ? 0 : CN_WAKE_MS);
    s_cn_note_t0 = 0;
    s_cn_stage = CN_WAKING;
    if (wake) {
        s_vol = 0;
        s_vol_known = false;
    }
    cn_badge_show(false);
    s_cn = plain(lv_layer_top(), 360, 360);
    lv_obj_set_style_bg_color(s_cn, C_BG, 0);
    lv_obj_set_style_bg_opa(s_cn, LV_OPA_COVER, 0);
    lv_obj_add_flag(s_cn, LV_OBJ_FLAG_CLICKABLE);
    lv_obj_add_event_cb(s_cn, cn_tap_cb, LV_EVENT_CLICKED, NULL);
    for (int i = 0; i < 3; i++) {   // the first three children: cn_grow_cb
        s_cn_arc[i] = cn_arc(s_cn, CN_D, 10, CN_A0[i], (CN_A0[i] + CN_SPAN) % 360);
        lv_obj_center(s_cn_arc[i]);
    }
    s_cn_icon = plain(s_cn, 100, 80);
    lv_obj_align(s_cn_icon, LV_ALIGN_CENTER, 0, -55);
    s_cn_icon_kind = CN_I_NONE;
    s_cn_title = cn_text(&kp_font_20, C_TEXT, 12, 270);
    s_cn_sub = cn_text(&kp_font_16, C_DIM, 42, 260);
    s_cn_step = cn_text(&kp_font_14, C_DIM, 74, 100);
    s_cn_hint = cn_text(&kp_font_14, C_DIM, 108, 190);
    lv_timer_resume(s_cn_timer);
    lv_timer_set_period(s_cn_timer, 33);
    cn_tick(s_cn_timer);
}

// A turn while connecting changes nothing and says so. False: the ring is out of the way (ready).
static bool cn_knob(void)
{
    if (s_cn) {
        if (s_cn_stage == CN_READY) return false;
        cn_wake_screen();
        if (lv_tick_elaps(s_cn_t0) >= CN_TURN_MS) {
            if (!s_cn_note_t0 || lv_tick_elaps(s_cn_note_t0) >= CN_NOTE_MS) haptic_play(HAPTIC_TICK);
            s_cn_note_t0 = lv_tick_get();
        }
        return true;
    }
    return s_cn_skipped && s_page == PG_HOME;   // no computer: no volume to move
}

// The computer's state arrived: the wake is over.
static void cn_data(void)
{
    s_cn_data = true;
    if (!s_cn_skipped) return;
    s_cn_skipped = false;
    cn_badge_show(false);
    lv_timer_pause(s_cn_timer);
}

static void cn_badge_cb(lv_event_t *e)
{
    haptic_play(HAPTIC_CLICK);
    cn_open(false);
}

static void build_connect(lv_obj_t *home)
{
    s_cn_badge = lv_obj_create(home);   // not an lv_button: cn_buttons() would hide it too
    lv_obj_remove_style_all(s_cn_badge);
    lv_obj_remove_flag(s_cn_badge, LV_OBJ_FLAG_SCROLLABLE);
    lv_obj_set_size(s_cn_badge, 208, 34);
    // Each style's free strip below its title (Halo, Headline, Bento, Dot Matrix, Hi-Fi, Tuner, Orbit): clear of
    // Halo's arc ends, Headline's rule and Tuner's inner circle.
    static const int16_t badge_y[STYLE_COUNT] = {86, 121, 112, 112, 112, 92, 112};
    lv_obj_align(s_cn_badge, LV_ALIGN_CENTER, 0, badge_y[s_style]);
    lv_obj_set_style_outline_width(s_cn_badge, 4, 0);   // cuts Orbit's ring, as its planets do
    lv_obj_set_style_outline_color(s_cn_badge, C_BG, 0);
    lv_obj_set_style_radius(s_cn_badge, 17, 0);
    lv_obj_set_style_bg_color(s_cn_badge, C_SURF2, 0);
    lv_obj_set_style_bg_opa(s_cn_badge, LV_OPA_COVER, 0);
    lv_obj_set_ext_click_area(s_cn_badge, 8);
    lv_obj_add_event_cb(s_cn_badge, cn_badge_cb, LV_EVENT_SHORT_CLICKED, NULL);
    lv_obj_t *dot = plain(s_cn_badge, 8, 8);
    lv_obj_set_style_radius(dot, LV_RADIUS_CIRCLE, 0);
    lv_obj_set_style_bg_color(dot, C_AMBER, 0);
    lv_obj_set_style_bg_opa(dot, LV_OPA_COVER, 0);
    lv_obj_align(dot, LV_ALIGN_LEFT_MID, 14, 0);
    s_cn_badge_lbl = label(s_cn_badge, &kp_font_14, C_TEXT, "");
    lv_obj_set_width(s_cn_badge_lbl, 168);   // right of the dot, 12 px inside the pill's end
    lv_obj_set_height(s_cn_badge_lbl, lv_font_get_line_height(&kp_font_14));
    lv_label_set_long_mode(s_cn_badge_lbl, LV_LABEL_LONG_DOT);
    lv_obj_set_style_text_align(s_cn_badge_lbl, LV_TEXT_ALIGN_CENTER, 0);
    lv_obj_align(s_cn_badge_lbl, LV_ALIGN_CENTER, 8, 0);
    lv_obj_add_flag(s_cn_badge, LV_OBJ_FLAG_HIDDEN);
    s_cn_timer = lv_timer_create(cn_tick, 500, NULL);
    lv_timer_pause(s_cn_timer);
}
