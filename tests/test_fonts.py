#!/usr/bin/env python3
"""Quality gate for the built fonts. Writes docs/test-results.md and .json.

    python tests/test_fonts.py
"""
import hashlib
import json
import subprocess
import sys
import unicodedata
from pathlib import Path

import ots
import pathops
import uharfbuzz as hb
from fontTools.pens.areaPen import AreaPen
from fontTools.pens.basePen import BasePen
from fontTools.pens.boundsPen import BoundsPen
from fontTools.pens.recordingPen import DecomposingRecordingPen
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
FILES = {k: ROOT / "fonts" / k / f"FarmeviSans-Display.{k}" for k in ("ttf", "otf", "woff2")}
REQUIRED = {
    "İngilizce A-Z, a-z": "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz",
    "Türkçe": "ÇĞIİÖŞÜçğıiöşü", "Düzeltme işaretli": "ÂÎÛâîû", "Rakamlar": "0123456789",
    "Noktalama": " .,:;…!?¡¿'\"‘’“”‚„()[]{}/\\|_-–—•·*#&@«»‹›",
    "Para birimi": "₺$€£", "Matematik": "+−×÷=≠<>≤≥±≈~%‰^√∞°",
}
RESULTS = []


def check(group, name, ok, detail=""):
    RESULTS.append(dict(group=group, name=name, ok=bool(ok), detail=str(detail)))


class Contours(BasePen):
    """Collect (start, end, n_segments, shortest_step) for each contour."""
    def __init__(self, gs):
        super().__init__(gs)
        self.out, self.pts, self.closed = [], [], True

    def _moveTo(self, p):
        self.pts = [p]
        self.closed = False

    def _lineTo(self, p):
        self.pts.append(p)

    def _curveToOne(self, a, b, c):
        self.pts.append(c)

    def _closePath(self):
        self.out.append(self.pts)
        self.closed = True


def shape(face_bytes, text, features=None, lang=None):
    font = hb.Font(hb.Face(face_bytes))
    buf = hb.Buffer()
    buf.add_str(text)
    buf.guess_segment_properties()
    if lang:
        buf.language = lang
    hb.shape(font, buf, features or {})
    return ([font.glyph_to_string(i.codepoint) for i in buf.glyph_infos],
            [p.x_advance for p in buf.glyph_positions])


def outline_area(font, name):
    gs = font.getGlyphSet()
    pen = AreaPen(gs)
    gs[name].draw(pen)
    return pen.value


def contour_checks(kind, f):
    gs = f.getGlyphSet()
    empty, opened, tiny, dirty, wrong, frac = [], [], [], [], [], []
    for n in f.getGlyphOrder():
        c = Contours(gs)
        gs[n].draw(c)
        if n != "space" and not c.out:
            empty.append(n)
        if not c.closed:
            opened.append(n)
        for pts in c.out:
            if len(set(pts)) < 3:
                tiny.append(n)
            if any(a == b for a, b in zip(pts, pts[1:])):
                tiny.append(n)
        # overlaps or self-intersections change the area once simplified
        if c.out:
            p = pathops.Path()
            gs[n].draw(p.getPen(glyphSet=gs))
            raw = abs(outline_area(f, n))
            contours = len(c.out)
            p.simplify(fix_winding=True)
            if abs(abs(p.area) - raw) > max(raw * .002, 25) or len(list(p.contours)) != contours:
                dirty.append(n)
            sign = outline_area(f, n) * (1 if kind == "otf" else -1)
            if sign <= 0:
                wrong.append(n)
        rec = DecomposingRecordingPen(gs)
        gs[n].draw(rec)
        if kind == "otf" and any(v != int(v) for _, a in rec.value for p in a if p for v in p):
            frac.append(n)
    check(f"Kontur · {kind}", "Boş glif yok", not empty, empty)
    check(f"Kontur · {kind}", "Tüm konturlar kapalı", not opened, opened)
    check(f"Kontur · {kind}", "Dejenere/yinelenen nokta yok", not tiny, sorted(set(tiny)))
    check(f"Kontur · {kind}", "Çakışma veya kendini kesme yok", not dirty, dirty)
    check(f"Kontur · {kind}", "Kontur yönü doğru", not wrong, wrong)
    if kind == "otf":
        check(f"Kontur · {kind}", "Koordinatlar tam sayı", not frac, frac)


def glyph_raster(fnt, ch):
    im = Image.new("L", (260, 300))
    ImageDraw.Draw(im).text((30, 20), ch, font=fnt, fill=255)
    return im.tobytes()


