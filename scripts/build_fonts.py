#!/usr/bin/env python3
"""Build the Farmevi Sans family as OTF (cubic), TTF (quadratic) and WOFF2.

    python scripts/build_fonts.py
"""
import os
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / "sources"))
EPOCH = 1798070400  # fixed timestamp: identical sources give identical files
os.environ["SOURCE_DATE_EPOCH"] = str(EPOCH)

import ttfautohint  # noqa: E402
from fontTools.agl import AGL2UV  # noqa: E402
from fontTools.feaLib.builder import addOpenTypeFeaturesFromString  # noqa: E402
from fontTools.fontBuilder import FontBuilder  # noqa: E402
from fontTools.pens.cu2quPen import Cu2QuPen  # noqa: E402
from fontTools.pens.t2CharStringPen import T2CharStringPen  # noqa: E402
from fontTools.pens.ttGlyphPen import TTGlyphPen  # noqa: E402
from fontTools.ttLib import TTFont  # noqa: E402

import geom  # noqa: E402
import kerning  # noqa: E402
import tape  # noqa: E402

UPM, ASCENT, DESCENT = 1000, 960, -240
VERSION = "1.300"
FAMILY = "Farmevi Sans"
CAP_HEIGHT, X_HEIGHT = 700, 520
# style -> (position between the Regular and Display masters, usWeightClass)
STYLES = {"Regular": (0, 400), "Medium": (.25, 500), "Bold": (.6, 700), "Display": (1, 800)}
CFF_WEIGHT = {400: "Regular", 500: "Medium", 700: "Bold", 800: "ExtraBold"}


def names(style):
    linked = style in ("Regular", "Bold")  # the classic R/B pair of one family
    full = f"{FAMILY} {style}"
    ps = f"FarmeviSans-{style}"
    n = dict(
        copyright="Copyright 2026 TOMGE. All rights reserved.",
        familyName=FAMILY if linked else full, styleName=style if linked else "Regular",
        uniqueFontIdentifier=f"{VERSION};TMGE;{ps}",
        fullName=full, version=f"Version {VERSION}", psName=ps,
        trademark="Farmevi Sans is a typeface of TOMGE.",
        manufacturer="TOMGE", designer="TOMGE",
        description="Original typeface made for the mobile game FARMEVİ by TOMGE. Turkish and English.",
        licenseDescription="Proprietary typeface of TOMGE. Use, modification or redistribution requires permission from TOMGE.",
        sampleText="Hasat Et! Seviye Atladın · Level Up! Harvest ₺1250",
    )
    if not linked:
        n.update(typographicFamily=FAMILY, typographicSubfamily=style)
    return n


EXTRA = {"periodcentered": [0xB7, 0x2219], "hyphen": [0x2D, 0xAD, 0x2010, 0x2011], "space": [0x20, 0xA0],
         "uni20BA": [0x20BA], "dotlessj": [0x237], "minus": [0x2212], "slash": [0x2F],
         "cedilla": [0xB8], "fraction": [0x2044],
         "Idotaccent.ss01": [0xE000],  # also reachable in engines without OpenType features
         "one.pnum": []}


def assemble(style="Display"):
    """name -> (shape at final position, advance)."""
    glyphs, accented = tape.instance(STYLES[style][0])
    out = {}
    for n, (shape, lsb, rsb, width) in glyphs.items():
        if not shape:
            out[n] = ([], round(width), 0)
            continue
        x0, _, x1, _ = geom.bounds(shape)
        if width:
            dx = (width - (x1 - x0)) / 2 - x0
        else:
            dx, width = lsb - x0, round(lsb + x1 - x0 + rsb)
        out[n] = (geom.move(shape, dx), round(width), dx)
    for n, (shape, base, pad) in accented.items():
        _, w, dx = out[base]
        out[n] = (geom.move(shape, dx + round(pad)), w + 2 * round(pad), dx + pad)
    return {n: (geom.add_extrema(s), w) for n, (s, w, _) in out.items()}


def notdef():
    return geom.minus(geom.rect(60, 0, 540, 700), geom.rect(150, 90, 450, 610)), 600


def unicodes(n):
    return EXTRA[n] if n in EXTRA else [AGL2UV[n]]


def cmap_for(names):
    cm = {}
    for n in names:
        for u in unicodes(n):
            cm[u] = n
    return cm


def hint_zones(t):
    """Alignment zones and typical stem weights for the CFF hinter."""
    vv, hh = round(90 + 78 * t), round(76 + 50 * t)
    return dict(BlueValues=[-12, 0, 520, 532, 700, 712, 748, 757], OtherBlues=[-196, -184],
                StdVW=vv, StdHW=hh, StemSnapV=[vv, round(98 + 88 * t)], StemSnapH=[hh, round(84 + 64 * t)])


