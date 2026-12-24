# Farmevi Sans 1.300: üretim raporu

Durum: Display 1.100'de onaylandı; **1.300 düzeltmeleri dört ağırlıkta da onay bekliyor.**

## Üretilenler

- Regular 400, Medium 500, Bold 700, Display 800; her biri TTF, OTF ve WOFF2. Her ağırlıkta 172 glif, 175 Unicode karakteri.
- Regular ve Display ayrı ayrı, koordinatlarla sıfırdan çizildi. Medium ve Bold bu iki çizimin arasından yeniden inşa edildi; hazır harfler inceltilip kalınlaştırılmadı.
- Hiçbir font dosyası kaynak, taban veya şablon olarak kullanılmadı; onaylı görsel yalnızca oran ve karakter referansı oldu, üzerinden iz sürülmedi.
- Fontta renk, gölge ve kontur yok. Önizlemede sarı ve kahverengi kaldırıldı; koyu zeminde yazı `#FFFFFF`.

## Tasarım kararları

| Konu | Karar |
|---|---|
| Karakter | Yatay kolların ucu hafif genişler ve eğik kesilir; küçük harf gövdelerinin başı elle oyulmuş gibi eğimlidir |
| Köşeler | Dış köşeler yumuşak, iç köşeler daha keskin (harf içleri kapanmasın diye) |
| Ölçüler | 1000 UPM, büyük harf 700, x yüksekliği 520, satır kutusu +960 / −240 |
| Rakamlar | Dört ağırlıkta da hepsi 616 birim; sayaç değişirken veya kalınlaşırken metin kaymaz |
| Türkçe | ı/i ve I/İ ayrı; fi bitişmesi yok; Ğ, Ü, İ satır kutusuna sığar; â î û da var |
| Kerning | Harf aralarındaki boşluk ölçülerek üretilen sınıf kerning'i |

## Testler

- Font: [test-results.md](test-results.md)
- Önizleme: [preview-test-results.md](preview-test-results.md). Chromium'a her örnek yazıyı hangi fontla çizdiği soruldu.
- Benzerlik: [similarity.md](similarity.md)
- Yapılmadı: gerçek iOS/Android cihaz, Windows/macOS kurulumu, oyun motoru (Unity vb.) içe aktarma.

## 1.300'de düzeltilenler

| Kusur | Düzeltme |
|---|---|
| 1'in çevresi boştu | 1'e taban eklendi. Eski dar 1 `pnum` özelliğiyle duruyor |
| Rakam genişliği ağırlığa göre değişiyordu | Dört ağırlıkta da 616 birim |
| &, @, Â, Î ağır ve sıkışıktı | Kalın ağırlıklarda inceltildi, iç boşluklar açıldı, şapka küçüldü |
| Display küçük boyutta kapanıyordu | a, e, 8 ve & içleri genişletildi, hint eklendi |
| Harf aralığı sıkıydı | Tüm harflerin iki yanı açıldı (Display 5, Regular 2 birim) |
| g ve y kuyrukları genişti | Kısaltıldı |
| Logodaki yapraklı İ yoktu | `ss01` özelliği veya U+E000 karakteriyle eklendi |
| Hinting yoktu | TTF (ttfautohint) ve OTF (otfautohint) hintlendi |
| Benzerlik taraması yapılmamıştı | 105 açık font ailesiyle karşılaştırıldı; kopya düzeyinde yakınlık yok |

## Kalan sınırlar

1. **İsim riski.** Web aramasında "Farmevi" adlı font, oyun veya marka bulunmadı. Ancak ABD'de tescilli **FARMVILLE** oyun markası (kayıt no 3861880, trademark.justia.com) hem isim hem konu olarak yakın. Yayından önce marka vekiline danışın; TÜRKPATENT ve WIPO sorguları yapılmadı.
2. **Benzerlik taraması ticari fontları kapsamaz.**
3. **Küçük boyut.** 10–12 px'te Regular veya Medium kullanın; Display okunur ama yoğundur. 10 px altı önerilmez.
4. **Onaylı görselden bilinçli farklar:** kıvrımlı l ve tabanlı 1.
5. **Gerçek cihaz ve oyun motoru** denemesi bu ortamda yapılamadı.

Telif ve lisans satırları "TOMGE, tüm hakları saklı" olarak yazıldı; metni TOMGE'nin onaylaması gerekir.
