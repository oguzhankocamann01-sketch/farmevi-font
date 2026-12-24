#!/usr/bin/env python3
"""Embed the four built WOFF2 files into preview/index.html (a single offline file)."""
import base64
import json
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
STYLES = [("Regular", 400), ("Medium", 500), ("Bold", 700), ("Display", 800)]
PROBE = "Hasat Et AVTaYo ĞŞİıçöü ₺1250"
GROUPS = [("Büyük harfler", "ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZ"), ("Küçük harfler", "abcçdefgğhıijklmnoöpqrsştuüvwxyz"),
          ("Rakamlar", "0123456789"), ("Para birimleri", "₺$€£¥¢"), ("Matematik", "+−×÷=≠<>≤≥±≈~^%‰√∞°⁄")]


def probe_width(ttf):
    font = hb.Font(hb.Face(ttf.read_bytes()))
    buf = hb.Buffer()
    buf.add_str(PROBE)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    return sum(p.x_advance for p in buf.glyph_positions)


def main():
    ttf = {n: ROOT / f"fonts/ttf/FarmeviSans-{n}.ttf" for n, _ in STYLES}
    fonts = {n: TTFont(p) for n, p in ttf.items()}
    f = fonts["Display"]
    cmap = f.getBestCmap()
    used = {ord(c) for _, s in GROUPS for c in s}
    skip = {0x20, 0xA0, 0xAD, 0x2010, 0x2011, 0x2219}
    rest = [u for u in sorted(cmap) if u not in used and u not in skip]
    groups = [(n, [ord(c) for c in s]) for n, s in GROUPS]
    groups += [("Noktalama ve semboller", [u for u in rest if not chr(u).isalpha()]),
               ("Ek harfler", [u for u in rest if chr(u).isalpha()])]
    data = dict(probe=PROBE, probeWidth={n: probe_width(p) for n, p in ttf.items()}, styles=STYLES, groups=groups,
                adv={w: {u: fonts[n]["hmtx"][g][0] for u, g in cmap.items()} for n, w in STYLES})
    faces = "\n".join(
        '@font-face{font-family:"Farmevi Sans";font-weight:%d;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}'
        % (w, base64.b64encode((ROOT / f"fonts/woff2/FarmeviSans-{n}.woff2").read_bytes()).decode()) for n, w in STYLES)
    html = (ROOT / "preview/template.html").read_text(encoding="utf-8")
    for k, v in {"__FACES__": faces, "__DATA__": json.dumps(data, ensure_ascii=False),
                 "__VERSION__": f["name"].getDebugName(5).split()[-1], "__GLYPHS__": str(len(f.getGlyphOrder())),
                 "__CODES__": str(len(cmap))}.items():
        assert k in html, k
        html = html.replace(k, v)
    out = ROOT / "preview/index.html"
    out.write_text(html, encoding="utf-8")
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
