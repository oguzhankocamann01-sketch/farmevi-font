"""Render proof sheets from a built font file with FreeType (via Pillow)."""
import sys
from PIL import Image, ImageDraw, ImageFont


def sheet(font, lines, out, size=110, w=2000, bg="#3a2118", fg="#fff6e2", lh=1.25):
    f = ImageFont.truetype(font, size)
    im = Image.new("RGB", (w, int(size * lh * len(lines)) + 40), bg)
    d = ImageDraw.Draw(im)
    for i, t in enumerate(lines):
        d.text((30, 20 + i * size * lh), t, font=f, fill=fg)
    im.save(out)


if __name__ == "__main__":
    sheet(sys.argv[1], sys.argv[4:], sys.argv[2], int(sys.argv[3]))
