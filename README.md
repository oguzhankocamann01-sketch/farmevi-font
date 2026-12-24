# Farmevi Sans

Official custom typeface for Farmevi by TOMGE.

FARMEVİ mobil oyunu için TOMGE bünyesinde üretilen özgün font ailesi. **Sürüm 1.300, tasarım onaylandı.**

![Örnek](docs/specimen.png)

| Ağırlık | Değer | Kullanım |
|---|---|---|
| Regular | 400 | Açıklama, uzun metin, küçük yazı |
| Medium | 500 | Liste, etiket, ikincil bilgi |
| Bold | 700 | Buton, fiyat, sayaç |
| Display | 800 | Başlık, seviye ekranı, logo yazısı |

Her ağırlık `fonts/ttf` (oyun motoru, Android, iOS, Windows), `fonts/otf` (tasarım programları, macOS) ve `fonts/woff2` (web) klasörlerinde `FarmeviSans-<Ağırlık>` adıyla bulunur. `preview/index.html` dört ağırlığı gömülü içerir ve çevrimdışı çalışır. Ayrıntılar: [docs/REPORT.md](docs/REPORT.md).

Font dosyaları renk taşımaz; rengi oyun verir. Koyu temada yazı rengi saf beyazdır (`#FFFFFF`); sarı ve kahverengi kullanılmaz.

## Seçenekler

- **Yapraklı İ:** `font-feature-settings: "ss01"`; OpenType özelliği desteklemeyen oyun motorunda U+E000 karakteri (ör. `FARMEV\uE000`). Yalnızca logo ve başlık için; arama ve ekran okuyucu bu karakteri İ olarak tanımaz.
- **Dar 1:** `font-feature-settings: "pnum"`. Sayaçlarda kullanmayın.

## Yeniden üretim

```sh
pip install -r requirements.txt
python scripts/build_fonts.py      # 4 ağırlık × TTF, OTF, WOFF2
python scripts/build_preview.py    # preview/index.html
python scripts/specimen.py         # docs/specimen.png
python tests/test_fonts.py         # docs/test-results.*
node tests/test_preview.js         # playwright gerekir
python scripts/similarity.py /tmp/ofl   # docs/similarity.md, internet gerekir
```

Aynı kaynaklar bayt bayt aynı font dosyalarını verir.

- `sources/master_display.py`, `sources/master_regular.py`: iki ana çizim; aynı çağrıları aynı sırayla yapmak zorundadırlar
- `sources/tape.py`: iki çizim arasından Medium ve Bold'u hesaplar
- `sources/geom.py`: vektör çizim motoru (iskelet, birleştirme, köşe yumuşatma)
- `sources/kerning.py`: optik kerning
- `preview/template.html`: önizleme kaynağı; `index.html` elle düzenlenmez

© 2026 TOMGE. Tüm hakları saklıdır.
