# KnobPilot playbook

## genel
- Cihazsız doğrulama: `cd host && .venv/bin/python -m pytest -q -p no:cacheprovider`. Ekran için masaüstü sim `make -s -C tools/sim knobsim`; sim gerçek `firmware/main/ui.c` ve stilleri derler.
- Firmware derlemesi bu Mac'te bozuk (`idf.py: not found`). `firmware/build/` ve `firmware/managed_components/` gitignore'da ama sim bunlara dayanıyor (`firmware/build/config/sdkconfig.h`). Silme, fullclean yapma: yeniden üretilemez.
- Elle düzeltilmeyen üretilmiş dosyalar: `firmware/main/themes_builtin.h` (`tools/gen_themes.py`), `firmware/main/cat_frames.c` (`tools/gen_runcat.py`), `firmware/main/fonts/` içindeki st_*.c (`tools/gen_style_fonts.py`), `firmware/main/assets/style_thumbs.c` (`tools/sim/thumbs.sh`).
- Dokunma: `~/.knobpilot/` (gerçek günlük, anahtar, ayar). `install-hooks --apply`, `install-statusline` ve `install-service` herkesin `~/.claude/settings.json`'unu ve launchd'yi değiştirir; yalnız istenirse.
- Fabrika imajı `backup/factory_16MB.bin` (git'te yok); silme, taşıma.
- Daemon kartın seri portunu tutar. Durdurmak tüm Claude oturumlarının onaylarını terminale düşürür, bu yüzden önce sor.

## hata
- Tekrar: host mantığı (pil, link, jog, tema, ayar) için `host/tests/` altına önce kırmızı pytest yaz. Gerçek günlük örneği gerekiyorsa `~/.knobpilot/daemon.log`'dan (ya da daemon'un yazdığı ~/.knobpilot/battery.jsonl'den) satır kopyalayıp teste göm; dosyayı değiştirme.
- Tekrar: ekran hatasını sim'de tekrar et: `tools/sim/run.sh <script>` (host JSON, `knob`, `tap`, `snap`); hazır akışlar için `tools/sim/pages.sh` ve `tools/sim/pages2.sh`.
- Kanıt: firmware uyarıları daemon günlüğüne `fw: W ...` diye düşer (`~/.knobpilot/daemon.log`). Cihazdaki tekrarın kanıtı bu satırlar.
- Yapma: kalıcı cihaz durumunu (NVS: pil yüzdesi, tema, Wi-Fi) unutma. #23 günlük kodda yeniden oynatılınca geçti, ama karttaki eski NVS kaydı yüzünden yeniden açıldı. NVS'e dokunan düzeltmede `Sen:` maddesi zorunlu.
- Yapma: pil eğrisi ya da eşiklerini tahminle değiştirme; ölçülmüş mV değerlerinden türet (#27 iki kez düzeltildi).
- Sen: Linux'a özgü düzeltmeler (jog uinput, Omarchy) Mac'te doğrulanamaz; jog uinput testi burada skip olur.
- Sen: firmware düzeltmesi derlenemediği için kartta denenmeden kapanmaz; issue "Senin testin bekliyor" ile açık kalır.

## ozellik
- Adım: yeni ekran sayfası tablo üzerinden eklenir (`docs/ADDING-A-PAGE.md`). Port sayfalarının örnekleri `firmware/main/ports/` altında, host tarafı `host/knobpilot/ports/` altında.
- Adım: yeni protokol mesajını `docs/PROTOCOL.md`'ye yaz; host ve firmware aynı alan adlarını kullanmalı.
- Kanıt: host tarafında mesajı üreten fonksiyonun pytest'i, ekranda `tools/sim/newpage.sh <sayfa> <veri.jsonl> <en-kotu.jsonl>` sayfası. Fikstürleri `tools/sim/fixtures/` altına koy.
- Yapma: tema renklerini elle yazma. `host/knobpilot/builtin_themes.py`'yi değiştir, sonra `tools/gen_themes.py` çalıştır.
- Sen: host değişikliği launchd'deki çalışan daemon'a ancak yeniden başlatınca geçer (Hangar `knobpilot.daemon` stop/start). Canlı denemeyi kullanıcı onaylar.

## arayuz
- Adım: ekran 360x360 yuvarlak. Kanıt sim PNG'leridir: `tools/sim/pages.sh <stil 0-6> <ad> worst`, `tools/sim/pages2.sh <stil> <ad> worst`, sayfa için `tools/sim/newpage.sh`. Çıktılar `tools/sim/out/` altına düşer; Read ile tek tek bak.
- Adım: elle sim koşularını `timeout 180` ile sar. LVGL assert'i sim'de sonsuz döngüye girer.
- Kanıt: `.hangar/verify`'daki 7 stil duman testi yalnız çökmeyi yakalar, taşmayı ölçmez. ui-fit-reviewer ve PNG incelemesi ayrıca zorunlu.
- Yapma: `scripts/ui-fit-gate.sh` yalnız kendi FILES listesine ve commit'lenmemiş diff'e bakar. `firmware/main/pages.inc`, `firmware/main/ports/` ve host port kodu listede yok, yani kanca sessiz geçer; inceleme yine de yapılır.
- Yapma: `scripts/ui-fit-snap.sh` ve `knobpilot snap` karttaki ESKİ firmware'i gösterir (flash yok). Firmware değişikliğinin kanıtı bunlar değil, sim.
- Yapma: game fikstürleri kartı oyun modunda bırakır; kartta denediysen `knobpilot send '{"t":"game","on":0}'` ile çık.
- Adım: bir stilin Home'unu değiştirdiysen `tools/sim/thumbs.sh` çalıştır (`style_thumbs.c` yeniden üretilir).
- Sen: kartta görünüm ve his; ui-fit-reviewer'ın "derle/flash et" adımı burada koşamaz.

## cihaz
- Adım: `hangar activity` ile bak, sonra `hangar claim "<ne>" --hold usb:303A:1001`. Aynı VID:PID'yi LegacyMultimedia göstergesi de kullanır; doğru portu seç.
- Adım: kart yalnız CH340 (1A86:7523) olarak görünüyorsa USB-C ters takılı; fişi çevirmesini kullanıcıdan iste.
- Kanıt: performans için firmware'in `perf: ... fps, render avg/max` uyarısı ve "frame dropped" satırları `~/.knobpilot/daemon.log` içinde; önce/sonra sayıları yaz (#8, #30).
- Kanıt: kart görüntüsü `host/.venv/bin/knobpilot snap <png>`; durum `knobpilot status`.
- Yapma: flash ve `factory-restore` yalnız kullanıcı onayıyla, Hangar eylemi üzerinden (daemon'u durdurup geri getirir). Bu Mac'te derleme bozuk, eski imaj yazma.
- Yapma: TinyUSB'yi açacak sdkconfig değişikliği yapma.
- Yapma: `knobpilot test ask` kullanıcı karar verene kadar 60 sn bekler; elde knob yoksa koşma.
- Sen: dokunuş, titreşim, uyanma süresi, pil süresi, tearing.

## arastirma
- Kanıt: pil ve güç soruları ölçümle cevaplanır: `host/.venv/bin/knobpilot battery --days N` ve `knobpilot power on|mark "<etiket>"|report`. Kaynakları daemon'un yazdığı ~/.knobpilot/battery.jsonl ve power.jsonl; bu Mac'te henüz yoklar, ölçüm kartın bağlı olduğu makinede yapılır. Örnek: `docs/BATTERY.md`.
- Adım: rakamın kaynağını yaz (günlük aralığı, mark etiketi, firmware commit'i).
- Yapma: `power on` örnekleyiciyi açık bırakma; bitince `power off`.
