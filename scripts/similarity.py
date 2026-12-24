#!/usr/bin/env python3
"""Compare the letterforms with popular open fonts from the npm registry.

    python scripts/similarity.py CACHE_DIR     # writes docs/similarity.md

Every glyph is scaled to the same cap height, centred, and compared by
overlap (intersection over union). Two calibration rows show how known
relatives score. A technical screen, not a legal opinion.
"""
import io
import json
import re
import sys
import tarfile
import urllib.request
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
from pathlib import Path

import numpy as np
from fontTools.ttLib import TTFont
from PIL import Image, ImageDraw, ImageFont

ROOT = Path(__file__).resolve().parent.parent
CHARS = "ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789"
FAMILIES = """nunito nunito-sans fredoka baloo-2 rubik quicksand varela-round m-plus-rounded-1c poppins montserrat
montserrat-alternates raleway lato open-sans roboto inter work-sans mulish cabin catamaran hind mukta fira-sans source-sans-3
noto-sans ubuntu dosis comfortaa asap asap-condensed signika signika-negative exo-2 titillium-web oxygen karla barlow manrope
dm-sans plus-jakarta-sans outfit urbanist lexend lexend-deca sora red-hat-display red-hat-text be-vietnam-pro figtree
public-sans encode-sans encode-sans-semi-expanded overpass alegreya-sans merriweather-sans pt-sans istok-web maven-pro
kanit prompt sarabun mitr k2d niramit athiti capriola carter-one lilita-one chewy luckiest-guy bubblegum-sans grandstander
sniglet paytone-one passion-one secular-one changa cairo tajawal almarai mada heebo assistant varela convergence andika
basic amaranth averia-sans-libre palanquin palanquin-dark martel-sans sen epilogue jost league-spartan albert-sans
commissioner readex-pro onest golos-text wix-madefor-display hanken-grotesk schibsted-grotesk instrument-sans""".split()


def fetch(family, cache):
    dst = cache / family
    if not (dst / "ok").exists():
        dst.mkdir(parents=True, exist_ok=True)
        try:
            meta = json.load(urllib.request.urlopen(f"https://registry.npmjs.org/@fontsource/{family}/latest", timeout=30))
            raw = urllib.request.urlopen(meta["dist"]["tarball"], timeout=90).read()
        except Exception as e:  # noqa: BLE001 - a missing family is reported, not fatal
            return family, str(e)
        with tarfile.open(fileobj=io.BytesIO(raw)) as t:
            for m in t:
                k = re.search(r"-latin-(\d+)-normal\.woff2$", m.name)
                if k and m.isfile():
                    f = TTFont(io.BytesIO(t.extractfile(m).read()))
                    f.flavor = None
                    f.save(dst / f"{k[1]}.ttf")
        (dst / "ok").touch()
    return family, None


def masks(path):
    f = ImageFont.truetype(str(path), 200)
    b = f.getbbox("H", anchor="ls")
    f = ImageFont.truetype(str(path), round(200 * 140 / -b[1]))
    out = {}
    for c in CHARS:
        im = Image.new("L", (360, 260))
        l, _, r, _ = f.getbbox(c, anchor="ls")
        ImageDraw.Draw(im).text((180 - (l + r) / 2, 190), c, font=f, fill=255, anchor="ls")
        out[c] = np.asarray(im) > 127
    return out


def iou(a, b):
    best = 0
    for dx in (-2, -1, 0, 1, 2):
        s = np.roll(b, dx, 1)
        best = max(best, (a & s).sum() / max((a | s).sum(), 1))
    return best


def score(args):
    ours, theirs, label = args
    a, b = masks(ours), masks(theirs)
    v = {c: iou(a[c], b[c]) for c in CHARS}
    return label, sum(v.values()) / len(v), sorted((c for c in v if v[c] > .95), key=lambda c: -v[c])


def main():
    cache = Path(sys.argv[1])
    with ThreadPoolExecutor(12) as ex:
        got = list(ex.map(lambda f: fetch(f, cache), FAMILIES))
    failed = [f for f, e in got if e]
    fams = [f for f, e in got if not e and list((cache / f).glob("*.ttf"))]
    jobs = []
    for style in ("Regular", "Medium", "Bold", "Display"):
        ours = ROOT / f"fonts/ttf/FarmeviSans-{style}.ttf"
        ink = sum(m.sum() for m in masks(ours).values())
        for f in fams:  # compare with the weight closest in actual blackness
            files = sorted((cache / f).glob("*.ttf"))
            near = min(files, key=lambda p: abs(sum(m.sum() for m in masks(p).values()) - ink)) if len(files) > 1 else files[0]
            jobs.append((ours, near, (style, f, near.stem)))
    cal = [("nunito", "nunito-sans", "700"), ("lexend", "lexend-deca", "400")]
    cal = [(cache / a / f"{w}.ttf", cache / b / f"{w}.ttf", ("ref", f"{a} / {b}", w)) for a, b, w in cal
           if (cache / a / f"{w}.ttf").exists() and (cache / b / f"{w}.ttf").exists()]
    with ProcessPoolExecutor() as ex:
        res = list(ex.map(score, cal + jobs, chunksize=4))
    md = ["# Benzerlik taraması", "",
          f"Farmevi Sans, npm/Fontsource üzerindeki {len(fams)} açık font ailesiyle harf harf karşılaştırıldı (A-Z, a-z, 0-9; aynı büyük harf yüksekliği, en yakın koyuluk).",
          "Puan, iki harfin üst üste binme oranıdır: 100 aynı biçim demektir. Teknik bir ön taramadır, hukuki görüş değildir; ticari (kapalı) fontları kapsamaz.", "",
          "| Ağırlık | En yakın aileler (ortalama) | %95 üstü örtüşen harfler |", "|---|---|---|"]
    for lab, m, hi in res:
        if lab[0] == "ref":
            md.append(f"| Kıyas: bilinen akrabalar | {lab[1]} {lab[2]}: {m * 100:.1f} | {len(hi)}/62 |")
    top = {}
    for style in ("Regular", "Medium", "Bold", "Display"):
        r = sorted((x for x in res if x[0][0] == style), key=lambda x: -x[1])[:5]
        top[style] = r
        md.append(f"| {style} | " + ", ".join(f"{l[1]} {l[2]}: {m * 100:.1f}" for l, m, _ in r) + " | " +
                  "; ".join(f"{l[1]}: {' '.join(h) or '-'}" for l, _, h in r[:3]) + " |")
    if failed:
        md += ["", "İndirilemeyen: " + ", ".join(failed)]
    (ROOT / "docs/similarity.md").write_text("\n".join(md) + "\n", encoding="utf-8")
    print("\n".join(md))


if __name__ == "__main__":
    main()
