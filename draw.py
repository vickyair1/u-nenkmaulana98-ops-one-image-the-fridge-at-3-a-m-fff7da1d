#!/usr/bin/env python3
"""The Fridge at 3 A.M. — hide-and-seek night.

One frame, one joke: the foods play hide-and-seek at 3 a.m. The cheese
counts with its eyes covered. The pickle hides properly behind a jam jar.
The egg hides properly under a lettuce leaf. The watermelon — the biggest
food in the fridge — hides behind a milk carton a quarter of its size,
eyes squeezed shut, absolutely certain it cannot be seen.

Drawn with Pillow at 2x and downscaled to 1024x1024 for clean edges.
Deterministic: no randomness, no network, no clock reads.
"""

import math
import os
import sys

from PIL import Image, ImageDraw, ImageFilter

S = 2  # supersample factor; canvas is 2048, output 1024


def P(x, y):
    return (x * S, y * S)


def box(x0, y0, x1, y1):
    return [x0 * S, y0 * S, x1 * S, y1 * S]


# palette ---------------------------------------------------------------
WALL_TOP = (24, 38, 66)
WALL_BOT = (13, 22, 44)
SHELF = (96, 120, 158)
SHELF_DARK = (58, 76, 108)
FRAME = (10, 16, 32)
BULB = (255, 226, 140)
GLOW = (255, 214, 110)
MELON = (62, 172, 84)
MELON_DARK = (34, 122, 54)
MELON_RIND = (206, 240, 170)
CHEESE = (250, 196, 52)
CHEESE_DARK = (224, 158, 28)
CHEESE_HOLE = (232, 168, 36)
MILK = (245, 248, 252)
MILK_BLUE = (64, 120, 210)
PICKLE = (96, 168, 60)
JAM = (196, 44, 62)
EGG = (250, 246, 236)
LETTUCE = (120, 200, 92)
INK = (26, 26, 34)
CHEEK = (250, 150, 140)
WHITE = (255, 255, 255)


def lerp(a, b, t):
    return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(3))


def fridge_shell(d, img):
    # wall gradient
    for y in range(0, 1024, 4):
        d.rectangle(box(0, y, 1024, y + 4), fill=lerp(WALL_TOP, WALL_BOT, y / 1024))
    # inner frame / door seal
    d.rounded_rectangle(box(26, 26, 998, 998), radius=36 * S, outline=FRAME, width=14 * S)
    d.rounded_rectangle(box(44, 44, 980, 980), radius=28 * S, outline=(70, 92, 130), width=3 * S)
    # shelves
    for sy in (430, 820):
        d.rounded_rectangle(box(70, sy, 954, sy + 26), radius=10 * S, fill=SHELF)
        d.rectangle(box(70, sy + 20, 954, sy + 26), fill=SHELF_DARK)
    # bulb housing top center
    d.rounded_rectangle(box(478, 44, 546, 78), radius=8 * S, fill=(60, 72, 96))
    d.ellipse(box(484, 66, 540, 122), fill=BULB, outline=(255, 244, 190), width=3 * S)


def glow_cone(img):
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.polygon([P(512, 110), P(270, 820), P(780, 820)], fill=(255, 208, 116) + (84,))
    layer = layer.filter(ImageFilter.GaussianBlur(30 * S))
    img.paste(Image.alpha_composite(img.convert("RGBA"), layer).convert("RGB"), (0, 0))


def clock(d):
    cx, cy, r = 862, 168, 56
    d.ellipse(box(cx - r, cy - r, cx + r, cy + r), fill=(238, 242, 248), outline=INK, width=5 * S)
    for k in range(12):
        a = k * math.pi / 6
        d.line([P(cx + 44 * math.sin(a), cy - 44 * math.cos(a)),
                P(cx + 50 * math.sin(a), cy - 50 * math.cos(a))], fill=INK, width=3 * S)
    # 3:00 — minute hand up, hour hand right
    d.line([P(cx, cy), P(cx, cy - 40)], fill=INK, width=6 * S)
    d.line([P(cx, cy), P(cx + 30, cy)], fill=INK, width=7 * S)
    d.ellipse(box(cx - 6, cy - 6, cx + 6, cy + 6), fill=INK)


def jam_jar_and_pickle(d):
    # pickle hiding properly: only eyes + top of head above the jar
    jx, jy = 770, 292  # jar top-left; jar sits on upper shelf (430)
    # pickle head peeking behind jar, eyes just over the lid line
    d.ellipse(box(jx + 22, jy - 34, jx + 90, jy + 18), fill=PICKLE, outline=(52, 110, 34), width=4 * S)
    for ex in (jx + 40, jx + 64):
        d.ellipse(box(ex, jy - 24, ex + 15, jy - 9), fill=WHITE)
        d.ellipse(box(ex + 4, jy - 21, ex + 11, jy - 14), fill=INK)
    # jar
    d.rounded_rectangle(box(jx, jy, jx + 112, 430), radius=14 * S, fill=(228, 236, 244), outline=(150, 168, 190), width=4 * S)
    d.rounded_rectangle(box(jx + 10, jy + 52, jx + 102, 422), radius=10 * S, fill=JAM)
    d.rectangle(box(jx + 16, jy + 60, jx + 34, jy + 130), fill=(230, 110, 125))
    d.rounded_rectangle(box(jx + 6, jy - 16, jx + 106, jy + 8), radius=8 * S, fill=(196, 60, 70), outline=(140, 36, 48), width=3 * S)


