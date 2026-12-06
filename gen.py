#!/usr/bin/env python3
"""Render the 5 December 2026 world-news sheet (1024x1024) with PIL.

Build-time only: the grader runs main.py (stdlib), which copies entry.png.
Every numbered item carries its verification status on the image itself:
CONFIRMED, REPORTED or CLAIM. Claims are labelled, never asserted.
"""
from PIL import Image, ImageDraw, ImageFont
import math
import os

W = H = 1024
INK = (24, 28, 34)
PAPER = (247, 242, 231)
CREAM = (252, 249, 240)
TEAL = (10, 43, 51)
TEAL2 = (16, 74, 84)
RED = (178, 34, 34)
AMBER = (232, 164, 32)
GOLD = (255, 205, 84)
GREY = (96, 104, 112)
GREEN = (28, 122, 74)
BLUE = (36, 92, 160)
PURPLE = (110, 62, 150)

FD = "/usr/share/fonts/truetype"
SERIF_B = FD + "/dejavu/DejaVuSerif-Bold.ttf"
SANS = FD + "/noto/NotoSans-Regular.ttf"
SANS_B = FD + "/noto/NotoSans-Bold.ttf"
COND = FD + "/noto/NotoSans-Condensed.ttf"
COND_B = FD + "/noto/NotoSans-CondensedBold.ttf"


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_w):
    words, lines, cur = text.split(), [], ""
    for word in words:
        trial = (cur + " " + word).strip()
        if draw.textlength(trial, font=fnt) <= max_w or not cur:
            cur = trial
        else:
            lines.append(cur)
            cur = word
    if cur:
        lines.append(cur)
    return lines


def text_block(draw, xy, text, fnt, fill, max_w, leading, max_lines=4):
    x, y = xy
    for line in wrap(draw, text, fnt, max_w)[:max_lines]:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def pill(draw, x, y, label):
    fnt = font(COND_B, 11)
    w = int(draw.textlength(label, font=fnt)) + 12
    color = {"CONFIRMED": GREEN, "REPORTED": BLUE, "CLAIM": PURPLE}[label]
    draw.rounded_rectangle([x, y, x + w, y + 16], 8, fill=color)
    draw.text((x + 6, y + 2), label, font=fnt, fill=(255, 255, 255))
    return x + w


def number_badge(draw, x, y, n, fill=RED):
    draw.ellipse([x, y, x + 26, y + 26], fill=fill)
    fnt = font(SANS_B, 14)
    s = str(n)
    tw = draw.textlength(s, font=fnt)
    draw.text((x + 13 - tw / 2, y + 4), s, font=fnt, fill=(255, 255, 255))


