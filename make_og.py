#!/usr/bin/env python3
"""Generate public/og.png (1200x630 share-card art): deep navy ink, champagne rules,
wine-glass motif (champagne outline + bordeaux fill), serif wordmark, factual teaser
line from the opening announcement. Shop identity only — no builder/preview markers,
no invented facts."""
from PIL import Image, ImageDraw, ImageFont

W, H = 1200, 630
INK = (20, 25, 39); INK2 = (28, 35, 52)
CREAM = (242, 237, 224); DIMD = (185, 192, 208)
WINE = (123, 45, 63); CHAMP = (198, 161, 91); CHAMP2 = (168, 132, 63)

def font(sz, serif=True):
    cands = ["Iowan Old Style.ttc", "Georgia.ttf", "Times New Roman.ttf", "Palatino.ttc"] if serif else ["Helvetica.ttc"]
    for p in cands:
        try:
            return ImageFont.truetype(p, sz)
        except Exception:
            pass
    return ImageFont.load_default()

im = Image.new("RGB", (W, H), INK)
d = ImageDraw.Draw(im)

# subtle diagonal pinstripe texture (matches hero CSS)
import math
for x in range(-H, W, 26):
    d.line((x, H, x + H, 0), fill=INK2, width=1)

# champagne rails top/bottom
for band0 in (0, H - 10):
    d.rectangle((0, band0, W, band0 + 4), fill=CHAMP)
    d.rectangle((0, band0 + 4, W, band0 + 10), fill=WINE)

# wine-glass motif, right side: V-bowl outline + stem + base, bordeaux fill in bowl
cx, cy = 1010, 250
bowl = [(cx - 78, cy - 130), (cx + 78, cy - 130), (cx + 16, cy - 8), (cx + 9, cy + 52), (cx - 9, cy + 52), (cx - 16, cy - 8)]
wine_fill = [(cx - 58, cy - 78), (cx + 58, cy - 78), (cx + 14, cy - 12), (cx + 8, cy + 8), (cx - 8, cy + 8), (cx - 14, cy - 12)]
d.polygon(wine_fill, fill=WINE)
d.polygon(bowl, outline=CHAMP)
d.line((cx, cy + 52, cx, cy + 118), fill=CHAMP, width=5)
d.ellipse((cx - 52, cy + 112, cx + 52, cy + 132), outline=CHAMP, width=4)

x0 = 76
d.text((x0, 74), "COCKEYSVILLE  ·  MARYLAND", font=font(23, False), fill=CHAMP)
d.text((x0, 118), "GPT Wine & Spirits", font=font(88), fill=CREAM)
d.text((x0, 238), "WINE & SPIRITS STORE", font=font(30, False), fill=(198, 161, 91))
# rule
d.rectangle((x0, 302, x0 + 420, 305), fill=INK2)
d.rectangle((x0, 302, x0 + 140, 305), fill=WINE)
d.text((x0, 332), "A wide range of alcoholic and", font=font(33), fill=CREAM)
d.text((x0, 378), "non-alcoholic drink specialties", font=font(33), fill=CREAM)
d.text((x0, 428), "per the opening announcement", font=font(24), fill=DIMD)

# bottom fact line
d.text((x0, 506), "OPENING BY YEAR-END 2026 — HUNT VALLEY EXCHANGE", font=font(24, False), fill=CREAM)
d.text((x0, 544), "11060 YORK ROAD, COCKEYSVILLE, MD 21030", font=font(21, False), fill=DIMD)

im.save("/Users/rleon/.hermes/projects/websites/sites/gpt-wine-spirits-cockeysville/public/og.png", "PNG", optimize=True)
print("og.png 1200x630 written")
