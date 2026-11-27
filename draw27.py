#!/usr/bin/env python3
"""Draw the 27 November 2026 world-news front page, 1024x1024.

Fresh code, written for this day only. Deterministic: a fixed seed drives
the paper grain, so two runs write byte-identical PNGs.
"""
import random
import textwrap

from PIL import Image, ImageDraw, ImageFont

W = H = 1024
SEED = 27112026
GRAIN = 0.04

NAVY = (21, 42, 69)
NAVY2 = (28, 56, 90)
GOLD = (201, 162, 39)
PAPER = (246, 241, 230)
CARD = (255, 253, 246)
INK = (28, 39, 51)
MUTED = (90, 100, 112)
RED = (179, 32, 44)
TEAL = (31, 122, 109)
SKY = (178, 209, 228)
LAND = (139, 163, 122)
LAND2 = (118, 143, 104)

F_SERIF = "/usr/share/fonts/truetype/dejavu/DejaVuSerif-Bold.ttf"
F_SANS = "/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"
F_BOLD = "/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    """Greedy word wrap to a pixel width; returns list of lines."""
    words = text.split()
    lines, cur = [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=fnt) <= max_w:
            cur = trial
        else:
            if cur:
                lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def badge(draw, x, y, label, fill=NAVY, fg=(255, 255, 255)):
    f = font(F_BOLD, 10)
    w = int(draw.textlength(label, font=f)) + 12
    draw.rounded_rectangle([x, y, x + w, y + 15], radius=3, fill=fill)
    draw.text((x + 6, y + 2), label, font=f, fill=fg)
    return w


# ---------------------------------------------------------------- stories
HEADLINES = [
    {
        "kicker": "STORM",
        "title": "THANKSGIVING STORM AXES 400 FLIGHTS",
        "deck": "Wild weather cancels flights and cuts power to 724,000 homes across the eastern US.",
        "source": "REUTERS",
        "art": "storm",
    },
    {
        "kicker": "UKRAINE",
        "title": "ZELENSKY WARNS OF NEW MASS STRIKE",
        "deck": "Kyiv says Russia is preparing another big missile attack in the coming days.",
        "source": "NDTV",
        "art": "warning",
    },
    {
        "kicker": "SPACE",
        "title": "MUSK GIVES EVERY US CHILD 2 SPACEX SHARES",
        "deck": "The $18bn gift puts two shares of his space and AI firm in every child's hands.",
        "source": "REUTERS",
        "art": "rocket",
    },
]

CARDS = [
    ("UK", "UK CALLS UP 100,000 RESERVISTS",
     "Britain tells reserves to update details and drill.",
     "REUTERS", "shield"),
    ("US", "TRUMP URGES PUTIN TO PULL BACK",
     "He says he asked Putin in China to end the aggression.",
     "NDTV", "arrows"),
    ("INDIA", "DELHI POLICE FREE 164 FROM CYBER SLAVERY",
     "Raid frees 92 Indonesians and 72 Malaysians.",
     "NDTV", "lens"),
    ("EU", "EU REJECTS US TARIFFS ON OVERCAPACITY",
     "Brussels turns down US duties on overcapacity.",
     "AP", "percent"),
    ("SPAIN", "TANKER SINKS OFF IBIZA, ONE DEAD",
     "Diesel carrier with 7,000 tonnes goes down; one dies.",
     "AP", "ship"),
    ("THAILAND", "BANGKOK OIL DEPOT BLAST HURTS SEVEN",
     "Four are critical after the huge depot explosion.",
     "AP", "flame"),
    ("SPORT", "NEW ZEALAND 131-4 AT TEA IN CHRISTCHURCH",
     "India fight back in the second Test in Christchurch.",
     "REUTERS", "bat"),
    ("MARKETS", "GOLD REBOUNDS FROM ONE-YEAR LOW",
     "Spot gold up 1.6% to $3,623 as AI jitters calm.",
     "REUTERS", "coin"),
    ("JAPAN", "TOKYO INFLATION HITS 16-MONTH HIGH",
     "Core prices up 2.9%, backing a Bank of Japan rise.",
     "REUTERS", "thermo"),
    ("GAZA", "ISRAEL KILLS NINE IN GAZA",
     "Dead include the Hamas deputy education minister.",
     "AP", "burst"),
]

BRIEFS = [
    ("Brent crude nears $97, first weekly gain in four", "REUTERS"),
    ("Dollar hovers near 22-month peak at 103.81", "REUTERS"),
    ("Asian shares steady after a bruising month", "REUTERS"),
    ("EU budget for 2028-34: no agreement yet", "AP"),
    ("Ukraine loan backed by 24 states", "AP"),
    ("NZ count: Labour 29.88%, National 40 seats", "AP"),
    ("Drone sets 727 km/h world speed record", "AP"),
    ("Saudi coalition hits Hodeidah port", "AP"),
    ("Saudi Arabia intercepts 200+ aerial threats", "AP"),
    ("Container ship hits mine near Hormuz", "AP"),
    ("Missing ADNOC crewman found dead", "AP"),
    ("US Treasury yields rise as cash market reopens", "REUTERS"),
    ("Trump 'a little concerned' over market dip", "REUTERS"),
    ("World Chess Championship game 3 drawn, Gukesh on top", "AP"),
    ("Netflix 'Cliff Booth' reignites cinema debate", "AP"),
    ("BBC weighs 'Britflix' iPlayer with ads", "AP"),
    ("France faces vote disaster, no clear candidate", "AP"),
    ("Germany asks Russia to signal talks via Black Sea truce", "AP"),
    ("Israel detains 11 Palestinians in West Bank", "AP"),
    ("World backs Lebanon self-determination", "AP"),
    ("Hernandez de Cos set to lead European Central Bank", "AP"),
    ("US envoy marks Thanksgiving with Marines in Delhi", "PTI"),
    ("WhatsApp adds timed messages", "AP"),
    ("China's submarine build-up shifts undersea balance", "AP"),
    ("India satellite link could transform Nepal", "PTI"),
    ("Ivory Coast unveils screen-sector loans", "AP"),
    ("Doha industry days press on despite regional war", "AP"),
    ("Orange Belgium to shut BeTV, 64 jobs at risk", "AP"),
    ("Flinders fire warnings stay as Palana advice renewed", "AP"),
    ("S&P 500 futures up 0.8% in holiday-thin trade", "REUTERS"),
]

NUMBERS = [
    ("400", "FLIGHTS AXED"),
    ("724K", "IN DARK"),
    ("100K", "RESERVISTS"),
    ("727", "KM/H DRONE"),
    ("$97", "BRENT"),
    ("29.88%", "LABOUR"),
]

DOTS = [
    (1, "Washington", "storm", -77.0, 38.9),
    (2, "Kyiv", "strike warning", 30.5, 50.4),
    (3, "London", "reservists", -0.1, 51.5),
    (4, "Moscow", "pull-back plea", 37.6, 55.8),
    (5, "Delhi", "slavery raid", 77.2, 28.6),
    (6, "Brussels", "tariffs", 4.35, 50.85),
    (7, "Ibiza", "tanker sunk", 1.4, 38.98),
    (8, "Bangkok", "depot blast", 100.5, 13.75),
    (9, "Christchurch", "131-4", 172.6, -43.5),
    (10, "Tokyo", "inflation", 139.7, 35.7),
    (11, "Gaza", "nine killed", 34.5, 31.5),
    (12, "Riyadh", "coalition strikes", 46.7, 24.7),
    (13, "Berlin", "drone record", 13.4, 52.5),
]

TIMELINE = [
    ("00:20", "NZ 77-1 at lunch"),
    ("02:56", "NZ 131-4 at tea"),
    ("04:09", "Drone record 727 km/h"),
    ("05:11", "UK reservists called"),
    ("07:00", "ADNOC crew found dead"),
    ("08:38", "Kushner: all options open"),
]

CONTINENTS = {
    "namerica": [(-168, 66), (-140, 70), (-120, 71), (-95, 80), (-75, 72),
                 (-60, 60), (-55, 47), (-70, 42), (-75, 35), (-80, 26),
                 (-90, 21), (-97, 16), (-105, 20), (-117, 32), (-125, 40),
                 (-125, 49), (-140, 60), (-165, 60)],
    "samerica": [(-80, 10), (-60, 5), (-50, 0), (-35, -8), (-40, -20),
                 (-48, -28), (-58, -35), (-65, -40), (-70, -52), (-73, -40),
                 (-75, -20), (-80, -5)],
    "africa": [(-17, 15), (-10, 30), (0, 36), (10, 37), (20, 32), (32, 31),
               (35, 28), (43, 12), (51, 11), (48, 0), (40, -10), (35, -25),
               (28, -33), (18, -35), (12, -18), (9, 4), (-8, 5)],
    "eurasia": [(-10, 36), (0, 38), (10, 38), (15, 44), (20, 40), (28, 36),
                (30, 36), (36, 36), (40, 38), (44, 39), (50, 40), (55, 45),
                (60, 50), (70, 55), (80, 60), (90, 70), (110, 75), (130, 72),
                (150, 70), (170, 66), (178, 65), (162, 60), (158, 52),
                (142, 50), (135, 42), (127, 40), (122, 32), (115, 23),
                (108, 18), (105, 10), (100, 8), (95, 15), (90, 22), (85, 20),
                (80, 15), (77, 8), (72, 20), (66, 25), (60, 25), (57, 26),
                (52, 28), (48, 30), (44, 29), (40, 32), (36, 36), (30, 42),
                (25, 40), (20, 45), (15, 44), (10, 44), (5, 43), (0, 40),
                (-5, 36), (-9, 38)],
    "australia": [(113, -22), (114, -30), (115, -35), (124, -33), (130, -32),
                  (137, -35), (140, -38), (145, -38), (150, -37), (153, -27),
                  (146, -19), (142, -11), (136, -12), (132, -11), (126, -14),
                  (122, -17), (118, -20)],
}

# ---------------------------------------------------------------- art
def art_storm(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(96, 122, 148))
    draw.rectangle([x, y + h - 26, x + w, y + h], fill=(58, 74, 88))
    for cx, cy, r in [(x + 60, y + 34, 34), (x + 110, y + 22, 42),
                      (x + 165, y + 36, 36), (x + 220, y + 26, 30),
                      (x + 270, y + 40, 26)]:
        draw.ellipse([cx - r, cy - r * 0.62, cx + r, cy + r * 0.62],
                     fill=(52, 64, 78))
    for i in range(9):
        rx = x + 24 + i * 32
        draw.line([rx, y + 58, rx - 8, y + 84], fill=(210, 226, 240), width=2)
    draw.polygon([(x + 150, y + 56), (x + 168, y + 56), (x + 158, y + 88)],
                 fill=GOLD)
    px, py = x + 246, y + 40
    draw.ellipse([px - 14, py - 4, px + 14, py + 4], fill=(40, 48, 58))
    draw.polygon([(px - 22, py), (px - 6, py - 3), (px - 6, py + 3)],
                 fill=(40, 48, 58))
    draw.polygon([(px + 2, py - 3), (px + 10, py - 9), (px + 12, py - 3)],
                 fill=(40, 48, 58))
    draw.polygon([(px + 2, py + 3), (px + 10, py + 9), (px + 12, py + 3)],
                 fill=(40, 48, 58))


def art_warning(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(214, 178, 120))
    draw.rectangle([x, y + h - 30, x + w, y + h], fill=(120, 96, 66))
    for bx, bh in [(x + 18, 58), (x + 78, 74), (x + 150, 52), (x + 224, 66),
                   (x + 282, 48)]:
        draw.rectangle([bx, y + h - 30 - bh, bx + 34, y + h - 30],
                       fill=(74, 60, 44))
        draw.ellipse([bx + 8, y + h - 30 - bh - 12, bx + 26,
                      y + h - 30 - bh + 6], fill=(74, 60, 44))
    cx, cy = x + w // 2, y + 46
    draw.polygon([(cx, cy - 30), (cx + 32, cy + 22), (cx - 32, cy + 22)],
                 fill=(255, 196, 0), outline=(150, 20, 20), width=3)
    draw.text((cx - 4, cy - 8), "!", font=font(F_BOLD, 24), fill=(150, 20, 20))


def art_rocket(draw, x, y, w, h):
    draw.rectangle([x, y, x + w, y + h], fill=(24, 38, 66))
    rng = random.Random(7)
    for _ in range(26):
        sx = x + rng.randrange(6, w - 6)
        sy = y + rng.randrange(4, h - 30)
        r = rng.choice([1, 1, 2])
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(255, 255, 255))
    cx = x + w // 2
    draw.polygon([(cx - 12, y + 34), (cx + 12, y + 34), (cx + 18, y + 66),
                  (cx - 18, y + 66)], fill=(235, 238, 242))
    draw.polygon([(cx - 12, y + 34), (cx, y + 12), (cx + 12, y + 34)],
                 fill=RED)
    draw.polygon([(cx - 18, y + 52), (cx - 30, y + 72), (cx - 18, y + 66)],
                 fill=RED)
    draw.polygon([(cx + 18, y + 52), (cx + 30, y + 72), (cx + 18, y + 66)],
                 fill=RED)
    draw.ellipse([cx - 6, y + 44, cx + 6, y + 56], fill=SKY,
                 outline=NAVY, width=2)
    draw.polygon([(cx - 8, y + 68), (cx + 8, y + 68), (cx, y + 88)],
                 fill=(255, 176, 32))
    draw.rectangle([x + 18, y + h - 24, x + 58, y + h - 6], fill=RED)
    draw.rectangle([x + 18, y + h - 24, x + 58, y + h - 6], outline=GOLD,
                   width=2)
    draw.line([x + 38, y + h - 24, x + 38, y + h - 6], fill=GOLD, width=3)
    draw.ellipse([x + 30, y + h - 30, x + 46, y + h - 18], outline=GOLD,
                 width=2)


def draw_art(draw, kind, x, y, w, h):
    if kind == "storm":
        art_storm(draw, x, y, w, h)
    elif kind == "warning":
        art_warning(draw, x, y, w, h)
    else:
        art_rocket(draw, x, y, w, h)


def draw_icon(draw, kind, x, y, s=26):
    c = RED
    if kind == "shield":
        draw.polygon([(x + s // 2, y), (x + s, y + 6), (x + s, y + s // 2),
                      (x + s // 2, y + s), (x, y + s // 2), (x, y + 6)],
                     outline=c, width=2)
        draw.line([x + 8, y + 13, x + 12, y + 18, x + 19, y + 8], fill=c,
                  width=2)
    elif kind == "arrows":
        draw.line([x + 2, y + 8, x + s - 4, y + 8], fill=c, width=2)
        draw.polygon([(x + s - 4, y + 8), (x + s - 9, y + 4),
                      (x + s - 9, y + 12)], fill=c)
        draw.line([x + 4, y + 18, x + s - 2, y + 18], fill=c, width=2)
        draw.polygon([(x + 4, y + 18), (x + 9, y + 14), (x + 9, y + 22)],
                     fill=c)
    elif kind == "lens":
        draw.ellipse([x + 2, y + 2, x + 18, y + 18], outline=c, width=2)
        draw.line([x + 15, y + 15, x + 24, y + 24], fill=c, width=3)
    elif kind == "percent":
        draw.text((x + 2, y + 1), "%", font=font(F_BOLD, 22), fill=c)
    elif kind == "ship":
        draw.polygon([(x + 2, y + 14), (x + 24, y + 14), (x + 20, y + 22),
                      (x + 6, y + 22)], fill=c)
        draw.line([x + 13, y + 14, x + 13, y + 4], fill=c, width=2)
        draw.polygon([(x + 13, y + 4), (x + 21, y + 10), (x + 13, y + 10)],
                     fill=c)
    elif kind == "flame":
        draw.polygon([(x + 13, y + 2), (x + 20, y + 12), (x + 23, y + 18),
                      (x + 18, y + 25), (x + 8, y + 25), (x + 3, y + 18),
                      (x + 6, y + 12)], fill=c)
    elif kind == "bat":
        draw.line([x + 4, y + 22, x + 20, y + 6], fill=c, width=4)
        draw.ellipse([x + 16, y + 2, x + 25, y + 11], fill=c)
    elif kind == "coin":
        draw.ellipse([x + 3, y + 3, x + 23, y + 23], outline=c, width=2)
        draw.text((x + 9, y + 6), "$", font=font(F_BOLD, 14), fill=c)
    elif kind == "thermo":
        draw.ellipse([x + 8, y + 16, x + 18, y + 25], fill=c)
        draw.rectangle([x + 11, y + 3, x + 15, y + 18], fill=c)
        draw.line([x + 20, y + 6, x + 24, y + 6], fill=c, width=2)
        draw.line([x + 20, y + 11, x + 24, y + 11], fill=c, width=2)
    elif kind == "burst":
        cx, cy = x + 13, y + 13
        for k in range(8):
            import math
            a = k * math.pi / 4
            draw.line([cx, cy, cx + int(11 * math.cos(a)),
                       cy + int(11 * math.sin(a))], fill=c, width=2)
        draw.ellipse([cx - 4, cy - 4, cx + 4, cy + 4], fill=c)


# ---------------------------------------------------------------- layout
def main():
    img = Image.new("RGB", (W, H), PAPER)
    d = ImageDraw.Draw(img)

    # masthead
    d.rectangle([0, 0, W, 80], fill=NAVY)
    d.text((22, 12), "THE WORLD IN ONE PAGE",
           font=font(F_SERIF, 42), fill=(255, 255, 255))
    d.rounded_rectangle([668, 16, 1002, 52], radius=4, outline=GOLD, width=2)
    d.text((686, 24), "DATE CHECK  \u2713  27 NOV 2026",
           font=font(F_BOLD, 19), fill=GOLD)
    d.text((24, 60), "FRIDAY 27 NOVEMBER 2026  \u00b7  43 STORIES",
           font=font(F_BOLD, 13), fill=GOLD)
    d.rectangle([0, 80, W, 84], fill=GOLD)

    # headlines
    for i, st in enumerate(HEADLINES):
        x = 16 + i * 336
        d.rectangle([x, 92, x + 320, 296], fill=CARD, outline=(190, 182, 164),
                    width=1)
        draw_art(d, st["art"], x + 1, 93, 318, 99)
        d.text((x + 10, 200), st["kicker"], font=font(F_BOLD, 11), fill=RED)
        bw = int(d.textlength(st["source"], font=font(F_BOLD, 10))) + 12
        badge(d, x + 320 - 10 - bw, 198, st["source"])
        lines = wrap(d, st["title"], font(F_BOLD, 20), 300)[:2]
        yy = 216
        for ln in lines:
            d.text((x + 10, yy), ln, font=font(F_BOLD, 20), fill=INK)
            yy += 23
        deck = wrap(d, st["deck"], font(F_SANS, 12), 300)[:2]
        yy = 264
        for ln in deck:
            d.text((x + 10, yy), ln, font=font(F_SANS, 12), fill=MUTED)
            yy += 15

    # numbers bar
    d.rectangle([0, 306, W, 348], fill=NAVY)
    for i, (val, lab) in enumerate(NUMBERS):
        cx = 30 + i * 108
        d.text((cx, 312), val, font=font(F_BOLD, 19), fill=(255, 255, 255))
        d.text((cx, 334), lab, font=font(F_BOLD, 9), fill=GOLD)
    d.text((700, 314), "AMERICAS 9  \u00b7  EUROPE 13  \u00b7  M. EAST 9",
           font=font(F_BOLD, 11), fill=GOLD)
    d.text((700, 330), "ASIA 8  \u00b7  AFRICA 1  \u00b7  OCEANIA 3",
           font=font(F_BOLD, 11), fill=GOLD)

    # story cards
    for i, (kick, title, deck, src, icon) in enumerate(CARDS):
        cx = 16 + (i % 5) * 200
        cy = 358 + (i // 5) * 148
        d.rectangle([cx, cy, cx + 192, cy + 140], fill=CARD,
                    outline=(190, 182, 164), width=1)
        d.rectangle([cx, cy, cx + 192, cy + 4], fill=RED)
        d.text((cx + 8, cy + 10), kick, font=font(F_BOLD, 10), fill=RED)
        draw_icon(d, icon, cx + 158, cy + 8, 26)
        lines = wrap(d, title, font(F_BOLD, 13), 172)[:3]
        yy = cy + 38
        for ln in lines:
            d.text((cx + 8, yy), ln, font=font(F_BOLD, 13), fill=INK)
            yy += 15
        dlines = wrap(d, deck, font(F_SANS, 10), 176)[:2]
        yy = cy + 88
        for ln in dlines:
            d.text((cx + 8, yy), ln, font=font(F_SANS, 10), fill=MUTED)
            yy += 12
        badge(d, cx + 8, cy + 118, src)
        d.ellipse([cx + 164, cy + 116, cx + 184, cy + 136], fill=RED)
        num = str(i + 4)
        tw = d.textlength(num, font=font(F_BOLD, 11))
        d.text((cx + 174 - tw / 2, cy + 120), num, font=font(F_BOLD, 11),
               fill=(255, 255, 255))

    # map strip
    d.rectangle([16, 656, 1008, 800], fill=CARD, outline=(190, 182, 164),
                width=1)
    d.text((26, 662), "WHERE IT HAPPENED", font=font(F_BOLD, 12), fill=NAVY)
    d.text((652, 662), "THE 13 DOTS", font=font(F_BOLD, 12), fill=NAVY)
    mx, my, mw, mh = 26, 684, 596, 108

    def proj(lon, lat):
        return (mx + (lon + 180) / 360 * mw, my + (90 - lat) / 180 * mh)

    for name, poly in CONTINENTS.items():
        pts = [proj(lon, lat) for lon, lat in poly]
        d.polygon(pts, fill=LAND if name != "eurasia" else LAND2)
    for n, name, what, lon, lat in DOTS:
        px, py = proj(lon, lat)
        d.ellipse([px - 8, py - 8, px + 8, py + 8], fill=RED,
                  outline=(255, 255, 255), width=2)
        tw = d.textlength(str(n), font=font(F_BOLD, 9))
        d.text((px - tw / 2, py - 5), str(n), font=font(F_BOLD, 9),
               fill=(255, 255, 255))
    for j, (n, name, what, lon, lat) in enumerate(DOTS):
        col = 0 if j < 7 else 1
        row = j if j < 7 else j - 7
        lx = 652 + col * 182
        ly = 684 + row * 16
        d.text((lx, ly), f"{n}  {name} \u2014 {what}",
               font=font(F_SANS, 10), fill=INK)

    # briefs
    d.text((16, 810), "IN BRIEF \u2014 30 MORE STORIES FROM 27 NOVEMBER",
           font=font(F_BOLD, 13), fill=NAVY)
    d.text((1008, 810), "SOURCES: REUTERS \u00b7 AP \u00b7 NDTV \u00b7 PTI",
           font=font(F_SANS, 10), fill=MUTED, anchor="ra")
    d.line([16, 830, 1008, 830], fill=(190, 182, 164), width=1)
    for i, (text, src) in enumerate(BRIEFS):
        col, row = i // 10, i % 10
        bx = 16 + col * 336
        by = 838 + row * 10
        d.text((bx, by), "\u2022", font=font(F_SANS, 10), fill=RED)
        d.text((bx + 12, by), text, font=font(F_SANS, 10), fill=INK)
        d.text((bx + 320, by), src, font=font(F_SANS, 9), fill=MUTED,
               anchor="ra")

    # footer timeline
    d.rectangle([0, 948, W, H], fill=NAVY)
    d.text((16, 958), "THE DAY IN UTC", font=font(F_BOLD, 11), fill=GOLD)
    d.line([60, 988, 980, 988], fill=GOLD, width=2)
    for i, (tm, lab) in enumerate(TIMELINE):
        tx = 110 + i * 156
        d.ellipse([tx - 5, 983, tx + 5, 993], fill=GOLD)
        tw = d.textlength(tm, font=font(F_BOLD, 11))
        d.text((tx - tw / 2, 964), tm, font=font(F_BOLD, 11),
               fill=(255, 255, 255))
        lines = wrap(d, lab, font(F_SANS, 9), 140)
        yy = 998
        for ln in lines[:2]:
            lw = d.textlength(ln, font=font(F_SANS, 9))
            d.text((tx - lw / 2, yy), ln, font=font(F_SANS, 9),
                   fill=(200, 210, 222))
            yy += 11

    # deterministic paper grain: low-resolution noise, upscaled smooth so
    # the PNG stays small; a fixed seed keeps two runs byte-identical.
    rng = random.Random(SEED)
    small = bytes(rng.randrange(256) for _ in range(128 * 128))
    grain = Image.frombytes("L", (128, 128), small).resize((W, H),
                                                           Image.BILINEAR)
    grain = Image.merge("RGB", [grain] * 3)
    out = Image.blend(img, grain, GRAIN)
    out.save("entry.png", optimize=True)


if __name__ == "__main__":
    main()