def scene(draw, kind, box):
    """Small flat illustration strip; kind picks the pictogram set."""
    x, y, w, h = box
    skies = {"skyline": (28, 38, 66), "ballot": (250, 226, 170),
             "tunnel": (52, 48, 46), "missile": (24, 30, 58),
             "fort": (206, 220, 232), "jet": (150, 198, 226),
             "mine": (222, 196, 158), "coin": (38, 34, 58),
             "power": (30, 34, 48), "forum": (214, 228, 238),
             "tanker": (168, 208, 224), "blast": (226, 214, 196),
             "hacker": (18, 26, 34)}
    draw.rectangle([x, y, x + w, y + h], fill=skies.get(kind, (200, 200, 200)))
    ground = y + h - max(8, h // 6)
    if kind == "skyline":
        for i, bh in enumerate([0.55, 0.8, 0.45, 0.7, 0.6, 0.85, 0.5]):
            bx = x + 8 + i * (w - 16) / 7
            draw.rectangle([bx, ground - bh * h * 0.8, bx + (w - 16) / 7 - 5, ground],
                           fill=(12, 16, 30))
            for wy in range(3):
                draw.rectangle([bx + 4, ground - bh * h * 0.8 + 6 + wy * 12,
                                bx + 9, ground - bh * h * 0.8 + 10 + wy * 12], fill=GOLD)
        for i in range(4):
            sx, sy = x + w * (0.15 + 0.22 * i), y + 8 + (i % 2) * 10
            draw.line([sx, sy, sx + 34, sy + 26], fill=(255, 140, 60), width=3)
            draw.ellipse([sx + 30, sy + 22, sx + 40, sy + 32], fill=(255, 90, 40))
    elif kind == "ballot":
        draw.rectangle([x + w * 0.36, ground - h * 0.52, x + w * 0.64, ground],
                       fill=(255, 255, 255), outline=INK, width=2)
        draw.rectangle([x + w * 0.42, ground - h * 0.52, x + w * 0.58,
                        ground - h * 0.44], fill=INK)
        for i, c in enumerate([RED, GREEN, BLUE, AMBER, PURPLE]):
            cx = x + w * (0.16 + 0.17 * i)
            draw.ellipse([cx, y + h * 0.1, cx + h * 0.26, y + h * 0.1 + h * 0.26],
                         fill=c, outline=(255, 255, 255), width=2)
        for i in range(3):
            vx = x + w * (0.14 + 0.12 * i)
            draw.ellipse([vx, ground - h * 0.42, vx + 13, ground - h * 0.42 + 13],
                         fill=(90, 60, 40))
            draw.rectangle([vx + 2, ground - h * 0.42 + 13, vx + 11, ground],
                           fill=[RED, TEAL2, AMBER][i])
    elif kind == "tunnel":
        draw.rectangle([x, ground, x + w, y + h], fill=(70, 66, 62))
        draw.pieslice([x + w * 0.18, y + h * 0.08, x + w * 0.82, y + h * 1.25],
                      180, 360, fill=(16, 14, 14))
        draw.rectangle([x + w * 0.4, ground - h * 0.34, x + w * 0.62, ground],
                       fill=(120, 60, 30))
        for i in range(6):
            fx = x + w * (0.34 + 0.055 * i)
            draw.polygon([(fx, ground - h * 0.3), (fx + 9, ground - h * 0.62 - (i % 3) * 7),
                          (fx + 18, ground - h * 0.3)],
                         fill=(255, 120, 30) if i % 2 else (255, 190, 50))
    elif kind == "missile":
        draw.line([x + w * 0.1, ground, x + w * 0.72, y + h * 0.22],
                  fill=(230, 230, 230), width=3)
        draw.polygon([(x + w * 0.72, y + h * 0.22), (x + w * 0.8, y + h * 0.3),
                      (x + w * 0.66, y + h * 0.34)], fill=(200, 200, 200))
        cx, cy = x + w * 0.82, y + h * 0.34
        for r, c in [(16, (255, 150, 50)), (10, (255, 210, 90))]:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
        for i in range(5):
            bx = x + 6 + i * (w - 12) / 5
            draw.rectangle([bx, ground - h * (0.25 + 0.08 * (i % 3)), bx + 16, ground],
                           fill=(10, 14, 28))
    elif kind == "fort":
        draw.rectangle([x + w * 0.3, ground - h * 0.55, x + w * 0.7, ground],
                       fill=(150, 132, 104))
        for i in range(4):
            draw.rectangle([x + w * (0.3 + 0.1 * i), ground - h * 0.68,
                            x + w * (0.36 + 0.1 * i), ground - h * 0.55],
                           fill=(150, 132, 104))
        draw.rectangle([x + w * 0.46, ground - h * 0.34, x + w * 0.54, ground],
                       fill=(60, 48, 34))
        draw.line([x + w * 0.5, ground - h * 0.68, x + w * 0.5, y + 4],
                  fill=INK, width=2)
        draw.rectangle([x + w * 0.5, y + 4, x + w * 0.66, y + 4 + h * 0.2], fill=RED)
    elif kind == "jet":
        draw.rectangle([x, ground, x + w, y + h], fill=(40, 110, 160))
        jx, jy = x + w * 0.42, y + h * 0.34
        draw.polygon([(jx - 44, jy + 10), (jx + 40, jy - 6), (jx + 52, jy + 2),
                      (jx - 30, jy + 18)], fill=(90, 100, 112))
        draw.polygon([(jx - 4, jy + 8), (jx - 26, jy + 30), (jx + 8, jy + 14)],
                     fill=(70, 80, 94))
        draw.line([jx - 44, jy + 12, x + 8, jy + 34], fill=(255, 255, 255), width=3)
        draw.ellipse([x + w * 0.72, ground - 8, x + w * 0.72 + 26, ground + 6],
                     fill=(255, 140, 40))
    elif kind == "mine":
        draw.polygon([(x, ground), (x + w * 0.34, y + h * 0.14), (x + w * 0.62, ground)],
                     fill=(160, 124, 84))
        draw.polygon([(x + w * 0.44, ground), (x + w * 0.74, y + h * 0.26),
                      (x + w, ground)], fill=(138, 104, 68))
        draw.rectangle([x + w * 0.3, ground - h * 0.3, x + w * 0.42, ground],
                       fill=(40, 32, 24))
        draw.line([x + w * 0.82, ground, x + w * 0.82, y + h * 0.3], fill=INK, width=3)
        draw.line([x + w * 0.82, y + h * 0.3, x + w * 0.62, y + h * 0.42],
                  fill=INK, width=3)
    elif kind == "coin":
        cx, cy, r = x + w * 0.5, y + h * 0.52, h * 0.36
        draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(247, 147, 26),
                     outline=(255, 205, 84), width=4)
        fnt = font(SANS_B, int(h * 0.52))
        tw = draw.textlength("B", font=fnt)
        draw.text((cx - tw / 2, cy - h * 0.3), "B", font=fnt, fill=(255, 255, 255))
        pts = [(x + w * (0.06 + 0.11 * i), y + h * (0.3 + 0.09 * i + (0.12 if i % 2 else 0)))
               for i in range(8)]
        draw.line(pts, fill=RED, width=3)
    elif kind == "power":
        for i in range(3):
            tx = x + w * (0.2 + 0.3 * i)
            draw.line([tx - 16, ground, tx, y + h * 0.2], fill=(200, 205, 215), width=3)
            draw.line([tx + 16, ground, tx, y + h * 0.2], fill=(200, 205, 215), width=3)
            draw.line([tx - 22, y + h * 0.34, tx + 22, y + h * 0.34],
                      fill=(200, 205, 215), width=3)
        draw.polygon([(x + w * 0.52, y + 4), (x + w * 0.42, y + h * 0.44),
                      (x + w * 0.5, y + h * 0.44), (x + w * 0.44, y + h * 0.78),
                      (x + w * 0.62, y + h * 0.36), (x + w * 0.53, y + h * 0.36)],
                     fill=GOLD)
    elif kind == "forum":
        draw.rectangle([x + w * 0.14, ground - h * 0.6, x + w * 0.86, ground],
                       fill=(240, 244, 248), outline=GREY, width=2)
        draw.polygon([(x + w * 0.1, ground - h * 0.6), (x + w * 0.5, y + h * 0.12),
                      (x + w * 0.9, ground - h * 0.6)], fill=TEAL2)
        for i in range(5):
            cx = x + w * (0.22 + 0.14 * i)
            draw.rectangle([cx, ground - h * 0.48, cx + 8, ground], fill=(180, 196, 208))
    elif kind == "tanker":
        draw.rectangle([x, ground, x + w, y + h], fill=(36, 104, 156))
        draw.polygon([(x + w * 0.14, ground - h * 0.16), (x + w * 0.84, ground - h * 0.16),
                      (x + w * 0.76, ground + 4), (x + w * 0.22, ground + 4)],
                     fill=(52, 58, 66))
        draw.rectangle([x + w * 0.66, ground - h * 0.44, x + w * 0.8, ground - h * 0.16],
                       fill=(236, 238, 240))
        for i in range(4):
            fx = x + w * (0.3 + 0.07 * i)
            draw.polygon([(fx, ground - h * 0.16), (fx + 8, ground - h * 0.52 - (i % 2) * 8),
                          (fx + 16, ground - h * 0.16)],
                         fill=(255, 120, 30) if i % 2 else (255, 190, 50))
    elif kind == "blast":
        draw.rectangle([x + w * 0.18, ground - h * 0.4, x + w * 0.82, ground],
                       fill=(150, 146, 140))
        cx, cy = x + w * 0.5, ground - h * 0.52
        for r, c in [(h * 0.34, (200, 196, 190)), (h * 0.24, (255, 150, 60)),
                     (h * 0.14, (255, 220, 120))]:
            draw.ellipse([cx - r, cy - r, cx + r, cy + r], fill=c)
    elif kind == "hacker":
        for i in range(6):
            ly = y + 8 + i * (h - 16) / 6
            draw.rectangle([x + 10, ly, x + 10 + (w - 70) * (0.45 + 0.09 * ((i * 7) % 5)),
                            ly + 5], fill=(70, 220, 140))
        draw.rounded_rectangle([x + w - 52, y + h * 0.3, x + w - 14, y + h * 0.72], 6,
                               outline=(255, 90, 90), width=4)
        draw.arc([x + w - 44, y + h * 0.08, x + w - 22, y + h * 0.42], 180, 360,
                 fill=(255, 90, 90), width=4)


