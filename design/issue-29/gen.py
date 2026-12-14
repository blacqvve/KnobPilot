#!/usr/bin/env python3
"""Generate design/issue-29 screens (static HTML, 1440x900, faces 360x360 1:1)."""
import math, os

OUT = os.path.dirname(os.path.abspath(__file__))
BG, SURF, TRACK, TEXT, DIM, AMBER, BLUE, GREEN, RED = "#0B0B0E", "#1A1A20", "#24242C", "#F2F1EE", "#8C8A93", "#F2B35A", "#6AA8FF", "#3FCF7F", "#F0545C"

CSS = """
@import url('https://fonts.googleapis.com/css2?family=Montserrat:wght@500;600;700&display=swap');
*{box-sizing:border-box;margin:0;padding:0}
body{width:1440px;height:900px;background:#E9E7E2;font-family:Montserrat,Helvetica,Arial,sans-serif;color:#1d1c22;overflow:hidden}
.top{height:54px;padding:16px 40px 0;display:flex;align-items:baseline;gap:16px;white-space:nowrap}
.top h1{font-size:22px}.top p{font-size:14px;color:#55535c}
.grid{display:grid;grid-template-columns:repeat(3,480px);grid-auto-rows:422px}
.cell{display:flex;flex-direction:column;align-items:center}
.face{position:relative;width:360px;height:360px;border-radius:50%;overflow:hidden;background:#0B0B0E;color:#F2F1EE;box-shadow:0 0 0 4px #3a3a42}
.face div,.face svg{position:absolute}
.face svg{left:0;top:0}
.cap{margin-top:9px;width:440px;text-align:center;font-size:13px;line-height:1.35;color:#4a4852}
.cap b{color:#1d1c22;display:block;font-size:14px}
.c{transform:translate(-50%,-50%);white-space:nowrap}
"""

def T(y, text, size=14, color=TEXT, weight=600, x=180, extra=""):
    return f'<div class="c" style="left:{x}px;top:{y}px;font-size:{size}px;color:{color};font-weight:{weight};{extra}">{text}</div>'

def pt(r, a, cx=180, cy=180):
    t = math.radians(a)
    return cx + r * math.cos(t), cy + r * math.sin(t)

def arc(r, w, col, a0, a1, extra="", cx=180, cy=180):
    x0, y0 = pt(r, a0, cx, cy); x1, y1 = pt(r, a1, cx, cy)
    return (f'<path d="M{x0:.1f} {y0:.1f}A{r} {r} 0 {1 if (a1-a0)%360>180 else 0} 1 {x1:.1f} {y1:.1f}" '
            f'stroke="{col}" stroke-width="{w}" fill="none" stroke-linecap="round" {extra}/>')

def svg(body):
    return f'<svg width="360" height="360" viewBox="0 0 360 360">{body}</svg>'

def icon(kind, x, y, col, s=1.0):
    g = f'<g transform="translate({x} {y}) scale({s})" stroke="{col}" stroke-width="4" fill="none" stroke-linecap="round" stroke-linejoin="round">'
    d = {
        "wifi": f'<path d="M-22 -8Q0 -28 22 -8"/><path d="M-13 3Q0 -9 13 3"/><circle cx="0" cy="13" r="3" fill="{col}"/>',
        "pc": '<rect x="-24" y="-18" width="48" height="30" rx="4"/><path d="M-10 22H10M0 12V22"/>',
        "knob": f'<circle r="20"/><path d="M0 -20V-8"/>',
        "check": '<path d="M-20 0L-6 14L22 -14"/>',
        "usb": '<path d="M0 -24V18M-12 -6V2L0 10M12 -12V-4L0 4"/><circle cy="22" r="4"/>',
        "bang": f'<path d="M0 -18V4"/><circle cy="17" r="2" fill="{col}"/>',
    }[kind]
    return g + d + "</g>"

