# Font test sonuçları

**328/328 test geçti.** `python tests/test_fonts.py` ile üretildi.

Her ağırlıkta 170 glif, 174 kod noktası.

## Regular

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 33104 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 27512 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 11868 bayt |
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
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 922, en alçak -192 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 922, en alçak -192 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 922, en alçak -192 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 576 |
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
| Shaping · ttf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 4790 → 4728 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 4790 → 4728 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Medium

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 33240 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 27496 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 12248 bayt |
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
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 924, en alçak -195 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 924, en alçak -195 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 924, en alçak -195 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 586 |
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
| Shaping · ttf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 4904 → 4818 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 4904 → 4818 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Bold

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 33864 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 27456 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 12684 bayt |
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
| Metrik · ttf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 926, en alçak -200 |
| Metrik · ttf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · otf | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · otf | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 926, en alçak -200 |
| Metrik · otf | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · woff2 | hhea = typo, satır boşluğu 0 | ✅ | 960/-240 |
| Metrik · woff2 | Hiçbir glif satır kutusundan taşmıyor | ✅ | en yüksek 926, en alçak -200 |
| Metrik · woff2 | UPM 1000, x-yüksekliği 520, büyük harf 700 | ✅ |  |
| Metrik · ortak | Rakamlar eşit genişlikte (sayaç titremez) | ✅ | 600 |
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
| Shaping · ttf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 5063 → 4947 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 5063 → 4947 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Display

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Dosya | TTF imzası gerçek | ✅ | 34000 bayt |
| Dosya | TTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | OTF imzası gerçek | ✅ | 27676 bayt |
| Dosya | OTF OpenType Sanitizer (tarayıcı filtresi) | ✅ |  |
| Dosya | WOFF2 imzası gerçek | ✅ | 12304 bayt |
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
| Shaping · ttf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · ttf | Kerning etkin (AVTaYoLT) | ✅ | 5244 → 5090 |
| Shaping · ttf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · ttf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Shaping · otf | ₺1, $1, AV, Ta, Yo tek tek sıkışıyor | ✅ | [True, True, True, True, True] |
| Shaping · otf | Kerning etkin (AVTaYoLT) | ✅ | 5244 → 5090 |
| Shaping · otf | fi/fı Türkçede ayrık kalıyor | ✅ | ['f', 'i', 'f', 'dotlessi', 'f', 'l'] |
| Shaping · otf | Ayrıştırılmış Unicode (NFD) doğru birleşiyor | ✅ | Ccedilla Gbreve Idotaccent Odieresis Scedilla Udieresis ccedilla gbreve odieresis scedilla udieresis acircumflex icircumflex |
| Aralık | 3775 harf çiftinde çarpışma yok (en az 18 birim) | ✅ |  |

## Aile

| Grup | Test | Sonuç | Ayrıntı |
|---|---|---|---|
| Aile | Dört ağırlık aynı karakterleri içeriyor | ✅ | 174 |
| Aile | Dikey metrikler aynı (ağırlık değişince satır kaymaz) | ✅ | {(960, -240, 0)} |
| Aile | Her glif Regular → Medium → Bold → Display kalınlaşıyor | ✅ |  |
| Üretim | Yeniden derleme bayt bayt aynı | ✅ |  |

## SHA-256

- `FarmeviSans-Regular.ttf`: `b1f5765f4b6f023de0f02d1ff17664f8c9f316e4feeefc0e4dc2122129972cb4`
- `FarmeviSans-Regular.otf`: `ed5e2bc69824852f614d36cc7151d5e29bbeb16de09b8bbe64e22727dd2b4463`
- `FarmeviSans-Regular.woff2`: `b66f37015d164f2491bbf4ba0dc7a246fa3df0ffe495daca5d5c3750ff92d888`
- `FarmeviSans-Medium.ttf`: `75ef0d15e02f8dc4c5794a1e9a362b9223fceedb7c7da877602df676557773b4`
- `FarmeviSans-Medium.otf`: `cc18df8b642dae224be8db95b2081245352ffa5afb58e4bb9c783d80352e7509`
- `FarmeviSans-Medium.woff2`: `76abb0523fa42285f5039c3b1334c66ae2a69ea44fc07df6c87d57238011d669`
- `FarmeviSans-Bold.ttf`: `a071cbc7bc7ae0d992fec579e357c8676eb972439906da99c89583f748f11ce7`
- `FarmeviSans-Bold.otf`: `497155933cce6ef0735f17d4351f4d21b3a35cf41142b05d601dc1320adf7279`
- `FarmeviSans-Bold.woff2`: `da707e94cda6d98cc8739a7ae625ce5fa7215cb2d1bcf9e0095f0bfbcee18d79`
- `FarmeviSans-Display.ttf`: `3688cd1381ed470ddb84b5c64c2d6b132f2b0579cd63a26618d574f46f30fb35`
- `FarmeviSans-Display.otf`: `f41f192e053ef635b74c99fb8ebdf9436d3844ae913aee287aab5b76c46a27f0`
- `FarmeviSans-Display.woff2`: `ecfc9b043d2bf7a9bdc7bb0440ab0d7d3e6f3ad3fcbcd6f1ac5b8c0da8b4e589`