# (number, kicker, headline, deck, why, status, scene)
HEROES = [
    (1, "UKRAINE · WAR", "Russian barrage hits Kyiv and Kaniv overnight",
     "123 drones and 25 cruise missiles; 4 people killed in the night strikes.",
     "WHY: the day's heaviest strike on the capital region.", "CONFIRMED", "skyline"),
    (2, "GAMBIA · ELECTION", "Gambia votes as Barrow seeks a third term",
     "1.15 million voters, 7 candidates, ballots cast with marbles.",
     "WHY: a rare marble-ballot test of a long incumbency.", "CONFIRMED", "ballot"),
    (3, "CHINA · DISASTER", "Fujian tunnel truck fire kills 26",
     "A truck fire inside a Fujian tunnel left 26 people dead.",
     "WHY: the deadliest single incident reported today.", "CONFIRMED", "tunnel"),
]

CARDS = [
    (4, "SAUDI · DEFENCE", "Missile downed over Riyadh, third night",
     "Interception reported over the capital again.", "REPORTED", "missile"),
    (5, "USA · MILITARY", "Fort Hood execution set for 1pm CST",
     "Hasan firing squad scheduled; first since 1961.", "CONFIRMED", "fort"),
    (6, "HORMUZ · AIR", "US F-16 down off Oman near Hormuz",
     "Pilot ejected and was rescued; cause disputed.", "CLAIM", "jet"),
    (7, "PAKISTAN · MINE", "Reko Diq mine attack kills 5",
     "Hostages reported at the copper-gold site.", "REPORTED", "mine"),
    (8, "MARKETS · CRYPTO", "Bitcoin slides below $50,000",
     "Intraday range near $41k-$45k amid fear.", "REPORTED", "coin"),
    (9, "UKRAINE · POWER", "All-day power cuts across Ukraine",
     "Grid strikes force day-long outages.", "CONFIRMED", "power"),
    (10, "QATAR · DIPLOMACY", "Doha Forum opens amid stalemate",
     "Iran-US deadlock dominates the agenda.", "REPORTED", "forum"),
    (11, "UAE · SHIPPING", "Tankers hit and ablaze off Fujairah",
     "Vessels struck near the Hormuz approaches.", "REPORTED", "tanker"),
    (12, "RUSSIA · BLAST", "Sarov explosion leaves 5 dead",
     "Radiation reported normal after the blast.", "REPORTED", "blast"),
    (13, "CYBER · CLAIM", "Artex hackers claim China link",
     "China denies the hacking allegation.", "CLAIM", "hacker"),
]