# ---------- v1: ring ----------
def ring(states, center, title, sub, hint="", tcol=TEXT):
    """states: three of done|active|todo|fail for Wi-Fi, computer, data."""
    s = ""
    for i, st in enumerate(states):
        a0 = -90 + i * 120 + 6; a1 = a0 + 108
        col = {"done": GREEN, "active": TRACK, "todo": TRACK, "fail": RED}[st]
        s += arc(166, 10, col, a0, a1)
        if st == "active":   # comet sweeping inside the segment
            s += arc(166, 10, BLUE, a0 + 30, a0 + 46, 'opacity=".3"') + arc(166, 10, BLUE, a0 + 46, a0 + 82)
    s += icon(center[0], 180, 124, center[1], 1.35)
    h = svg(s) + T(196, title, 22, tcol) + T(228, sub, 16, DIM, 500)
    if hint:
        h += T(286, hint, 14, DIM, 500)
    return h

# ---------- v2: bridge ----------
def bridge(link, pc, knob, title, sub, hint="", tcol=TEXT, waves=0, top="ucanpc"):
    """link: none|dots|half|solid|broken; dots travel knob (bottom) -> computer (top)."""
    s = f'<circle cx="180" cy="82" r="36" fill="{SURF}"/>' + icon("pc", 180, 80, pc, .8)
    s += f'<circle cx="180" cy="278" r="36" fill="{SURF}"/>' + icon("knob", 180, 278, knob, .9)
    for i in range(waves):
        s += arc(44 + i * 10, 3, BLUE, 205, 335, f'opacity="{.8 - i*.25}"', 180, 278)
    if link == "solid":
        s += f'<path d="M180 124V142" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/><path d="M180 218V236" stroke="{GREEN}" stroke-width="5" stroke-linecap="round"/>'
    elif link == "broken":
        s += f'<path d="M171 124l18 16M189 124l-18 16" stroke="{RED}" stroke-width="4" stroke-linecap="round"/>'
    elif link in ("dots", "half"):
        for k, y in enumerate((230, 218, 140, 128)):
            on = link == "dots" or y > 180
            s += f'<circle cx="180" cy="{y}" r="4" fill="{BLUE}" opacity="{(1-.2*k) if on else .2}"/>'
    h = svg(s) + T(167, title, 22, tcol) + T(197, sub, 15, DIM, 500) + T(34, top, 14, DIM, 500)
    if hint:
        h += T(333, hint, 13, DIM, 500)
    return h

# ---------- v3: waking home ----------
def home(level, pill, pcol, spin=True, vol="--", song="", art="", note="", ring_col=TRACK):
    """level: 0 dark .. 1 live. The real Home layout; values arrive as the link comes up."""
    s = arc(166, 12, TRACK, 135, 405)
    if vol != "--":
        s += arc(166, 12, BLUE, 135, 135 + 270 * int(vol) / 100)
    elif spin:
        s += arc(166, 12, pcol, 250, 290)
    o = f"opacity:{.45 + .55 * level:.2f}"
    h = svg(s)
    h += T(118, "VOLUME", 13, DIM, 600, extra=o)
    h += T(170, vol, 64, TEXT if vol != "--" else DIM, 700, extra=o)
    h += T(226, song or "Waiting for music", 16, TEXT if song else DIM, 600, extra=o)
    h += T(248, art, 13, DIM, 500, extra=o)
    dot = f'<span style="display:inline-block;width:8px;height:8px;border-radius:4px;background:{pcol};margin-right:8px"></span>'
    h += (f'<div class="c" style="left:180px;top:292px;background:{SURF};border-radius:17px;padding:8px 14px;font-size:14px;font-weight:600">{dot}{pill}</div>')
    if note:
        h += T(64, note, 14, AMBER, 600)
    return h

def page(title, sub, cells):
    body = "".join(f'<div class="cell"><div class="face">{f}</div><div class="cap"><b>{h}</b>{t}</div></div>' for f, h, t in cells)
    return (f'<!doctype html><html lang="tr"><head><meta charset="utf-8"><title>{title}</title><style>{CSS}</style></head><body>'
            f'<div class="top"><h1>{title}</h1><p>{sub}</p></div><div class="grid">{body}</div></body></html>')

