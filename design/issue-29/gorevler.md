# Issue #29 — Uykudan kalkma · görev listesi

## İstek
Uykudan hızlı kalksın; uyanışta açılış animasyonu oynamasın (yalnız kapatıp açınca). Bağlanma süresi kısalsın ve
bu süreçte bağlantı durumunu ve ne yapıldığını anlatan güzel bir animasyon olsun. Bu süreçte zaten hiçbir değişiklik
yapılamaz (bilgisayara bağlı değilken düğme bir şeyi değiştiremez).

## Cihaz bağlamı
- KnobPilot: masa üstü kontrol düğmesi, **360×360 yuvarlak ekran** (ekranlar 1:1 çizildi). Girdi: çevirme (basma yok),
  dokunma, kaydırma, basılı tutma. Ekrandaki yazılar İngilizce.
- Derin uyku yalnız pilde; uyandırma = düğmeyi çevirmek. Uyanış = yeniden başlatma, bağlantı **Wi-Fi** üzerinden
  (kablo takılırsa USB).
- Cihazın gerçekten bildiği aşamalar: Wi-Fi'ye katılıyor → ağda, bilgisayarı bekliyor → bilgisayar doğrulandı →
  veriler geldi (hazır). Ara yüzdeler bilinmez; uydurma ilerleme yüzdesi olmamalı.

## Süre (koddan tahmin, cihazda ölçülmedi)
Bugün: ~4 sn açılış animasyonu ekranı kaplar; bağlantı ~6–10 sn (tam kanal taraması, DHCP, ilk duyuru 2 sn sonra,
bilgisayar tarafında 3–4,5 sn'ye varan yeniden deneme beklemesi). Hedef: ~2–3 sn. Animasyon bu süreyi uzatmaz;
bağlanınca hangi aşamada olursa olsun hemen biter.

## Ortak sahte durum
Kayıtlı ağ "Evim-5G"; bilgisayar "ucanpc"; pil %64; son sayfa Home, ses %62, "Midnight City" — M83 çalıyor. Saat 21:47.
**Başlangıç ekranı:** uykudaki karanlık ekran; kullanıcı düğmeyi çevirdi.

## Görevler
- **T1** Düğmeyi çevirdin: cihazın uyandığını ve şu an ne yaptığını bir bakışta anla.
- **T2** Ne kadar yol kaldığını (kaçıncı aşama) anla.
- **T3** Bilgisayar kapalı / daemon çalışmıyor: sorunun hangi tarafta olduğunu ve ne yapacağını anla.
- **T4** Bağlanırken düğmeyi çevirdin: hiçbir şeyin değişmediğini (ses aynı) anla.
- **T5** Beklemek istemiyorsun (ya da bağlantı gelmeyecek): arayüze geç (ör. Battery sayfasına bak).
- **T6** Bağlantı kuruldu: artık kullanılabilir olduğunu anla ve sesi aç.

## Tık sayısı (uyandıran çevirme dahil değil)

| Görev | Bugün | v1 Halka | v2 Köprü | v3 Uyanan Home |
|---|---|---|---|---|
| T1 Ne oluyor? | 0 (ama 4 sn açılış animasyonu, durum yok) | 0 | 0 | 0 |
| T2 Kaçıncı aşama? | bilinemez | 0 | 0 | 0 |
| T3 Sorun nerede? | 0 ("offline" rozeti, neden yok) | 0 | 0 | 0 |
| T4 Çevirdim, değişti mi? | belirsiz | 0 | 0 | 0 |
| T5 Beklemeden geç | 1 (animasyona dokun) | 1 (dokun) | 1 (dokun) | 1 (kaydır: sayfalar zaten altta) |
| T6 Hazır, sesi aç | 1 (çevir) | 1 (çevir) | 1 (çevir) | 1 (çevir) |
