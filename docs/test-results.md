# Font test sonuçları

**79/79 test geçti.** `python tests/test_fonts.py` ile üretildi.

Glif: 170 · Kod noktası: 174

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 34016 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 27692 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 12340 bayt |
| Dosya | WOFF2 OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Karakter · ttf | İngilizce A-Z, a-z | ✅ | 52 karakter |
| Karakter · ttf | Türkçe | ✅ | 14 karakter |
| Karakter · ttf | Düzeltme işaretli | ✅ | 6 karakter |
| Karakter · ttf | Rakamlar | ✅ | 10 karakter |
| Karakter · ttf | Noktalama | ✅ | 41 karakter |
| Karakter · ttf | Para birimi | ✅ | 4 karakter |
| Karakter · ttf | Matematik | ✅ | 19 karakter |
| Karakter · otf | İngilizce A-Z, a-z | ✅ | 52 karakter |
| Karakter · otf | Türkçe | ✅ | 14 karakter |
| Karakter · otf | Düzeltme işaretli | ✅ | 6 karakter |
| Karakter · otf | Rakamlar | ✅ | 10 karakter |
| Karakter · otf | Noktalama | ✅ | 41 karakter |
| Karakter · otf | Para birimi | ✅ | 4 karakter |
| Karakter · otf | Matematik | ✅ | 19 karakter |
| Karakter · woff2 | İngilizce A-Z, a-z | ✅ | 52 karakter |
| Karakter · woff2 | Türkçe | ✅ | 14 karakter |
| Karakter · woff2 | Düzeltme işaretli | ✅ | 6 karakter |
| Karakter · woff2 | Rakamlar | ✅ | 10 karakter |
| Karakter · woff2 | Noktalama | ✅ | 41 karakter |
| Karakter · woff2 | Para birimi | ✅ | 4 karakter |
| Karakter · woff2 | Matematik | ✅ | 19 karakter |
| Unicode | Üç format aynı eşleşmeyi taşıyor | ✅ | 174 kod noktası |
| Unicode | Glif adı ile kod noktası uyumlu | ✅ |  |
| Unicode | Türkçe kritik eşleşmeler (ı/i, I/İ, ğ, Ş, ₺) | ✅ |  |
| Unicode | Erişilemeyen glif yok | ✅ |  |
| Kontur · ttf | Boş glif yok | ✅ |  |
| Kontur · ttf | Tüm konturlar kapalı | ✅ |  |
| Kontur · ttf | Dejenere/yinelenen nokta yok | ✅ |  |
| Kontur · ttf | Çakışma veya kendini kesme yok | ✅ |  |
| Kontur · ttf | Kontur yönü doğru | ✅ |  |
| Kontur · otf | Boş glif yok | ✅ |  |
| Kontur · otf | Tüm konturlar kapalı | ✅ |  |
| Kontur · otf | Dejenere/yinelenen nokta yok | ✅ |  |
| Kontur · otf | Çakışma veya kendini kesme yok | ✅ |  |
| Kontur · otf | Kontur yönü doğru | ✅ |  |
| Kontur · otf | Koordinatlar tam sayı | ✅ |  |
| Kontur · karşılaştırma | TTF ve OTF aynı biçimler | ✅ |  |
| Kontur · karşılaştırma | TTF ve OTF aynı genişlikler | ✅ |  |
| Çizim | TTF FreeType: tüm karakterler görünür | ✅ |  |
| Çizim | TTF FreeType: birbirinin aynı karakter yok | ✅ |  |
| Çizim | OTF FreeType: tüm karakterler görünür | ✅ |  |
| Çizim | OTF FreeType: birbirinin aynı karakter yok | ✅ |  |
| Metrik · ttf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 946, en alçak -205 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 946, en alçak -205 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 946, en alçak -205 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 616 |
| Metrik · ortak | Düz harfler taban çizgisinde (y=0) | ✅ |  |
| Metrik · ortak | Yuvarlak harfler optik taşmalı (-8…-16) | ✅ | {'C': -12, 'O': -12, 'S': -12, 'U': -12, 'o': -12, 'e': -12, 'c': -12, 's': -12} |
| Metadata · ttf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Display', 2: 'Regular', 4: 'Farmevi Sans Display', 6: 'FarmeviSans-Display', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Display'} |
| Metadata · ttf | Telif satırında TOMGE | ✅ |  |
| Metadata · ttf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · otf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Display', 2: 'Regular', 4: 'Farmevi Sans Display', 6: 'FarmeviSans-Display', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Display'} |
| Metadata · otf | Telif satırında TOMGE | ✅ |  |
| Metadata · otf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · woff2 | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Display', 2: 'Regular', 4: 'Farmevi Sans Display', 6: 'FarmeviSans-Display', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Display'} |
| Metadata · woff2 | Telif satırında TOMGE | ✅ |  |
| Metadata · woff2 | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Shaping · ttf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 5244 → 5090 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 5244 → 5090 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |
| Üretim | Yeniden derleme bayt bayt aynı | ✅ |  |

## SHA-256

- `FarmeviSans-Display.ttf`: `51f0b30fc3416f1e56135e69787a8d4fe480696f3e0a855a1098f4bd9390f8a8`
- `FarmeviSans-Display.otf`: `e344b81f241789f491da98a1a1e84df9df3efd43bb84adaf342f90acc56eff54`
- `FarmeviSans-Display.woff2`: `9a2ea94f3be72d9ff18cd256e615f3d12fc9817cf55a8027df7b46c05576c800`
