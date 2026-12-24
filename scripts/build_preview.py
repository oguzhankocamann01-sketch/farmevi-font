#!/usr/bin/env python3
"""Embed the built WOFF2 into preview/index.html (a single offline file)."""
import base64
import json
from pathlib import Path

import uharfbuzz as hb
from fontTools.ttLib import TTFont

ROOT = Path(__file__).resolve().parent.parent
WOFF = ROOT / "fonts/woff2/FarmeviSans-Display.woff2"
TTF = ROOT / "fonts/ttf/FarmeviSans-Display.ttf"
PROBE = "Hasat Et AVTaYo ĞŞİıçöü ₺1250"
GROUPS = [("Büyük harfler", "ABCÇDEFGĞHIİJKLMNOÖPQRSŞTUÜVWXYZ"), ("Küçük harfler", "abcçdefgğhıijklmnoöpqrsştuüvwxyz"),
          ("Rakamlar", "0123456789"), ("Para birimleri", "₺$€£¥¢"), ("Matematik", "+−×÷=≠<>≤≥±≈~^%‰√∞°⁄")]


def main():
    f = TTFont(TTF)
    cmap = f.getBestCmap()
    used = {ord(c) for _, s in GROUPS for c in s}
    skip = {0x20, 0xA0, 0xAD, 0x2010, 0x2011, 0x2219}
    rest = [u for u in sorted(cmap) if u not in used and u not in skip]
    groups = [(n, [ord(c) for c in s]) for n, s in GROUPS]
    groups += [("Noktalama ve semboller", [u for u in rest if not chr(u).isalpha()]),
               ("Ek harfler", [u for u in rest if chr(u).isalpha()])]
    font = hb.Font(hb.Face(TTF.read_bytes()))
    buf = hb.Buffer()
    buf.add_str(PROBE)
    buf.guess_segment_properties()
    hb.shape(font, buf)
    data = dict(probe=PROBE, probeWidth=sum(p.x_advance for p in buf.glyph_positions), groups=groups,
                adv={u: f["hmtx"][n][0] for u, n in cmap.items()})
    html = (ROOT / "preview/template.html").read_text(encoding="utf-8")
    for k, v in {"__WOFF2__": base64.b64encode(WOFF.read_bytes()).decode(), "__DATA__": json.dumps(data, ensure_ascii=False),
                 "__VERSION__": f["name"].getDebugName(5).split()[-1], "__GLYPHS__": str(len(f.getGlyphOrder())),
                 "__CODES__": str(len(cmap))}.items():
        assert k in html
        html = html.replace(k, v)
    out = ROOT / "preview/index.html"
    out.write_text(html, encoding="utf-8")
    print(f"{out.relative_to(ROOT)}  {out.stat().st_size / 1024:.0f} KB")


if __name__ == "__main__":
    main()
