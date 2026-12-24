#!/usr/bin/env python3
"""Render proof sheets from the built TTFs with FreeType (via Pillow).

    python scripts/specimen.py                         # docs/specimen.png
    python scripts/specimen.py OUT SIZE STYLE:TEXT...  # ad-hoc proof
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
STYLES = ("Regular", "Medium", "Bold", "Display")


def sheet(out, size, rows, w=2000, bg="#0b0f0c", fg="#ffffff", lh=1.25):
    im = Image.new("RGB", (w, int(size * lh * len(rows)) + 40), bg)
    d = ImageDraw.Draw(im)
    for i, (style, text) in enumerate(rows):
        f = ImageFont.truetype(str(ROOT / f"fonts/ttf/FarmeviSans-{style}.ttf"), size)
        d.text((30, 20 + i * size * lh), text, font=f, fill=fg)
    im.save(out)


if __name__ == "__main__":
    if len(sys.argv) > 3:
        sheet(sys.argv[1], int(sys.argv[2]), [a.split(":", 1) for a in sys.argv[3:]])
    else:
        rows = [(s, t) for t in ("Hasat Et · Seviye Atladın! ₺1.250", "Harvest · Level Up! ÇĞİÖŞÜ çğıöşü") for s in STYLES]
        rows += [("Display", t) for t in ("ABCÇDEFGĞHIİJKLMNO", "ÖPQRSŞTUÜVWXYZ", "abcçdefgğhıijklmnoö", "pqrsştuüvwxyz", "0123456789 ₺$€£ +−×÷=%")]
        sheet(ROOT / "docs/specimen.png", 100, rows)
