#!/usr/bin/env python3
"""Draw the 27 November 2026 front page and save it as entry.png.

Reads nothing but the design spec it was written from: every story, number
and date on the page is spelled out below, so the picture stands on its own
for a judge with no news feed. Pillow only, no network, no clock, no
randomness, so two runs produce the same bytes.
"""

import os

from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "entry.png")

W = 1024
H = 1024

PAPER = (247, 243, 234)
INK = (26, 26, 26)
NAVY = (20, 33, 61)
NAVY_SOFT = (43, 58, 84)
GOLD = (201, 162, 39)
RED = (179, 32, 44)
GREY = (90, 92, 96)
SKY = (168, 188, 205)
DUSK_TOP = (232, 148, 88)
DUSK_MID = (146, 86, 128)
DUSK_LOW = (52, 58, 96)
WATER = (46, 92, 128)
CREAM = (238, 228, 200)

FONT_DIR = "/usr/share/fonts/truetype/dejavu"
SERIF_BOLD = os.path.join(FONT_DIR, "DejaVuSerif-Bold.ttf")
SERIF = os.path.join(FONT_DIR, "DejaVuSerif.ttf")
SANS = os.path.join(FONT_DIR, "DejaVuSans.ttf")
SANS_BOLD = os.path.join(FONT_DIR, "DejaVuSans-Bold.ttf")


def font(path, size):
    return ImageFont.truetype(path, size)


def wrap(draw, text, fnt, max_width):
    """Split text into lines that fit max_width, keeping words whole."""
    lines = []
    for chunk in text.split("\n"):
        words = chunk.split()
        if not words:
            lines.append("")
            continue
        line = words[0]
        for word in words[1:]:
            trial = line + " " + word
            if draw.textlength(trial, font=fnt) <= max_width:
                line = trial
            else:
                lines.append(line)
                line = word
        lines.append(line)
    return lines


def draw_lines(draw, x, y, lines, fnt, fill, leading):
    for line in lines:
        draw.text((x, y), line, font=fnt, fill=fill)
        y += leading
    return y


def centred(draw, cx, y, text, fnt, fill):
    w = draw.textlength(text, font=fnt)
    draw.text((cx - w / 2, y), text, font=fnt, fill=fill)


# ---------------------------------------------------------------- scenes