def main():
    fonts = {}
    for kind, path in FILES.items():
        raw = path.read_bytes()
        magic = {"ttf": b"\0\1\0\0", "otf": b"OTTO", "woff2": b"wOF2"}[kind]
        check("Dosya", f"{kind.upper()} imzası gerçek", raw[:4] == magic, f"{len(raw)} bayt")
        san = subprocess.run([str(ots.OTS_SANITIZE), str(path)], capture_output=True, text=True)
        check("Dosya", f"{kind.upper()} OpenType Sanitizer (tarayıcı filtresi)", san.returncode == 0, san.stderr.strip()[:200])
        fonts[kind] = TTFont(path)

    for kind, f in fonts.items():
        cmap = f.getBestCmap()
        for label, chars in REQUIRED.items():
            miss = [c for c in chars if ord(c) not in cmap]
            check(f"Karakter · {kind}", label, not miss, f"{len(set(chars))} karakter" if not miss else f"eksik: {miss}")
    ref = fonts["ttf"].getBestCmap()
    check("Unicode", "Üç format aynı eşleşmeyi taşıyor", all(f.getBestCmap() == ref for f in fonts.values()), f"{len(ref)} kod noktası")
    from fontTools.agl import toUnicode
    alias = {0xA0: " ", 0xAD: "-", 0x2010: "-", 0x2011: "-", 0x2219: "·"}
    bad = [hex(u) for u, n in ref.items() if toUnicode(n) != alias.get(u, chr(u))
           and n not in ("minus", "dotlessj", "fraction")]
    check("Unicode", "Glif adı ile kod noktası uyumlu", not bad, bad)
    tr = {"ı": "dotlessi", "İ": "Idotaccent", "i": "i", "I": "I", "ğ": "gbreve", "Ş": "Scedilla", "₺": "uni20BA"}
    check("Unicode", "Türkçe kritik eşleşmeler (ı/i, I/İ, ğ, Ş, ₺)", all(ref[ord(k)] == v for k, v in tr.items()))
    orphans = set(fonts["ttf"].getGlyphOrder()) - set(ref.values()) - {".notdef"}
    check("Unicode", "Erişilemeyen glif yok", not orphans, orphans)

    for kind in ("ttf", "otf"):
        contour_checks(kind, fonts[kind])
    diff = [n for n in fonts["ttf"].getGlyphOrder()
            if abs(abs(outline_area(fonts["ttf"], n)) - abs(outline_area(fonts["otf"], n))) > 700]
    check("Kontur · karşılaştırma", "TTF ve OTF aynı biçimler", not diff, diff)
    check("Kontur · karşılaştırma", "TTF ve OTF aynı genişlikler",
          {k: v[0] for k, v in fonts["ttf"]["hmtx"].metrics.items()} == {k: v[0] for k, v in fonts["otf"]["hmtx"].metrics.items()})

    # rendering: every character differs from .notdef and from the others
    for kind in ("ttf", "otf"):
        fnt = ImageFont.truetype(str(FILES[kind]), 160)
        nd = glyph_raster(fnt, "\uFFFF")
        seen, dup, box = {}, [], []
        for ch in dict.fromkeys("".join(REQUIRED.values()).replace(" ", "")):
            r = glyph_raster(fnt, ch)
            if r == nd or not any(r):
                box.append(ch)
            if r in seen:
                dup.append(seen[r] + ch)
            seen[r] = ch
        check("Çizim", f"{kind.upper()} FreeType: tüm karakterler görünür", not box, box)
        check("Çizim", f"{kind.upper()} FreeType: birbirinin aynı karakter yok", not dup, dup)

    for kind, f in fonts.items():
        o, hh, hd = f["OS/2"], f["hhea"], f["head"]
        gs = f.getGlyphSet()
        ys = []
        for n in f.getGlyphOrder():
            b = BoundsPen(gs)
            gs[n].draw(b)
            if b.bounds:
                ys += [b.bounds[1], b.bounds[3]]
        check(f"Metrik · {kind}", "hhea = typo, satır boşluğu 0",
              (hh.ascent, hh.descent, hh.lineGap) == (o.sTypoAscender, o.sTypoDescender, 0) and o.sTypoLineGap == 0,
              f"{hh.ascent}/{hh.descent}")
        check(f"Metrik · {kind}", "Hiçbir glif satır kutusundan taşmıyor", max(ys) <= hh.ascent and min(ys) >= hh.descent
              and o.usWinAscent >= max(ys) and o.usWinDescent >= -min(ys), f"en yüksek {max(ys):.0f}, en alçak {min(ys):.0f}")
        check(f"Metrik · {kind}", "UPM 1000, x-yüksekliği 520, büyük harf 700", (hd.unitsPerEm, o.sxHeight, o.sCapHeight) == (1000, 520, 700))
    hm = fonts["ttf"]["hmtx"]
    check("Metrik · ortak", "Rakamlar eşit genişlikte (sayaç titremez)", len({hm[ref[ord(c)]][0] for c in "0123456789"}) == 1, hm["zero"][0])
    gs = fonts["otf"].getGlyphSet()

    def b(n):
        p = BoundsPen(gs)
        gs[n].draw(p)
        return p.bounds
    flat = {n: b(n)[1] for n in "ABDEFHIKLMNPRTXYZhikmnrxz"}
    check("Metrik · ortak", "Düz harfler taban çizgisinde (y=0)", all(v == 0 for v in flat.values()), {k: v for k, v in flat.items() if v})
    rnd = {n: b(n)[1] for n in "COQSUoecs" if n != "Q"}
    check("Metrik · ortak", "Yuvarlak harfler optik taşmalı (-8…-16)", all(-16 <= v <= -8 for v in rnd.values()), rnd)

    want = {1: "Farmevi Sans Display", 2: "Regular", 4: "Farmevi Sans Display", 6: "FarmeviSans-Display", 8: "TOMGE", 9: "TOMGE",
            16: "Farmevi Sans", 17: "Display"}
    for kind, f in fonts.items():
        got = {k: f["name"].getDebugName(k) for k in want}
        check(f"Metadata · {kind}", "Aile, üretici ve tasarımcı adları", got == want, got)
        check(f"Metadata · {kind}", "Telif satırında TOMGE", "TOMGE" in f["name"].getDebugName(0))
        check(f"Metadata · {kind}", "Renk tablosu yok (COLR/SVG/CBDT/sbix)", not {"COLR", "SVG ", "CBDT", "sbix"} & set(f.keys()))

    sfnt = {k: FILES[k].read_bytes() for k in ("ttf", "otf")}
    for kind, raw in sfnt.items():
        k_on, k_off = (sum(shape(raw, "AVTaYoLT", {"kern": v})[1]) for v in (True, False))
        gaps = [shape(raw, t, {"kern": True})[1][0] < shape(raw, t, {"kern": False})[1][0] for t in ("₺1", "$1", "AV", "Ta", "Yo")]
        check(f"Shaping · {kind}", "₺1, $1, AV, Ta, Yo tek tek sıkışıyor", all(gaps), gaps)
        check(f"Shaping · {kind}", "Kerning etkin (AVTaYoLT)", k_on < k_off, f"{k_off} → {k_on}")
        g, _ = shape(raw, "fifıfl", lang="tr")
        check(f"Shaping · {kind}", "fi/fı Türkçede ayrık kalıyor", g == ["f", "i", "f", "dotlessi", "f", "l"], g)
        nfd = unicodedata.normalize("NFD", "ÇĞİÖŞÜçğöşüâî")
        g, _ = shape(raw, nfd)
        check(f"Shaping · {kind}", "Ayrıştırılmış Unicode (NFD) doğru birleşiyor", ".notdef" not in g and len(g) == 13, " ".join(g))

    # collisions in every letter pair, kerning included
    sys.path.insert(0, str(ROOT / "sources"))
    sys.path.insert(0, str(ROOT / "scripts"))
    import build_fonts
    import kerning
    data = build_fonts.assemble()
    prof = {n: kerning.profiles(s, w) for n, (s, w) in data.items() if s}
    up, low = "ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZÂÎÛ", "abcçdefgğhıijklmnoöpqrsştuüvwxyzâîû"
    tight, n = [], 0
    for L in up + low + "0123456789":
        for R in (up + low if L in up else low if L in low else "0123456789"):
            a, z = ref[ord(L)], ref[ord(R)]
            adv = shape(sfnt["ttf"], L + R)[1][0] - hm[a][0]
            ys = set(prof[a][1])
            gap = min((prof[a][1][y] + prof[z][0].get(y + d, 1e4) for y in ys for d in (-1, 0, 1)), default=1e4) + adv
            n += 1
            if gap < 18:
                tight.append(f"{L}{R}:{gap:.0f}")
    check("Aralık", f"{n} harf çiftinde çarpışma yok (en az 18 birim)", not tight, ", ".join(tight[:40]))

    before = {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in FILES.items()}
    subprocess.run([sys.executable, str(ROOT / "scripts" / "build_fonts.py")], check=True, capture_output=True)
    after = {k: hashlib.sha256(p.read_bytes()).hexdigest() for k, p in FILES.items()}
    check("Üretim", "Yeniden derleme bayt bayt aynı", before == after)

    ok = sum(r["ok"] for r in RESULTS)
    lines = ["# Font test sonuçları", "", f"**{ok}/{len(RESULTS)} test geçti.** `python tests/test_fonts.py` ile üretildi.", "",
             f"Glif: {len(fonts['ttf'].getGlyphOrder())} · Kod noktası: {len(ref)}", "", "| Grup | Test | Sonuç | Ayrıntı |", "|---|---|---|---|"]
    lines += [f"| {r['group']} | {r['name']} | {'✅' if r['ok'] else '❌'} | {r['detail'].replace('|', '¦') if r['detail'] not in ('[]', 'set()', '{}') else ''} |" for r in RESULTS]
    lines += ["", "## SHA-256", ""] + [f"- `{FILES[k].name}`: `{v}`" for k, v in after.items()]
    (ROOT / "docs").mkdir(exist_ok=True)
    (ROOT / "docs" / "test-results.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    (ROOT / "docs" / "test-results.json").write_text(json.dumps(RESULTS, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    for r in RESULTS:
        if not r["ok"]:
            print("FAIL", r["group"], "|", r["name"], "|", r["detail"][:600])
    print(f"{ok}/{len(RESULTS)} passed")
    return ok != len(RESULTS)


if __name__ == "__main__":
    sys.exit(main())