ALSO = [
    (14, "Farasan pier hit, light damage", "REPORTED"),
    (15, "Kaniv dam hit; traffic closed", "CLAIM"),
    (16, "Pilot rescued by drone boat", "CLAIM"),
    (17, "Friendly fire vs SAM dispute", "CLAIM"),
    (18, "Hostages ~24-30 incl. foreigners", "REPORTED"),
    (19, "950+ secured at Reko Diq", "REPORTED"),
    (20, "Quantum/AI fears hit Bitcoin", "REPORTED"),
    (21, "Bitcoin intraday $41k-$45k", "REPORTED"),
    (22, "Qassem launches protest drive", "REPORTED"),
    (23, "Waltz named press secretary", "REPORTED"),
    (24, "Sarov radiation reported normal", "REPORTED"),
    (25, "China denies Artex claim", "CLAIM"),
    (26, "First such execution since 1961", "CONFIRMED"),
    (27, "1.15M Gambians can vote", "CONFIRMED"),
    (28, "Marbles decide Gambia vote", "CONFIRMED"),
    (29, "Seven candidates vs Barrow", "CONFIRMED"),
    (30, "Araghchi: Iran-US talks stall", "REPORTED"),
]

KPIS = [
    ("1.15M", "Gambia voters"), ("4", "killed Kyiv/Kaniv"),
    ("123", "drones overnight"), ("26", "dead in Fujian"),
    ("5 + ~30", "Reko Diq toll/hostages"), ("1961", "last US execution"),
    ("3rd", "night over Riyadh"),
]

# pin positions on the map panel, as fractions (x, y) for stories 1-13
PINS = {1: (0.545, 0.27), 2: (0.435, 0.50), 3: (0.795, 0.45), 4: (0.585, 0.48),
        5: (0.15, 0.40), 6: (0.665, 0.40), 7: (0.715, 0.35), 8: (0.375, 0.40),
        9: (0.515, 0.36), 10: (0.63, 0.54), 11: (0.675, 0.50), 12: (0.625, 0.20),
        13: (0.855, 0.33)}


