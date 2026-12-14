# Issue #29 — Uykudan kalkma · tasarım özeti

## Puanlar (tek tur, kör inceleyici: claude)

| Yön | Akış | T1 | T2 | T3 | T4 | T5 | T6 | Görev ort. | Engel / önemli |
|---|---|---|---|---|---|---|---|---|---|
| v1 Halka | **3,5** | 5 | 3 | 3 | 4 | 3 | 4 | **3,7** | 0 / 5 |
| v2 Köprü | 3 | 4 | 2 | 3 | 4 | 3 | 4 | 3,3 | 0 / 9 |
| v3 Uyanan Home | 3 | 4 | 2 | 3 | 4 | 3 | 5 | 3,5 | 0 / 8 |

- **v1 Halka:** aşamalar en açık okunan yön; tam ekran olduğu için 7 çizim stilinden bağımsız, tek kez yazılır.
- **v2 Köprü:** sorunun hangi tarafta olduğunu iyi gösteriyor, ama kaç aşama kaldığı okunmuyor; yeşil hata ekranında da geçiyor.
- **v3 Uyanan Home:** bağlanınca geçişi en iyi olan; ama durum küçük rozette kalıyor, yer tutucular yanıltıyor ve 7 stilin her birinde ayrıca yapılmalı.

**Öneri: v1 Halka.**

## Uygulamada yapılacak cila (inceleme bulguları; ekranlara henüz işlenmedi)
1. Halkanın altında aşama sırası yazıyla: "1 of 3 / 2 of 3 / 3 of 3". Aktif dilim tamamen soluk mavi, üstünde gezen ışık (yüzde gibi okunmasın).
2. "tap to skip" yalnız hata ekranlarında değil, 2 sn'yi aşan her bağlanmada aynı yerde.
3. Bilgisayar yoksa 8. saniyeden itibaren tek sabit mesaj: "No computer" / "PC on? KnobPilot running?". Kırmızı ve "retrying" kalır; 20. saniyede yalnız ekran kısılır.
4. Atlanmış Home'da rozet nedeni aynı sözcüklerle söyler ("No computer · retrying"), "Waiting for music" yerine "Not connected". Rozete dokununca halka geri gelir.
5. "Ready" altındaki süre yazısı kalkar; "Ready" göründüğü an çevirme sese uygulanır.
6. Çevirme uyarısında güç düğmesine benzeyen simge yerine çevirme okları. USB'de başlık "Finding computer" / "over USB", Wi-Fi dilimi yeşil sayılmaz.
7. Ağ adı 32 karaktere kadar olabilir: sabit genişlik + "…".

## Hızlandırma (tasarımdan bağımsız, her yönde aynı)
Süreler koddan tahmindir, cihazda ölçülmedi.
- **Açılış animasyonu:** yalnız gerçek açılışta (güç ver / kapat-aç). Derin uykudan uyanışta ve kablo için zamanlayıcıyla uyanışta atlanır (`ui_init`, uyanma nedeni). Bağlantıyı geciktirmiyor ama ekranı ~4 sn kaplıyor.
- **Wi-Fi:** son ağın kanal ve BSSID'si uykuda saklanır, tam tarama yapılmadan bağlanılır (olmazsa bugünkü tarama); son IP yeniden kullanılır. Beklenen kazanç ~3–4 sn (`wifi_link.c`).
- **İlk duyuru:** IP alınır alınmaz gönderilir; bugün 2 sn sonra (`server_task`).
- **Daemon:** duyuru gelince 3 sn'lik geri çekilme ve 1,5 sn'lik uyku kesilip hemen bağlanılır (`device.py`). Kazanç 0–4,5 sn.
- Toplam hedef: ~6–10 sn → ~2–3 sn. Uygulamada önce cihazda ölçülmeli.

## Notlar
- "Bu süreçte zaten değişiklik olamayacak" ifadesi "bağlanırken kontroller bir şeyi değiştiremez, ekran tamamen bu duruma ayrılabilir" diye yorumlandı.
- Aşamalar cihazın gerçekten bildiği sinyallere karşılık gelir (Wi-Fi katılıyor, ağda, bilgisayar doğrulandı, veri geldi); uydurma yüzde yok.
- Bilgisayar adı ("ucanpc") bağlanmadan önce gösterilecekse cihazda saklanmalı.
