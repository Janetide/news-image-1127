#!/usr/bin/env python3
"""Draw the referral ad for the 27 November front page, 1024x768.

Fresh code for this day only; deterministic (fixed seed, no clock).
"""
import random

from PIL import Image, ImageDraw, ImageFont

W, H = 1024, 768
NAVY = (21, 42, 69)
GOLD = (201, 162, 39)
PAPER = (246, 241, 230)
INK = (28, 39, 51)
RED = (179, 32, 44)

SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def main():
    img = Image.new("RGB", (W, H), NAVY)
    d = ImageDraw.Draw(img)
    d.rectangle([14, 14, W - 14, H - 14], outline=GOLD, width=3)
    d.text((60, 70), "THE WORLD IN", font=ImageFont.truetype(SERIF, 64),
           fill=(255, 255, 255))
    d.text((60, 140), "ONE PAGE", font=ImageFont.truetype(SERIF, 64),
           fill=GOLD)
    d.text((60, 240), "FRIDAY 27 NOVEMBER 2026",
           font=ImageFont.truetype(BOLD, 26), fill=(255, 255, 255))
    d.line([60, 300, W - 60, 300], fill=GOLD, width=2)
    lines = [
        ("400", "flights axed by the Thanksgiving storm"),
        ("100K", "reservists called up in Britain"),
        ("727", "km/h: a new drone speed record"),
    ]
    y = 340
    for big, small in lines:
        d.text((60, y), big, font=ImageFont.truetype(BOLD, 40), fill=GOLD)
        d.text((240, y + 12), small, font=ImageFont.truetype(SANS, 24),
               fill=(220, 228, 238))
        y += 76
    d.rectangle([60, 600, W - 60, 690], fill=GOLD)
    d.text((80, 622), "Read the day in one image  \u2014  make.fun",
           font=ImageFont.truetype(BOLD, 26), fill=NAVY)
    d.text((80, 656), "Referral code: trfjt22d",
           font=ImageFont.truetype(SANS, 20), fill=NAVY)
    rng = random.Random(27112026)
    for _ in range(40):
        sx = rng.randrange(30, W - 30)
        sy = rng.randrange(30, 220)
        r = rng.choice([1, 2])
        d.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    img.save("ad.png", optimize=True)


if __name__ == "__main__":
    main()