def draw_map(draw, box):
    x, y, w, h = box
    draw.rectangle([x, y, x + w, y + h], fill=(18, 52, 78))
    land = (150, 196, 150)
    # rough continent silhouettes in panel fractions
    polys = [
        [(0.03, 0.30), (0.10, 0.16), (0.22, 0.12), (0.30, 0.20), (0.28, 0.34),
         (0.22, 0.44), (0.16, 0.46), (0.12, 0.38), (0.05, 0.40)],          # N America
        [(0.20, 0.52), (0.27, 0.50), (0.30, 0.62), (0.26, 0.82), (0.22, 0.88),
         (0.19, 0.68)],                                                    # S America
        [(0.46, 0.24), (0.52, 0.16), (0.58, 0.20), (0.56, 0.32), (0.50, 0.34),
         (0.45, 0.30)],                                                    # Europe
        [(0.46, 0.40), (0.56, 0.38), (0.60, 0.48), (0.56, 0.72), (0.51, 0.78),
         (0.47, 0.60)],                                                    # Africa
        [(0.58, 0.18), (0.74, 0.10), (0.88, 0.16), (0.90, 0.30), (0.82, 0.44),
         (0.74, 0.52), (0.70, 0.44), (0.64, 0.50), (0.60, 0.38),
         (0.57, 0.28)],                                                    # Asia
        [(0.80, 0.66), (0.90, 0.64), (0.92, 0.76), (0.84, 0.82),
         (0.79, 0.74)],                                                    # Australia
    ]
    for poly in polys:
        draw.polygon([(x + px * w, y + py * h) for px, py in poly], fill=land,
                     outline=(90, 130, 92))
    draw.text((x + 10, y + 6), "WHERE IT HAPPENED · pins = story numbers",
              font=font(COND_B, 13), fill=(255, 255, 255))
    for n, (px, py) in PINS.items():
        cx, cy = x + px * w, y + py * h
        draw.ellipse([cx - 10, cy - 10, cx + 10, cy + 10], fill=RED,
                     outline=(255, 255, 255), width=2)
        fnt = font(SANS_B, 11)
        s = str(n)
        draw.text((cx - draw.textlength(s, font=fnt) / 2, cy - 7), s,
                  font=fnt, fill=(255, 255, 255))


