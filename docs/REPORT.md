# Farmevi Sans Display 1.100: üretim raporu

Durum: **tasarım onaylandı** (24 Aralık 2026). 1.100 sürümünde küçük l harfine alt kıvrım eklendi.

## Üretilenler

- TTF, OTF ve WOFF2: 170 glif, 174 Unicode karakteri, tek ağırlık (Display).
- Harfler `sources/glyphs.py` içinde koordinatlarla sıfırdan çizildi. Hiçbir font dosyası kaynak, taban veya şablon olarak kullanılmadı; onaylı görsel yalnızca oran ve karakter referansı oldu, üzerinden iz sürülmedi.
- Fontta renk, gölge ve kontur yok.

## Tasarım kararları

| Konu | Karar |
|---|---|
| Karakter | Yatay kolların ucu hafif genişler ve eğik kesilir; küçük harf gövdelerinin başı elle oyulmuş gibi eğimlidir |
| Köşeler | Dış köşeler yumuşak, iç köşeler daha keskin (harf içleri kapanmasın diye) |
| Ölçüler | 1000 UPM, büyük harf 700, x yüksekliği 520, satır kutusu +960 / −240 |
| Rakamlar | Hepsi 616 birim; sayaçlar değişirken metin titremez |
| Türkçe | ı/i ve I/İ ayrı; fi bitişmesi yok; Ğ, Ü, İ satır kutusuna sığar; â î û da var |
| Kerning | Harf aralarındaki boşluk ölçülerek üretilen sınıf kerning'i |

## Testler

- Font: [test-results.md](test-results.md)
- Önizleme: [preview-test-results.md](preview-test-results.md). Chromium'a her örnek yazıyı hangi fontla çizdiği soruldu.
- Yapılmadı: gerçek iOS/Android cihaz, Windows/macOS kurulumu, oyun motoru (Unity vb.) içe aktarma.

## Bilinen kusurlar ve sınırlar

1. **Küçük l onaylı görselden farklı.** I ve ı ile karışmaması için alt kıvrım eklendi (1.100, onaylı değişiklik).
2. **1 rakamının çevresi geniş.** Eşit genişliğin bedeli; "11:11" gibi dizilerde görünür. ₺1, $1, €1 ve £1 için düzeltildi.
3. **12 px altı uygun değil.** Kalın yapı nedeniyle a, e, 8, & içleri kapanmaya başlar. Uzun metin için ileride Regular/Medium gerekir.
4. **&, @ ve şapkalı harfler** (Â, Î) alfabenin geri kalanından daha ağır veya sıkışık durur; ikinci turda inceltilebilir.
5. **Referanstan farklar.** Harf aralığı görseldekinden sıkı. g ve y kuyrukları daha geniş. Logodaki yapraklı İ ve eğimli yerleşim fontun parçası değil.
6. **Hinting yok.** Mobilde fark etmez; düşük çözünürlüklü Windows ekranlarında küçük boyutlar biraz yumuşak görünebilir.
7. **Özgünlük.** Çizim özgün, ancak piyasadaki fontlarla benzerlik taraması veya "Farmevi" ad/marka araştırması yapılmadı. Ticari tescilden önce hukuki kontrol önerilir.

Telif ve lisans satırları "TOMGE, tüm hakları saklı" olarak yazıldı; metni TOMGE'nin onaylaması gerekir.
