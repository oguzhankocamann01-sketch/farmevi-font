# Farmevi Sans 1.200: üretim raporu

Durum: **Display onaylandı** (24 Aralık 2026). **Regular, Medium ve Bold onay bekliyor.**

## Üretilenler

- Regular 400, Medium 500, Bold 700, Display 800; her biri TTF, OTF ve WOFF2. Her ağırlıkta 170 glif, 174 Unicode karakteri.
- Regular ve Display ayrı ayrı, koordinatlarla sıfırdan çizildi. Medium ve Bold bu iki çizimin arasından yeniden inşa edildi; hazır harfler inceltilip kalınlaştırılmadı.
- Onaylı Display harfleri ve genişlikleri 1.100 ile aynı kaldı. Hiçbir font dosyası kaynak, taban veya şablon olarak kullanılmadı; onaylı görsel yalnızca oran ve karakter referansı oldu, üzerinden iz sürülmedi.
- Fontta renk, gölge ve kontur yok. Önizlemede sarı ve kahverengi kaldırıldı; koyu zeminde yazı `#FFFFFF`.

## Tasarım kararları

| Konu | Karar |
|---|---|
| Karakter | Yatay kolların ucu hafif genişler ve eğik kesilir; küçük harf gövdelerinin başı elle oyulmuş gibi eğimlidir |
| Köşeler | Dış köşeler yumuşak, iç köşeler daha keskin (harf içleri kapanmasın diye) |
| Ölçüler | 1000 UPM, büyük harf 700, x yüksekliği 520, satır kutusu +960 / −240 |
| Rakamlar | Bir ağırlık içinde hepsi eşit (Regular 576, Display 616 birim); sayaçlar değişirken metin titremez |
| Türkçe | ı/i ve I/İ ayrı; fi bitişmesi yok; Ğ, Ü, İ satır kutusuna sığar; â î û da var |
| Kerning | Harf aralarındaki boşluk ölçülerek üretilen sınıf kerning'i |

## Testler

- Font: [test-results.md](test-results.md)
- Önizleme: [preview-test-results.md](preview-test-results.md). Chromium'a her örnek yazıyı hangi fontla çizdiği soruldu.
- Yapılmadı: gerçek iOS/Android cihaz, Windows/macOS kurulumu, oyun motoru (Unity vb.) içe aktarma.

## Bilinen kusurlar ve sınırlar

1. **Küçük l onaylı görselden farklı.** I ve ı ile karışmaması için alt kıvrım eklendi (1.100, onaylı değişiklik; dört ağırlıkta da var).
2. **1 rakamının çevresi geniş.** Eşit genişliğin bedeli; "11:11" gibi dizilerde görünür. ₺1, $1, €1 ve £1 için düzeltildi.
3. **Display 12 px altı için uygun değil.** a, e, 8 ve & içleri kapanmaya başlar; bu boyutlarda Regular veya Medium kullanın. 10 px altı hiçbir ağırlıkta önerilmez.
4. **&, @ ve şapkalı harfler** (Â, Î) özellikle Bold ve Display'de alfabenin geri kalanından daha ağır veya sıkışık durur; ikinci turda inceltilebilir.
5. **Referanstan farklar.** Harf aralığı görseldekinden sıkı. g ve y kuyrukları daha geniş. Logodaki yapraklı İ ve eğimli yerleşim fontun parçası değil.
6. **Hinting yok.** Mobilde fark etmez; düşük çözünürlüklü Windows ekranlarında küçük boyutlar biraz yumuşak görünebilir.
7. **Özgünlük.** Çizim özgün, ancak piyasadaki fontlarla benzerlik taraması veya "Farmevi" ad/marka araştırması yapılmadı. Ticari tescilden önce hukuki kontrol önerilir.
8. **Rakam genişliği ağırlığa göre değişir.** Bir sayaç Regular'dan Bold'a geçerse satır biraz genişler.

Telif ve lisans satırları "TOMGE, tüm hakları saklı" olarak yazıldı; metni TOMGE'nin onaylaması gerekir.