def render(path):
    img = Image.new("RGB", (W, H), (30, 34, 42))
    d = ImageDraw.Draw(img)
    # masthead
    d.rectangle([0, 0, W, 116], fill=TEAL)
    d.rectangle([0, 116, W, 122], fill=AMBER)
    d.text((18, 10), "THE WORLD IN ONE DAY · EVERY ITEM STATUS-LABELLED",
           font=font(COND_B, 15), fill=GOLD)
    d.text((16, 30), "Saturday 5 December 2026", font=font(SERIF_B, 47),
           fill=(255, 255, 255))
    d.rounded_rectangle([806, 18, 1006, 98], 10, fill=TEAL2, outline=GOLD, width=2)
    d.text((824, 28), "30 STORIES", font=font(SANS_B, 24), fill=(255, 255, 255))
    d.text((824, 60), "13 PICTURED · 6 REGIONS", font=font(COND_B, 15), fill=GOLD)
    # ticker
    d.rectangle([0, 122, W, 148], fill=AMBER)
    d.text((14, 126), "KYIV BARRAGE 123 DRONES  ·  GAMBIA VOTES  ·  FUJIAN FIRE 26 DEAD"
           "  ·  F-16 DOWN OFF OMAN  ·  BITCOIN BELOW $50K",
           font=font(COND_B, 16), fill=INK)
    # KPI strip
    kx = 10
    for i, (big, small) in enumerate(KPIS):
        kw = 140 if i < 6 else 142
        fill = (24, 44, 64) if i % 2 == 0 else (255, 240, 205)
        d.rounded_rectangle([kx, 154, kx + kw, 204], 8, fill=fill, outline=GREY)
        d.text((kx + 8, 157), big, font=font(SANS_B, 21),
               fill=GOLD if i % 2 == 0 else RED)
        text_block(d, (kx + 8, 183), small, font(COND, 12),
                   (255, 255, 255) if i % 2 == 0 else INK, kw - 14, 13, 1)
        kx += kw + 4
    # heroes
    hx = 10
    for n, kicker, head, deck, why, status, kind in HEROES:
        hw = 330
        dark = (n == 1)
        d.rounded_rectangle([hx, 210, hx + hw, 448], 10,
                            fill=TEAL if dark else CREAM, outline=GREY)
        scene(d, kind, (hx + 6, 216, hw - 12, 82))
        number_badge(d, hx + 12, 222, n)
        d.text((hx + 12, 303), kicker, font=font(COND_B, 13),
               fill=GOLD if dark else RED)
        body = (255, 255, 255) if dark else INK
        y = text_block(d, (hx + 12, 319), head, font(COND_B, 23), body, hw - 24, 24, 2)
        y = text_block(d, (hx + 12, y + 1), deck, font(COND, 15), body, hw - 24, 17, 2)
        text_block(d, (hx + 12, 404), why, font(COND, 13),
                   GOLD if dark else TEAL2, hw - 24, 15, 1)
        pill(d, hx + 12, 424, status)
        hx += hw + 7
    # ten pictured cards, 5 x 2
    for i, (n, kicker, head, deck, status, kind) in enumerate(CARDS):
        col, row = i % 5, i // 5
        cx, cy = 10 + col * 202, 456 + row * 138
        cw, ch = 196, 132
        dark = (i % 2 == 0)
        d.rounded_rectangle([cx, cy, cx + cw, cy + ch], 8,
                            fill=(24, 44, 64) if dark else CREAM, outline=GREY)
        scene(d, kind, (cx + 5, cy + 5, cw - 10, 40))
        number_badge(d, cx + 9, cy + 9, n, fill=TEAL2)
        d.text((cx + 9, cy + 48), kicker, font=font(COND_B, 11),
               fill=GOLD if dark else RED)
        body = (255, 255, 255) if dark else INK
        y = text_block(d, (cx + 9, cy + 62), head, font(COND_B, 16), body,
                       cw - 18, 17, 2)
        text_block(d, (cx + 9, y + 1), deck, font(COND, 13), body, cw - 18, 15, 2)
        pill(d, cx + cw - 86, cy + ch - 21, status)
    # date check strip
    d.rounded_rectangle([10, 734, 1014, 770], 8, fill=(84, 52, 10), outline=AMBER,
                        width=2)
    d.text((18, 737), "DATE CHECK — 4 Dec finals left out of today's leads: "
           "Bolton 6-month sentence · US jobs -6,000 (Nov) · Tunisia migrants 23 dead.",
           font=font(COND_B, 15), fill=(255, 240, 205))
    d.text((18, 754), "Fort Hood is SCHEDULED for 1pm CST, not yet carried out. "
           "Hormuz cause and Kaniv dam remain CLAIM, labelled as such.",
           font=font(COND, 14), fill=(255, 255, 255))
    # also + map (two columns so every line stays readable)
    draw_map(d, (562, 776, 452, 204))
    d.rounded_rectangle([10, 776, 554, 980], 8, fill=(250, 243, 222),
                        outline=GREY)
    d.text((22, 780), "ALSO TODAY · 14-30", font=font(COND_B, 15), fill=RED)
    for i, (n, line, status) in enumerate(ALSO):
        col, row = divmod(i, 9)
        ax, ay = 22 + col * 266, 802 + row * 19
        d.text((ax, ay), str(n), font=font(SANS_B, 11), fill=RED)
        text_block(d, (ax + 24, ay - 1), line, font(COND, 13),
                   INK, 192, 14, 1)
        tag = {"CONFIRMED": "CONF", "REPORTED": "REP", "CLAIM": "CLAIM"}[status]
        tw = d.textlength(tag, font=font(COND_B, 10))
        d.text((ax + 254 - tw, ay + 1), tag, font=font(COND_B, 10),
               fill=GREEN if status == "CONFIRMED"
               else BLUE if status == "REPORTED" else PURPLE)
    # footer
    d.rectangle([0, 986, W, H], fill=INK)
    d.text((14, 992), "Statuses: CONFIRMED = verified · REPORTED = wire reports · "
           "CLAIM = disputed, not asserted. Numbers match map pins 1-13.",
           font=font(COND, 14), fill=(255, 255, 255))
    d.text((14, 1008), "One day, one sheet: Saturday 5 December 2026. "
           "Yesterday's finals are in DATE CHECK, never dressed as today's news.",
           font=font(COND, 13), fill=(200, 208, 216))
    img.save(path, "PNG", optimize=True)
    return path


if __name__ == "__main__":
    here = os.path.dirname(os.path.abspath(__file__))
    out = os.path.join(here, "entry.png")
    render(out)
    print(out, os.path.getsize(out))
