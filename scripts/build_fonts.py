#!/usr/bin/env python3
"""Build Farmevi Sans Display as OTF (cubic), TTF (quadratic) and WOFF2.

    python scripts/build_fonts.py
"""
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sources"))
EPOCH = 1798070400  # fixed timestamp: identical sources give identical files
os.environ["SOURCE_DATE_EPOCH"] = str(EPOCH)

from fontTools.agl import AGL2UV  # noqa: E402
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString  # noqa: E402
from fontTools.fontBuilder import FontBuilder  # noqa: E402
from fontTools.pens.cu2quPen import Cu2QuPen  # noqa: E402
from fontTools.pens.t2CharStringPen import T2CharStringPen  # noqa: E402
from fontTools.pens.ttGlyphPen import TTGlyphPen  # noqa: E402
from fontTools.ttLib import TTFont, newTable  # noqa: E402
from fontTools.ttLib.tables.ttProgram import Program  # noqa: E402

import geom  # noqa: E402
import glyphs as G  # noqa: E402
import kerning  # noqa: E402

UPM, ASCENT, DESCENT = 1000, 960, -240
VERSION = "1.100"
FAMILY, STYLE = "Farmevi Sans", "Display"
FULL, PS = "Farmevi Sans Display", "FarmeviSans-Display"
FILE = "FarmeviSans-Display"

NAMES = dict(
    copyright="Copyright 2026 TOMGE. All rights reserved.",
    familyName=FULL, styleName="Regular",
    uniqueFontIdentifier=f"{VERSION};TMGE;{PS}",
    fullName=FULL, version=f"Version {VERSION}", psName=PS,
    trademark="Farmevi Sans is a typeface of TOMGE.",
    manufacturer="TOMGE", designer="TOMGE",
    description="Original display typeface made for the mobile game FARMEVİ by TOMGE. Turkish and English.",
    licenseDescription="Proprietary typeface of TOMGE. Use, modification or redistribution requires permission from TOMGE.",
    typographicFamily=FAMILY, typographicSubfamily=STYLE,
    sampleText="Hasat Et! Seviye Atladın · Level Up! Harvest ₺1250",
)
EXTRA = {"periodcentered": [0xB7, 0x2219], "hyphen": [0x2D, 0xAD, 0x2010, 0x2011], "space": [0x20, 0xA0],
         "uni20BA": [0x20BA], "dotlessj": [0x237], "minus": [0x2212], "slash": [0x2F],
         "cedilla": [0xB8], "fraction": [0x2044]}


def assemble():
    """name -> (shape at final position, advance)."""
    out = {}
    for n, (shape, lsb, rsb, width) in G.GLYPHS.items():
        if not shape:
            out[n] = ([], width, 0)
            continue
        x0, _, x1, _ = geom.bounds(shape)
        if width:
            dx = (width - (x1 - x0)) / 2 - x0
        else:
            dx, width = lsb - x0, round(lsb + x1 - x0 + rsb)
        out[n] = (geom.move(shape, dx), round(width), dx)
    for n, (shape, base, pad) in G.ACCENTED.items():
        _, w, dx = out[base]
        out[n] = (geom.move(shape, dx + pad), w + 2 * pad, dx + pad)
    return {n: (geom.add_extrema(s), w) for n, (s, w, _) in out.items()}


def notdef():
    return geom.minus(geom.rect(60, 0, 540, 700), geom.rect(150, 90, 450, 610)), 600


def cmap_for(names):
    cm = {}
    for n in names:
        for u in EXTRA.get(n) or [AGL2UV[n]]:
            cm[u] = n
    return cm