def cheese_seeker(d):
    # wedge of cheese, eyes covered by its own hands, mouth mid-count
    cx, base = 215, 820  # stands on lower shelf
    # body: wedge triangle with rounded feel
    d.polygon([P(cx - 130, base), P(cx + 135, base), P(cx + 20, base - 215)], fill=CHEESE, outline=CHEESE_DARK)
    d.line([P(cx - 130, base), P(cx + 135, base)], fill=CHEESE_DARK, width=6 * S)
    # holes
    for hx, hy, hr in ((cx - 70, base - 55, 22), (cx + 55, base - 40, 16), (cx - 8, base - 120, 14)):
        d.ellipse(box(hx - hr, hy - hr, hx + hr, hy + hr), fill=CHEESE_HOLE)
    # arms bent up from the wedge edges, big round hands pressed over the eyes
    d.line([P(cx - 118, base - 46), P(cx - 46, base - 138)], fill=CHEESE_DARK, width=17 * S)
    d.line([P(cx + 118, base - 46), P(cx + 46, base - 138)], fill=CHEESE_DARK, width=17 * S)
    for hx in (cx - 46, cx + 46):
        d.ellipse(box(hx - 32, base - 172, hx + 32, base - 108), fill=CHEESE, outline=CHEESE_DARK, width=5 * S)
        for f in (-16, 0, 16):
            d.line([P(hx + f, base - 164), P(hx + f, base - 118)], fill=CHEESE_DARK, width=3 * S)
    # counting mouth, open
    d.ellipse(box(cx - 20, base - 100, cx + 20, base - 64), fill=(120, 52, 40), outline=INK, width=3 * S)
    d.ellipse(box(cx - 12, base - 76, cx + 12, base - 66), fill=(240, 130, 130))
    # feet
    for fx in (cx - 62, cx + 38):
        d.ellipse(box(fx, base - 4, fx + 52, base + 16), fill=INK)
    # counting dots rising from mouth (no words, just rhythm)
    for i, (dx, dy, r) in enumerate(((95, -120, 9), (135, -160, 12), (178, -205, 15))):
        d.ellipse(box(cx + dx - r, base + dy - r, cx + dx + r, base + dy + r), fill=(200, 220, 250))


def egg_under_lettuce(d):
    cx, base = 448, 820
    # egg first, then the leaf dome over it — only its lower rim + one eye peek out
    d.ellipse(box(cx - 34, base - 66, cx + 34, base + 2), fill=EGG, outline=(190, 180, 160), width=3 * S)
    d.pieslice(box(cx - 82, base - 96, cx + 82, base + 28), start=180, end=360, fill=LETTUCE, outline=(74, 150, 54), width=4 * S)
    for a in (200, 235, 270, 305, 340):
        ar = math.radians(a)
        d.line([P(cx, base - 34), P(cx + 74 * math.cos(ar), base - 34 + 56 * math.sin(ar))], fill=(74, 150, 54), width=3 * S)
    # one eye peeking from under the leaf rim
    d.ellipse(box(cx + 8, base - 22, cx + 26, base - 6), fill=WHITE, outline=(190, 180, 160), width=2 * S)
    d.ellipse(box(cx + 13, base - 18, cx + 22, base - 9), fill=INK)


def watermelon(img):
    cx, cy, rx, ry = 665, 618, 228, 178
    d = ImageDraw.Draw(img)
    # feet first (behind body bottom)
    for fx in (cx - 125, cx + 62):
        d.ellipse(box(fx, cy + ry - 14, fx + 68, cy + ry + 12), fill=INK)
    # body + stripes on their own layer, clipped by an ellipse mask
    layer = Image.new("RGBA", img.size, (0, 0, 0, 0))
    ld = ImageDraw.Draw(layer)
    ld.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=MELON + (255,))
    for off in (-160, -80, 0, 80, 160):
        ld.ellipse(box(cx + off - 24, cy - ry - 8, cx + off + 24, cy + ry + 8), fill=MELON_DARK + (255,))
    mask = Image.new("L", img.size, 0)
    ImageDraw.Draw(mask).ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), fill=255)
    img.paste(layer, (0, 0), mask)
    d = ImageDraw.Draw(img)
    d.ellipse(box(cx - rx, cy - ry, cx + rx, cy + ry), outline=MELON_DARK, width=6 * S)
    # rind highlight arc
    d.arc(box(cx - rx + 26, cy - ry + 20, cx + rx - 26, cy + ry - 20), start=140, end=215, fill=MELON_RIND, width=10 * S)
    # face high on the body, clear of the carton: eyes squeezed shut, smug smile
    for ex in (cx - 88, cx + 88):
        d.arc(box(ex - 34, cy - 98, ex + 34, cy - 42), start=15, end=165, fill=INK, width=9 * S)
    d.arc(box(cx - 52, cy - 48, cx + 52, cy + 10), start=20, end=160, fill=INK, width=9 * S)
    for chx in (cx - 152, cx + 120):
        d.ellipse(box(chx, cy - 42, chx + 34, cy - 16), fill=CHEEK)
    # tiny arms: one shushing at the mouth, one thumbs-up
    d.line([P(cx - rx + 30, cy + 66), P(cx - 34, cy + 6)], fill=MELON_DARK, width=16 * S)
    d.ellipse(box(cx - 56, cy - 12, cx - 20, cy + 24), fill=MELON, outline=MELON_DARK, width=4 * S)
    d.line([P(cx - 38, cy - 10), P(cx - 38, cy - 34)], fill=MELON_DARK, width=7 * S)
    d.line([P(cx + rx - 26, cy + 50), P(cx + rx + 42, cy - 8)], fill=MELON_DARK, width=16 * S)
    d.ellipse(box(cx + rx + 28, cy - 36, cx + rx + 64, cy), fill=MELON, outline=MELON_DARK, width=4 * S)
    d.line([P(cx + rx + 46, cy - 34), P(cx + rx + 46, cy - 60)], fill=MELON_DARK, width=9 * S)
    return img