def hint(path):
    """Fit stems and heights to the pixel grid for low-resolution screens."""
    tmp = path.with_suffix(".tmp" + path.suffix)
    if path.suffix == ".ttf":
        ttfautohint.ttfautohint(in_file=str(path), out_file=str(tmp), no_info=True, hinting_range_min=8,
                                hinting_range_max=48, hinting_limit=120)
    else:
        subprocess.run(["otfautohint", "-p", "1", "-o", str(tmp), str(path)], check=True, capture_output=True)
    f = TTFont(tmp, recalcTimestamp=False)
    f["head"].created = f["head"].modified = EPOCH + 2082844800
    f.save(path)
    tmp.unlink()


def build(kind, style, data, order, cmap, fea):
    meta, weight = names(style), STYLES[style][1]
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
        fb.setupCFF(meta["psName"], {"FullName": meta["fullName"], "FamilyName": FAMILY, "Weight": CFF_WEIGHT[weight],
                                     "version": VERSION, "Notice": meta["copyright"]}, drawn, hint_zones(STYLES[style][0]))
        bb = {n: drawn[n].calcBounds(None) or (0, 0, 0, 0) for n in order}
        lsb = {n: round(b[0]) for n, b in bb.items()}
        ymax, ymin = round(max(b[3] for b in bb.values())), round(min(b[1] for b in bb.values()))
    fb.setupHorizontalMetrics({n: (data[n][1], lsb[n]) for n in order})
    fb.setupHorizontalHeader(ascent=ASCENT, descent=DESCENT, lineGap=0)
    fb.setupNameTable({k: {"en": s} for k, s in meta.items()}, mac=False)
    fb.setupOS2(version=4, usWeightClass=weight, usWidthClass=5, fsType=0, achVendID="TMGE",
                fsSelection=0x80 | (0x20 if style == "Bold" else 0x40),  # USE_TYPO_METRICS | BOLD or REGULAR
                sTypoAscender=ASCENT, sTypoDescender=DESCENT, sTypoLineGap=0,
                usWinAscent=max(ASCENT, ymax), usWinDescent=max(-DESCENT, -ymin),
                sxHeight=X_HEIGHT, sCapHeight=CAP_HEIGHT, usDefaultChar=0, usBreakChar=32,
                yStrikeoutPosition=270, yStrikeoutSize=110)
    fb.setupPost(underlinePosition=-100, underlineThickness=100, keepGlyphNames=True)
    f = fb.font
    os2 = f["OS/2"]
    os2.recalcUnicodeRanges(f)
    os2.recalcCodePageRanges(f)
    os2.recalcAvgCharWidth(f)
    p = os2.panose
    p.bFamilyType, p.bSerifStyle, p.bWeight, p.bProportion = 2, 15, {400: 5, 500: 6, 700: 8, 800: 9}[weight], 2
    f["head"].fontRevision = float(VERSION)
    f["head"].created = f["head"].modified = EPOCH + 2082844800
    f["head"].macStyle = 1 if style == "Bold" else 0
    f.recalcTimestamp = False
    addOpenTypeFeaturesFromString(f, fea)
    path = ROOT / "fonts" / kind / f"FarmeviSans-{style}.{kind}"
    path.parent.mkdir(parents=True, exist_ok=True)
    f.save(path)
    hint(path)
    return path


def build_style(style):
    data = assemble(style)
    data[".notdef"] = notdef()
    glyphs = sorted((n for n in data if n != ".notdef"), key=lambda n: (unicodes(n) or [0xF000])[0])
    order = [".notdef"] + glyphs
    cmap = cmap_for(glyphs)
    fea = kerning.features(data, STYLES[style][0])
    out = ROOT / "sources" / "generated" / f"{style}.fea"
    out.parent.mkdir(exist_ok=True)
    out.write_text(fea, encoding="utf-8")
    ttf = build("ttf", style, data, order, cmap, fea)
    otf = build("otf", style, data, order, cmap, fea)
    w = TTFont(ttf, recalcTimestamp=False)
    w.flavor = "woff2"
    woff = ROOT / "fonts" / "woff2" / f"FarmeviSans-{style}.woff2"
    woff.parent.mkdir(parents=True, exist_ok=True)
    w.save(woff)
    print(f"{style:8} {len(order)} glyphs, {len(cmap)} code points:",
          ", ".join(f"{p.suffix[1:]} {p.stat().st_size / 1024:.1f} KB" for p in (ttf, otf, woff)))


if __name__ == "__main__":
    with ProcessPoolExecutor() as ex:
        list(ex.map(build_style, STYLES))