V = {}
# v1
V["v1"] = ("v1 · Halka", {
 "akis": ("Kenar halkası 3 dilim: Wi-Fi · Bilgisayar · Veri. Açılış animasyonu yok.", [
  (ring(("todo","todo","todo"), ("knob", TEXT), "Waking up", "Battery 64%"), "0 sn · Uyanış", "Ekran hemen yanar; üç dilim saat 12'den çizilerek belirir (200 ms)."),
  (ring(("active","todo","todo"), ("wifi", BLUE), "Joining Wi-Fi", "Evim-5G"), "Aşama 1 · Wi-Fi", "Dilimde kuyruklu ışık döner; Wi-Fi simgesinin yayları sırayla yanar."),
  (ring(("done","active","todo"), ("pc", BLUE), "Finding computer", "on Evim-5G"), "Aşama 2 · Bilgisayar", "İlk dilim yeşile dolar, simge monitöre dönüşür."),
  (ring(("done","done","active"), ("pc", TEXT), "Syncing", "ucanpc"), "Aşama 3 · Veri", "Bilgisayar doğrulandı; ses, müzik, bildirimler geliyor."),
  (ring(("done","done","done"), ("check", GREEN), "Ready", "ucanpc · 2.4 s"), "Hazır (400 ms)", "Halka bir kez parlar, büyüyüp Home'un ses yayına dönüşür; hafif titreşim."),
  (ring(("done","active","todo"), ("knob", AMBER), "Not ready yet", "volume unchanged", "tap to skip"), "Bağlanırken çevirme", "Simge 600 ms düğmeye döner, metin açıklar; hiçbir değer değişmez."),
 ]),
 "sorun": ("Takılan dilim kırmızı olur; yazı hangi tarafta sorun olduğunu söyler.", [
  (ring(("fail","todo","todo"), ("wifi", RED), "Wi-Fi not found", "Evim-5G", "retrying · tap to skip"), "Ağ yok (8 sn)", "1. dilim kırmızı. Ağ gelince kendiliğinden devam eder."),
  (ring(("done","fail","todo"), ("pc", RED), "No computer", "is it on and awake?", "retrying · tap to skip"), "Bilgisayar yok (8 sn)", "Wi-Fi yeşil, sorun bilgisayar tarafında: açık mı, uykuda mı?"),
  (ring(("done","fail","todo"), ("pc", AMBER), "Still looking", "start KnobPilot app", "tap to skip"), "20 sn sonra", "Ekran kısılır, animasyon durur (pil)."),
  (ring(("done","active","todo"), ("usb", BLUE), "USB cable", "connecting"), "Kablo takılı", "1. dilim hazır sayılır, simge USB olur."),
  (ring(("fail","todo","todo"), ("wifi", DIM), "No Wi-Fi saved", "plug in the USB cable", "tap to skip", ), "Kayıtlı ağ yok", "Bekletmez, ne yapılacağını söyler."),
  (home(1, "Offline · retrying", AMBER, False, vol="--"), "Dokunup geçince", "Home açılır, değerler boş; alttaki rozet durumu taşır. Bağlanınca kaybolur."),
 ])})
