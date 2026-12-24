# Farmevi Sans Display

Official custom typeface for Farmevi by TOMGE.

FARMEVİ mobil oyunu için TOMGE bünyesinde üretilen özgün başlık ve arayüz fontu. **Durum: 1.000, tasarım onayı bekliyor.**

![Örnek](docs/specimen.png)

| Dosya | Kullanım |
|---|---|
| `fonts/ttf/FarmeviSans-Display.ttf` | Oyun motoru, Android, iOS, Windows |
| `fonts/otf/FarmeviSans-Display.otf` | Tasarım programları, macOS |
| `fonts/woff2/FarmeviSans-Display.woff2` | Web |
| `preview/index.html` | Font gömülü, çevrimdışı çalışan etkileşimli önizleme |
| `docs/REPORT.md` | Üretim raporu ve bilinen kusurlar |

## Yeniden üretim

```sh
pip install -r requirements.txt
python scripts/build_fonts.py      # TTF, OTF, WOFF2
python scripts/build_preview.py    # preview/index.html
python tests/test_fonts.py         # docs/test-results.*
node tests/test_preview.js         # playwright gerekir
```

Aynı kaynaklar bayt bayt aynı font dosyalarını verir.

- `sources/glyphs.py`: harflerin çizimi, ölçüler ve yan boşluklar
- `sources/geom.py`: vektör çizim motoru (iskelet, birleştirme, köşe yumuşatma)
- `sources/kerning.py`: optik kerning
- `preview/template.html`: önizleme kaynağı; `index.html` elle düzenlenmez

© 2026 TOMGE. Tüm hakları saklıdır.