def build(kind, data, order, cmap, fea):
    fb = FontBuilder(UPM, isTTF=kind == "ttf")
    fb.setupGlyphOrder(order)
    fb.setupCharacterMap(cmap)
    drawn = {}
    for n in order:
        shape, w = data[n]
        if kind == "ttf":
            pen = TTGlyphPen(None)
            geom.draw(shape, Cu2QuPen(pen, 0.6, reverse_direction=True))
            drawn[n] = pen.glyph()
        else:
            pen = T2CharStringPen(w, None)
            geom.draw(shape, pen)
            drawn[n] = pen.getCharString()
    if kind == "ttf":
        fb.setupGlyf(drawn)
        glyf = fb.font["glyf"]
        lsb = {n: getattr(glyf[n], "xMin", 0) for n in order}
        ymax, ymin = (f(getattr(glyf[n], a, 0) for n in order) for f, a in ((max, "yMax"), (min, "yMin")))
    else:
        fb.setupCFF(PS, {"FullName": FULL, "FamilyName": FAMILY, "Weight": "ExtraBold", "version": VERSION,
                         "Notice": NAMES["copyright"]}, drawn, {})
        bb = {n: drawn[n].calcBounds(None) or (0, 0, 0, 0) for n in order}
        lsb = {n: round(b[0]) for n, b in bb.items()}
        ymax, ymin = round(max(b[3] for b in bb.values())), round(min(b[1] for b in bb.values()))
    fb.setupHorizontalMetrics({n: (data[n][1], lsb[n]) for n in order})
    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=0)
    names = {k: {"en": s} for k, s in NAMES.items()}
    fb.setupNameTable(names, mac=False)
    fb.setupOS2(version=4, usWeightClass=800, usWidthClass=5, fsType=0, achVendID="TMGE",
                fsSelection=0x40 | 0x80,  # REGULAR | USE_TYPO_METRICS
                sTypoAscender=ASCENT, sTypoDescender=DESCENT, sTypoLineGap=0,
                usWinAscent=max(ASCENT, ymax), usWinDescent=max(-DESCENT, -ymin),
                sxHeight=G.XH, sCapHeight=G.CAP, usDefaultChar=0, usBreakChar=32,
                yStrikeoutPosition=270, yStrikeoutSize=110)
    fb.setupPost(underlinePosition=-100, underlineThickness=100, keepGlyphNames=True)
    f = fb.font
    os2 = f["OS/2"]
    os2.recalcUnicodeRanges(f)
    os2.recalcCodePageRanges(f)
    os2.recalcAvgCharWidth(f)
    p = os2.panose
    p.bFamilyType, p.bSerifStyle, p.bWeight, p.bProportion = 2, 15, 9, 2
    f["head"].fontRevision = float(VERSION)
    f["head"].created = f["head"].modified = EPOCH + 2082844800
    f.recalcTimestamp = False
    addOpenTypeFeaturesFromString(f, fea)
    if kind == "ttf":  # unhinted: smooth rendering at every size
        gasp = f["gasp"] = newTable("gasp")
        gasp.version, gasp.gaspRange = 1, {0xFFFF: 0xF}
        prep = f["prep"] = newTable("prep")
        prep.program = Program()
        prep.program.fromAssembly(["PUSHW[]", "511", "SCANCTRL[]", "PUSHB[]", "4", "SCANTYPE[]"])
    path = ROOT / "fonts" / kind / f"{FILE}.{kind}"
    path.parent.mkdir(parents=True, exist_ok=True)
    f.save(path)
    return path


def main():
    data = assemble()
    data[".notdef"] = notdef()
    names = sorted((n for n in data if n != ".notdef"), key=lambda n: (EXTRA.get(n) or [AGL2UV[n]])[0])
    order = [".notdef"] + names
    cmap = cmap_for(names)
    fea = kerning.features(data)
    (ROOT / "sources" / "features.generated.fea").write_text(fea, encoding="utf-8")
    ttf = build("ttf", data, order, cmap, fea)
    otf = build("otf", data, order, cmap, fea)
    w = TTFont(ttf, recalcTimestamp=False)
    w.flavor = "woff2"
    woff = ROOT / "fonts" / "woff2" / f"{FILE}.woff2"
    woff.parent.mkdir(parents=True, exist_ok=True)
    w.save(woff)
    for p in (ttf, otf, woff):
        print(f"{p.relative_to(ROOT)}  {p.stat().st_size / 1024:.1f} KB")
    print(f"{len(order)} glyphs, {len(cmap)} code points")


if __name__ == "__main__":
    main()