# v2
V["v2"] = ("v2 · Köprü", {
 "akis": ("Altta düğme, üstte bilgisayar: aradaki yol gerçek aşamalarla kurulur.", [
  (bridge("none", DIM, TEXT, "Waking up", "Battery 64%", top="21:47"), "0 sn · Uyanış", "Düğme simgesi alttan yükselir, bilgisayar soluk belirir."),
  (bridge("none", DIM, BLUE, "Joining Wi-Fi", "Evim-5G", waves=3), "Aşama 1 · Wi-Fi", "Düğmeden dalgalar yayılır."),
  (bridge("half", DIM, TEXT, "Finding computer", "on Evim-5G"), "Aşama 2 · Bilgisayar", "Noktalar yukarı doğru akar, bilgisayar henüz soluk."),
  (bridge("dots", TEXT, TEXT, "Syncing", "ses · music · inbox".replace("ses","volume")), "Aşama 3 · Veri", "Bilgisayar yanar; veri noktaları aşağı, düğmeye akar."),
  (bridge("solid", GREEN, GREEN, "Connected", "ucanpc · 2.4 s"), "Hazır (400 ms)", "Çizgi dolar, iki daire birleşip Home'a açılır; hafif titreşim."),
  (bridge("half", DIM, AMBER, "Hold on", "volume unchanged", "tap to skip", AMBER), "Bağlanırken çevirme", "Düğme simgesi döner ama noktalar geri seker; değer değişmez."),
 ]),
 "sorun": ("Kopukluk olduğu yerde gösterilir: düğme yanında (Wi-Fi) ya da bilgisayar yanında.", [
  (bridge("none", DIM, RED, "Wi-Fi not found", "Evim-5G", "retrying · tap to skip"), "Ağ yok (8 sn)", "Alttaki daire kırmızı, dalgalar söner."),
  (bridge("broken", RED, GREEN, "No computer", "is it on and awake?", "retrying · tap to skip"), "Bilgisayar yok (8 sn)", "Kopuk işaret bilgisayar tarafında."),
  (bridge("broken", AMBER, GREEN, "Still looking", "start KnobPilot app", "tap to skip"), "20 sn sonra", "Ekran kısılır, animasyon durur (pil)."),
  (bridge("dots", TEXT, TEXT, "USB cable", "connecting", top="ucanpc"), "Kablo takılı", "Aynı köprü, Wi-Fi aşaması atlanır."),
  (bridge("none", DIM, DIM, "No Wi-Fi saved", "plug in the USB cable", "tap to skip", top="computer"), "Kayıtlı ağ yok", "Bekletmez, ne yapılacağını söyler."),
  (home(1, "Offline · retrying", AMBER, False), "Dokunup geçince", "Home açılır; rozet durumu taşır, bağlanınca kaybolur."),
 ])})
# v3
V["v3"] = ("v3 · Uyanan Home", {
 "akis": ("Ayrı ekran yok: Home hemen gelir, soluk başlar ve bağlandıkça canlanır. Durum alttaki rozette.", [
  (home(.3, "Waking up", DIM, spin=False), "0 sn · Uyanış", "Home iskeleti karanlıktan yükselir; bayat ses değeri gösterilmez."),
  (home(.4, "Joining Wi-Fi…", BLUE), "Aşama 1 · Wi-Fi", "Ses yayında küçük mavi parça döner."),
  (home(.55, "Finding computer…", BLUE), "Aşama 2 · Bilgisayar", "Yazılar biraz belirginleşir."),
  (home(.75, "Syncing…", BLUE, song="Midnight City", art="M83"), "Aşama 3 · Veri", "Parçalar geldikçe yerine oturur."),
  (home(1, "Connected", GREEN, False, vol="62", song="Midnight City", art="M83"), "Hazır", "Yay 0'dan %62'ye süpürür, rozet 1 sn sonra küçülüp kaybolur."),
  (home(.55, "Not ready yet", AMBER), "Bağlanırken çevirme", "Yay yerinde sallanır (sınır hissi), rozet açıklar."),
 ]),
 "sorun": ("Rozet ve yay rengi sorunu söyler; sayfalar her an kaydırılabilir.", [
  (home(.4, "Wi-Fi not found", RED, False, note="Evim-5G"), "Ağ yok (8 sn)", "Üstte ağ adı; yeniden denenir."),
  (home(.4, "No computer · is it on?", RED, False), "Bilgisayar yok (8 sn)", "Wi-Fi sorunsuz, bilgisayar tarafı."),
  (home(.4, "Start KnobPilot app", AMBER, False), "20 sn sonra", "Ekran kısılır, animasyon durur (pil)."),
  (home(.55, "USB · connecting…", BLUE), "Kablo takılı", "Aynı ekran."),
  (home(.4, "No Wi-Fi · plug in USB", DIM, False), "Kayıtlı ağ yok", "Ne yapılacağını söyler."),
  (home(.55, "Finding computer…", BLUE, note="swipe for pages"), "Beklemeden gezme", "Parmak yana: Battery vb. hemen açılır; rozet yalnız Home'da."),
 ])})

for vid, (name, screens) in V.items():
    os.makedirs(f"{OUT}/{vid}", exist_ok=True)
    for scr, (sub, cells) in screens.items():
        with open(f"{OUT}/{vid}/{scr}.html", "w") as f:
            f.write(page(f"{name} — {'bağlanma akışı' if scr == 'akis' else 'sorun durumları'}", sub, cells))
