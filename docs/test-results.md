# Font test sonuçları

**349/349 test geçti.** `python tests/test_fonts.py` ile üretildi.

Her ağırlıkta 172 glif, 175 kod noktası.

## Regular

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 49148 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 36052 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 19068 bayt |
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
| Unicode | Üç format aynı eşleşmeyi taşıyor | ✅ | 175 kod noktası |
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
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 922, en alçak -192 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 922, en alçak -192 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 922, en alçak -192 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 616 |
| Metrik · ortak | Düz harfler taban çizgisinde (y=0) | ✅ |  |
| Metrik · ortak | Yuvarlak harfler optik taşmalı (-8…-16) | ✅ | {'C': -12, 'O': -12, 'S': -12, 'U': -12, 'o': -12, 'e': -12, 'c': -12, 's': -12} |
| Metadata · ttf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans', 2: 'Regular', 4: 'Farmevi Sans Regular', 6: 'FarmeviSans-Regular', 8: 'TOMGE', 9: 'TOMGE', 16: None, 17: None} |
| Metadata · ttf | Ağırlık değeri ve kalın bayrakları | ✅ | 400 |
| Metadata · ttf | Telif satırında TOMGE | ✅ |  |
| Metadata · ttf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · otf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans', 2: 'Regular', 4: 'Farmevi Sans Regular', 6: 'FarmeviSans-Regular', 8: 'TOMGE', 9: 'TOMGE', 16: None, 17: None} |
| Metadata · otf | Ağırlık değeri ve kalın bayrakları | ✅ | 400 |
| Metadata · otf | Telif satırında TOMGE | ✅ |  |
| Metadata · otf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · woff2 | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans', 2: 'Regular', 4: 'Farmevi Sans Regular', 6: 'FarmeviSans-Regular', 8: 'TOMGE', 9: 'TOMGE', 16: None, 17: None} |
| Metadata · woff2 | Ağırlık değeri ve kalın bayrakları | ✅ | 400 |
| Metadata · woff2 | Telif satırında TOMGE | ✅ |  |
| Metadata · woff2 | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Shaping · ttf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 4814 → 4758 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 4814 → 4758 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Metrik · ortak | 1 rakamının iki yanı dengeli ve dar (en çok 105 birim) | ✅ | (88, 88) |
| Hinting | TTF: tüm harf ve rakamlarda hint var | ✅ |  |
| Hinting | OTF: hizalama bölgeleri ve gövde hintleri var | ✅ |  |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Medium

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 49620 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 35980 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 19548 bayt |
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
| Unicode | Üç format aynı eşleşmeyi taşıyor | ✅ | 175 kod noktası |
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
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 924, en alçak -195 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 924, en alçak -195 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 924, en alçak -195 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 616 |
| Metrik · ortak | Düz harfler taban çizgisinde (y=0) | ✅ |  |
| Metrik · ortak | Yuvarlak harfler optik taşmalı (-8…-16) | ✅ | {'C': -12, 'O': -12, 'S': -12, 'U': -12, 'o': -12, 'e': -12, 'c': -12, 's': -12} |
| Metadata · ttf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Medium', 2: 'Regular', 4: 'Farmevi Sans Medium', 6: 'FarmeviSans-Medium', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Medium'} |
| Metadata · ttf | Ağırlık değeri ve kalın bayrakları | ✅ | 500 |
| Metadata · ttf | Telif satırında TOMGE | ✅ |  |
| Metadata · ttf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · otf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Medium', 2: 'Regular', 4: 'Farmevi Sans Medium', 6: 'FarmeviSans-Medium', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Medium'} |
| Metadata · otf | Ağırlık değeri ve kalın bayrakları | ✅ | 500 |
| Metadata · otf | Telif satırında TOMGE | ✅ |  |
| Metadata · otf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · woff2 | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Medium', 2: 'Regular', 4: 'Farmevi Sans Medium', 6: 'FarmeviSans-Medium', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Medium'} |
| Metadata · woff2 | Ağırlık değeri ve kalın bayrakları | ✅ | 500 |
| Metadata · woff2 | Telif satırında TOMGE | ✅ |  |
| Metadata · woff2 | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Shaping · ttf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 4940 → 4856 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 4940 → 4856 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Metrik · ortak | 1 rakamının iki yanı dengeli ve dar (en çok 105 birim) | ✅ | (81, 81) |
| Hinting | TTF: tüm harf ve rakamlarda hint var | ✅ |  |
| Hinting | OTF: hizalama bölgeleri ve gövde hintleri var | ✅ |  |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Bold

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 49924 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 36028 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 19820 bayt |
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
| Unicode | Üç format aynı eşleşmeyi taşıyor | ✅ | 175 kod noktası |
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
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 929, en alçak -200 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 929, en alçak -200 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 929, en alçak -200 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 616 |
| Metrik · ortak | Düz harfler taban çizgisinde (y=0) | ✅ |  |
| Metrik · ortak | Yuvarlak harfler optik taşmalı (-8…-16) | ✅ | {'C': -12, 'O': -12, 'S': -12, 'U': -12, 'o': -12, 'e': -12, 'c': -12, 's': -12} |
| Metadata · ttf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans', 2: 'Bold', 4: 'Farmevi Sans Bold', 6: 'FarmeviSans-Bold', 8: 'TOMGE', 9: 'TOMGE', 16: None, 17: None} |
| Metadata · ttf | Ağırlık değeri ve kalın bayrakları | ✅ | 700 |
| Metadata · ttf | Telif satırında TOMGE | ✅ |  |
| Metadata · ttf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · otf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans', 2: 'Bold', 4: 'Farmevi Sans Bold', 6: 'FarmeviSans-Bold', 8: 'TOMGE', 9: 'TOMGE', 16: None, 17: None} |
| Metadata · otf | Ağırlık değeri ve kalın bayrakları | ✅ | 700 |
| Metadata · otf | Telif satırında TOMGE | ✅ |  |
| Metadata · otf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · woff2 | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans', 2: 'Bold', 4: 'Farmevi Sans Bold', 6: 'FarmeviSans-Bold', 8: 'TOMGE', 9: 'TOMGE', 16: None, 17: None} |
| Metadata · woff2 | Ağırlık değeri ve kalın bayrakları | ✅ | 700 |
| Metadata · woff2 | Telif satırında TOMGE | ✅ |  |
| Metadata · woff2 | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Shaping · ttf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 5119 → 5009 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 5119 → 5009 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Metrik · ortak | 1 rakamının iki yanı dengeli ve dar (en çok 105 birim) | ✅ | (71, 71) |
| Hinting | TTF: tüm harf ve rakamlarda hint var | ✅ |  |
| Hinting | OTF: hizalama bölgeleri ve gövde hintleri var | ✅ |  |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Display

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 51584 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 36376 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 19780 bayt |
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
| Unicode | Üç format aynı eşleşmeyi taşıyor | ✅ | 175 kod noktası |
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
| Metadata · ttf | Ağırlık değeri ve kalın bayrakları | ✅ | 800 |
| Metadata · ttf | Telif satırında TOMGE | ✅ |  |
| Metadata · ttf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · otf | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Display', 2: 'Regular', 4: 'Farmevi Sans Display', 6: 'FarmeviSans-Display', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Display'} |
| Metadata · otf | Ağırlık değeri ve kalın bayrakları | ✅ | 800 |
| Metadata · otf | Telif satırında TOMGE | ✅ |  |
| Metadata · otf | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Metadata · woff2 | Aile, üretici ve tasarımcı adları | ✅ | {1: 'Farmevi Sans Display', 2: 'Regular', 4: 'Farmevi Sans Display', 6: 'FarmeviSans-Display', 8: 'TOMGE', 9: 'TOMGE', 16: 'Farmevi Sans', 17: 'Display'} |
| Metadata · woff2 | Ağırlık değeri ve kalın bayrakları | ✅ | 800 |
| Metadata · woff2 | Telif satırında TOMGE | ✅ |  |
| Metadata · woff2 | Renk tablosu yok (COLR/SVG/CBDT/sbix) | ✅ |  |
| Shaping · ttf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 5324 → 5176 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | AV, Ta, Yo, LT tek tek sıkışıyor | ✅ | [True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 5324 → 5176 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Yapraklı İ (ss01) ve dar 1 (pnum) seçenekleri | ✅ | [['K', 'Idotaccent', 'one'], ['K', 'Idotaccent.ss01', 'one.pnum']] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Metrik · ortak | 1 rakamının iki yanı dengeli ve dar (en çok 105 birim) | ✅ | (60, 60) |
| Hinting | TTF: tüm harf ve rakamlarda hint var | ✅ |  |
| Hinting | OTF: hizalama bölgeleri ve gövde hintleri var | ✅ |  |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Aile

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Aile | Dört ağırlık aynı karakterleri içeriyor | ✅ | 175 |
| Aile | Dikey metrikler aynı (ağırlık değişince satır kaymaz) | ✅ | {(960, -240, 0)} |
| Aile | Rakam genişliği dört ağırlıkta aynı | ✅ | {616} |
| Aile | Her glif Regular → Medium → Bold → Display kalınlaşıyor | ✅ |  |
| Üretim | Yeniden derleme bayt bayt aynı | ✅ |  |

## SHA-256

- `FarmeviSans-Regular.ttf`: `71d7200fa4144015ce52395c6829e2f12dfaa7109d1eb7ebfda84d950b2ec9e6`
- `FarmeviSans-Regular.otf`: `fe2f2673121dd4534bea07bb07478cbcaecfc28b47d0cdf7773530f6a3388254`
- `FarmeviSans-Regular.woff2`: `35330cdbe53c2d4746a054127273e296f835b865ad3457ffcc2dbb265dc40ee4`
- `FarmeviSans-Medium.ttf`: `3c591618d550421cc454256d8284cae8e952b3ce86550cf9cb13d4f82faf4e4d`
- `FarmeviSans-Medium.otf`: `a9d5553e7e8734592e925cefcbe9a8f43eb3775e9543c9db5905eae4c04caaf2`
- `FarmeviSans-Medium.woff2`: `2fb98b1ad85208d9ea9de81d51b4fd7eb89975b0d4f6ee7bb5ccdf047383e1a9`
- `FarmeviSans-Bold.ttf`: `10af83e0dcb8209aa22b93fc612a3dd86973673cc8e6dad1e66edd9c0d7edde3`
- `FarmeviSans-Bold.otf`: `f1944083673823fe0aa912c0b30dbea4da30d41b8a46c57f8c7782253e5d255c`
- `FarmeviSans-Bold.woff2`: `109b73cc4f2f23afe67246ffa14f5772d0f8f2444eeae78ab84e3e6b8eb77bd7`
- `FarmeviSans-Display.ttf`: `f1c8754e4cc9e482e6e3d524cd9b5d744cf9f3f13579775497dd43d59dd3e8bc`
- `FarmeviSans-Display.otf`: `d9d4135ba2c92412e4809922c0e9ae87e06599190bbaf41d884dd070628aebc1`
- `FarmeviSans-Display.woff2`: `497a3c1dc69ee515eca7f79c994b4ef8e916a902334ae42917167bd6f42480f2`