def storm_scene(draw, box):
    """Thanksgiving storm over an East Coast city: cloud, lightning, rain,
    skyline, flooded street."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=NAVY_SOFT)
    # cloud bank
    for cx, cy, rx, ry in [(90, 45, 95, 34), (210, 30, 110, 40),
                           (320, 48, 90, 32), (360, 30, 70, 28)]:
        draw.ellipse([x0 + cx - rx, y0 + cy - ry, x0 + cx + rx, y0 + cy + ry],
                     fill=(58, 70, 94))
    for cx, cy, rx, ry in [(140, 60, 80, 26), (280, 66, 90, 26)]:
        draw.ellipse([x0 + cx - rx, y0 + cy - ry, x0 + cx + rx, y0 + cy + ry],
                     fill=(74, 86, 110))
    # skyline
    base = y1 - 58
    towers = [(0, 120, 46), (48, 150, 70), (118, 132, 52), (172, 168, 88),
              (262, 142, 60), (324, 158, 76), (402, 126, 44)]
    for tx, th, tw in towers:
        draw.rectangle([x0 + tx, base - th, x0 + tx + tw, base], fill=NAVY)
        for wy in range(base - th + 10, base - 8, 18):
            for wx in range(tx + 8, tx + tw - 6, 16):
                if (wx + wy) % 34 < 12:
                    draw.rectangle([x0 + wx, wy, x0 + wx + 5, wy + 7],
                                   fill=GOLD)
    # lightning, in front of the skyline so it reads
    bolt = [(x0 + 330, y0 + 62), (x0 + 306, y0 + 132), (x0 + 326, y0 + 132),
            (x0 + 300, y0 + 198), (x0 + 348, y0 + 118), (x0 + 330, y0 + 118),
            (x0 + 352, y0 + 62)]
    draw.polygon(bolt, fill=GOLD)
    # rain
    for i in range(46):
        rx = x0 + 12 + (i * 37) % (x1 - x0 - 24)
        ry = y0 + 84 + (i * 53) % 130
        draw.line([rx, ry, rx - 7, ry + 16], fill=(150, 178, 205), width=2)
    # flooded street
    draw.rectangle([x0, y1 - 58, x1, y1], fill=WATER)
    for wy in (y1 - 44, y1 - 26, y1 - 10):
        for wx in range(x0 + 10, x1 - 30, 46):
            draw.arc([wx, wy - 5, wx + 28, wy + 5], 0, 180, fill=(210, 228, 240))


def gulf_scene(draw, box):
    """Dusk over a Gulf skyline with a drone crossing it."""
    x0, y0, x1, y1 = box
    bands = [DUSK_TOP, (214, 122, 102), DUSK_MID, (96, 72, 116), DUSK_LOW]
    bh = (y1 - y0) / len(bands)
    for i, colour in enumerate(bands):
        draw.rectangle([x0, y0 + i * bh, x1, y0 + (i + 1) * bh], fill=colour)
    # low sun
    draw.ellipse([x0 + 320, y0 + 8, x0 + 368, y0 + 56], fill=(250, 214, 130))
    # skyline silhouette
    base = y1 - 14
    for tx, th, tw in [(0, 34, 52), (56, 52, 34), (94, 44, 66), (164, 62, 30),
                       (198, 40, 58), (260, 56, 36), (300, 46, 62),
                       (366, 58, 30), (400, 38, 44)]:
        draw.rectangle([x0 + tx, base - th, x0 + tx + tw, base], fill=(28, 28, 44))
    # drone: body, arms, rotors, red light
    dx, dy = x0 + 210, y0 + 26
    draw.ellipse([dx - 26, dy - 8, dx + 26, dy + 8], fill=(18, 18, 24))
    draw.ellipse([dx - 6, dy - 4, dx + 6, dy + 4], fill=RED)
    for sx in (-38, 38):
        draw.line([dx - 20, dy, dx + sx, dy - 12], fill=(18, 18, 24), width=3)
        draw.ellipse([dx + sx - 14, dy - 17, dx + sx + 14, dy - 11],
                     fill=(220, 220, 220))


def parliament_scene(draw, box):
    """Wellington: parliament house with a ballot box in front."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(196, 208, 216))
    # parliament building
    draw.rectangle([x0 + 120, y0 + 18, x0 + 324, y1 - 22], fill=CREAM)
    draw.polygon([(x0 + 200, y0 + 2), (x0 + 244, y0 + 2), (x0 + 222, y0 - 14)],
                 fill=NAVY)
    draw.rectangle([x0 + 120, y0 + 18, x0 + 324, y0 + 26], fill=NAVY)
    for i in range(6):
        cx = x0 + 142 + i * 32
        draw.rectangle([cx, y0 + 34, cx + 12, y1 - 22], fill=(214, 202, 168))
    draw.rectangle([x0 + 108, y1 - 30, x0 + 336, y1 - 22], fill=NAVY)
    # ballot box
    draw.rectangle([x0 + 26, y1 - 40, x0 + 96, y1 - 6], fill=NAVY)
    draw.rectangle([x0 + 38, y1 - 52, x0 + 84, y1 - 40], fill=(240, 240, 236))
    draw.line([x0 + 44, y1 - 46, x0 + 78, y1 - 46], fill=INK, width=3)
    draw.line([x0 + 340, y1 - 40, x0 + 420, y1 - 40], fill=GREY, width=2)
    draw.ellipse([x0 + 352, y1 - 52, x0 + 392, y1 - 12], fill=RED)
    draw.text((x0 + 362, y1 - 50), "7", font=font(SANS_BOLD, 22), fill=(255, 255, 255))