def milk_carton_cover(d):
    # the comically small hiding spot, dead center in front of the melon
    cx, base = 665, 820
    w, h = 122, 172
    x0, x1, y1 = cx - w // 2, cx + w // 2, base
    y0 = y1 - h
    # gable top
    d.polygon([P(x0, y0 + 34), P(cx, y0 - 8), P(x1, y0 + 34)], fill=MILK, outline=(150, 168, 190))
    d.rectangle(box(x0, y0 + 34, x1, y1), fill=MILK, outline=(150, 168, 190), width=4 * S)
    d.rectangle(box(x0, y0 + 78, x1, y0 + 118), fill=MILK_BLUE)
    d.ellipse(box(cx - 20, y0 + 126, cx + 20, y0 + 158), outline=MILK_BLUE, width=5 * S)
    # shadow under carton on shelf
    d.ellipse(box(x0 - 26, y1 - 8, x1 + 26, y1 + 12), fill=(40, 56, 86))


def small_props(d):
    # ketchup bottle asleep on upper shelf left, Zzz by posture (tilted)
    kx, ky = 150, 430
    d.rounded_rectangle(box(kx, ky - 120, kx + 56, ky), radius=12 * S, fill=(214, 58, 48), outline=(150, 34, 28), width=4 * S)
    d.rectangle(box(kx + 16, ky - 148, kx + 40, ky - 118), fill=(250, 220, 120), outline=(190, 150, 60), width=3 * S)
    d.arc(box(kx + 10, ky - 84, kx + 28, ky - 64), start=10, end=170, fill=INK, width=4 * S)
    d.arc(box(kx + 30, ky - 84, kx + 48, ky - 64), start=10, end=170, fill=INK, width=4 * S)
    # tomato rolled against the melon, watching the seeker
    tx, ty = 918, 772
    d.ellipse(box(tx - 46, ty - 46, tx + 46, ty + 46), fill=(226, 66, 52), outline=(160, 38, 30), width=4 * S)
    d.polygon([P(tx - 18, ty - 44), P(tx, ty - 62), P(tx + 18, ty - 44), P(tx, ty - 38)], fill=(74, 150, 54))
    for ex in (tx - 20, tx + 6):
        d.ellipse(box(ex, ty - 12, ex + 15, ty + 3), fill=WHITE)
        d.ellipse(box(ex + 3, ty - 9, ex + 11, ty - 1), fill=INK)
    d.arc(box(tx - 10, ty + 8, tx + 14, ty + 24), start=200, end=340, fill=INK, width=4 * S)


def render(path):
    img = Image.new("RGB", (1024 * S, 1024 * S), WALL_BOT)
    d = ImageDraw.Draw(img)
    fridge_shell(d, img)
    glow_cone(img)
    d = ImageDraw.Draw(img)
    clock(d)
    small_props(d)
    jam_jar_and_pickle(d)
    cheese_seeker(d)
    egg_under_lettuce(d)
    img = watermelon(img)
    d = ImageDraw.Draw(img)
    milk_carton_cover(d)
    # crisper drawer below the lower shelf
    d.rounded_rectangle(box(120, 868, 904, 952), radius=14 * S, outline=(70, 92, 130), width=4 * S)
    d.rounded_rectangle(box(452, 884, 572, 900), radius=8 * S, fill=(70, 92, 130))
    # cold vignette corners
    vig = Image.new("RGBA", img.size, (0, 0, 0, 0))
    vd = ImageDraw.Draw(vig)
    vd.ellipse(box(-260, -260, 1284, 1284), fill=(0, 0, 0, 0))
    vig = vig.filter(ImageFilter.GaussianBlur(8 * S))
    out = img.resize((1024, 1024), Image.LANCZOS)
    out.save(path, format="PNG", optimize=True)
    return out


if __name__ == "__main__":
    target = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), "entry.png")
    render(target)
    print(f"wrote {target} ({os.path.getsize(target)} bytes)")