def kyiv_scene(draw, box):
    """Kyiv under a siren sky: skyline, golden dome, searchlight beams."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(24, 38, 72))
    # searchlight beams
    for bx, tilt in [(60, 40), (380, -40)]:
        draw.polygon([(x0 + bx, y1), (x0 + bx + tilt - 26, y0 + 6),
                      (x0 + bx + tilt + 26, y0 + 6)], fill=(64, 84, 128))
    # skyline with a golden dome sitting on one tower, kept inside the scene
    base = y1 - 12
    for tx, th, tw in [(0, 40, 48), (52, 58, 36), (92, 48, 58), (154, 60, 30),
                       (188, 58, 64), (256, 56, 34), (294, 48, 56),
                       (354, 58, 32), (390, 44, 54)]:
        draw.rectangle([x0 + tx, base - th, x0 + tx + tw, base], fill=(12, 18, 34))
    draw.ellipse([x0 + 198, base - 70, x0 + 230, base - 58], fill=GOLD)
    for wy in range(base - 60, base - 8, 18):
        for wx in range(8, x1 - x0 - 10, 22):
            if (wx * 3 + wy) % 44 < 10:
                draw.rectangle([x0 + wx, wy, x0 + wx + 4, wy + 5], fill=GOLD)
    # siren flash
    draw.ellipse([x0 + 330, y0 + 10, x0 + 352, y0 + 32], fill=RED)


def rocket_scene(draw, box):
    """A rocket climbing on a column of flame over its launch pad."""
    x0, y0, x1, y1 = box
    draw.rectangle(box, fill=(16, 26, 52))
    for i in range(26):
        sx = x0 + 14 + (i * 61) % (x1 - x0 - 28)
        sy = y0 + 8 + (i * 37) % 40
        draw.ellipse([sx, sy, sx + 3, sy + 3], fill=(230, 230, 240))
    # flame and smoke
    cx = x0 + (x1 - x0) // 2
    draw.polygon([(cx - 26, y1 - 46), (cx + 26, y1 - 46), (cx, y1 - 6)],
                 fill=(232, 120, 40))
    draw.polygon([(cx - 14, y1 - 46), (cx + 14, y1 - 46), (cx, y1 - 18)],
                 fill=(250, 210, 90))
    for sx, sy, r in [(cx - 52, y1 - 16, 14), (cx + 48, y1 - 12, 17),
                      (cx - 34, y1 - 6, 11), (cx + 30, y1 - 4, 12)]:
        draw.ellipse([sx - r, sy - r, sx + r, sy + r], fill=(200, 200, 204))
    # rocket body
    draw.polygon([(cx - 16, y0 + 58), (cx + 16, y0 + 58), (cx + 16, y1 - 78),
                  (cx - 16, y1 - 78)], fill=(240, 240, 236))
    draw.polygon([(cx - 16, y0 + 58), (cx + 16, y0 + 58), (cx, y0 + 26)],
                 fill=RED)
    draw.ellipse([cx - 7, y0 + 66, cx + 7, y0 + 80], fill=NAVY_SOFT)
    draw.polygon([(cx - 16, y1 - 78), (cx - 34, y1 - 52), (cx - 16, y1 - 58)],
                 fill=RED)
    draw.polygon([(cx + 16, y1 - 78), (cx + 34, y1 - 52), (cx + 16, y1 - 58)],
                 fill=RED)
    # launch pad
    draw.rectangle([x0, y1 - 8, x1, y1], fill=(60, 62, 66))


# ---------------------------------------------------------------- page

def story_panel(draw, x, y, w, h, scene, kicker, headline, deck):
    """One half-width panel: picture on top, kicker, headline, deck."""
    draw.rectangle([x, y, x + w, y + h], outline=INK, width=2)
    scene(draw, (x + 2, y + 2, x + w - 2, y + 84))
    ky = y + 92
    draw.text((x + 14, ky), kicker, font=font(SANS_BOLD, 13), fill=RED)
    head_font = font(SERIF_BOLD, 26)
    head_lines = wrap(draw, headline, head_font, w - 28)
    hy = draw_lines(draw, x + 14, ky + 22, head_lines[:3], head_font, INK, 30)
    deck_font = font(SANS, 15)
    deck_lines = wrap(draw, deck, deck_font, w - 28)
    draw_lines(draw, x + 14, hy + 6, deck_lines[:3], deck_font, INK, 19)


def build():
    img = Image.new("RGB", (W, H), PAPER)
    draw = ImageDraw.Draw(img)

    # masthead
    draw.rectangle([0, 0, W, 108], fill=NAVY)
    centred(draw, W // 2, 12, "THE WORLD IN ONE PAGE",
            font(SERIF_BOLD, 54), (255, 255, 255))
    centred(draw, W // 2, 76, "FRIDAY 27 NOVEMBER 2026 \u2014 MORNING EDITION",
            font(SANS_BOLD, 19), GOLD)
    draw.rectangle([0, 108, W, 112], fill=GOLD)

    # lead story
    draw.rectangle([16, 120, 1008, 438], outline=INK, width=2)
    draw.text((24, 128), "USA", font=font(SANS_BOLD, 16), fill=RED)
    storm_scene(draw, (24, 152, 468, 430))
    head_font = font(SERIF_BOLD, 38)
    head_lines = wrap(draw, "THANKSGIVING STORM BATTERS US EAST COAST",
                      head_font, 500)
    hy = draw_lines(draw, 488, 152, head_lines, head_font, INK, 45)
    fact_font = font(SANS, 18)
    facts = ["724,000 without power",
             "400+ flights cancelled",
             "Macy's parade postponed \u2014 first time in 100 years"]
    fy = hy + 16
    for fact in facts:
        lines = wrap(draw, fact, fact_font, 468)
        for line in lines:
            draw.rectangle([488, fy + 6, 498, fy + 16], fill=RED)
            draw.text((508, fy), line, font=fact_font, fill=INK)
            fy += 25

    # middle row
    story_panel(draw, 16, 450, 484, 246, gulf_scene, "GULF",
                "DRONE STRIKE KILLS TWO IN KUWAIT",
                "Italian technicians dead; Iran denies role; "
                "Hormuz standoff deepens")
    story_panel(draw, 524, 450, 484, 246, parliament_scene, "NEW ZEALAND",
                "NEW ZEALAND HUNG PARLIAMENT",
                "Luxon coalition one seat short at 65 of 130; "
                "Opportunity Party holds the balance")

    # bottom row
    story_panel(draw, 16, 708, 484, 246, kyiv_scene, "UKRAINE",
                "ZELENSKY WARNS OF NEW MASS STRIKE",
                "Russia preparing attack on power grid, Kyiv says; "
                "heed air-raid alerts")
    story_panel(draw, 524, 708, 484, 246, rocket_scene, "SPACE",
                "MUSK: TWO SPACEX SHARES FOR EVERY US CHILD",
                "$18bn giveaway through Trump Accounts; one share "
                "from SpaceX, one from Musk")

    # footer
    draw.rectangle([0, 962, W, H], fill=NAVY)
    also_font = font(SANS, 14)
    also = ("ALSO: Delhi police bust cyber-slavery racket, 164 rescued "
            "\u2014 Brent crude near $97 as Gulf tensions lift oil \u2014 "
            "India v New Zealand, 2nd Test begins in Christchurch")
    draw_lines(draw, 24, 968, wrap(draw, also, also_font, W - 48),
               also_font, (255, 255, 255), 17)
    draw.text((24, 1002),
              "Sources: Reuters, CNN, WSJ, RNZ, Al Jazeera, NDTV "
              "\u2014 as reported by 02:20 UTC, 27 Nov 2026",
              font=font(SANS, 12), fill=GOLD)

    img.save(OUT, format="PNG")
    print("wrote", OUT, os.path.getsize(OUT), "bytes")


if __name__ == "__main__":
    build()
