#!/usr/bin/env python3
"""Draw the guilty-cat picture (build time, local, PIL).

A dramatically guilty orange tabby sits beside a freshly knocked-over
coffee mug, one paw still raised mid-air, pretending it had nothing to do
with it. Caption: "It was already like that."

Deterministic: same bytes on every run. Output: entry.png, 1024x1024.
Drawn at 2x then downscaled for smooth edges.
"""
import math
from PIL import Image, ImageDraw, ImageFont

S = 2  # supersample
W = H = 1024 * S

CREAM = (246, 227, 184, 255)
WALL_LINE = (214, 178, 120, 255)
FLOOR = (185, 138, 90, 255)
FLOOR_DARK = (160, 114, 70, 255)
WOOD_LINE = (140, 96, 55, 255)
ORANGE = (232, 137, 58, 255)
ORANGE_DARK = (198, 102, 32, 255)
ORANGE_LIGHT = (245, 178, 105, 255)
OUTLINE = (122, 66, 18, 255)
CREAM_FUR = (252, 236, 205, 255)
WHITE = (255, 255, 255, 255)
BLACK = (35, 25, 18, 255)
PINK = (240, 140, 140, 255)
PINK_DARK = (214, 96, 96, 255)
COFFEE = (94, 58, 28, 255)
COFFEE_LIGHT = (139, 90, 43, 255)
COFFEE_DARK = (66, 40, 18, 255)
RED = (196, 52, 44, 255)
BLUE = (120, 190, 220, 255)
BANNER = (74, 44, 20, 255)

img = Image.new("RGB", (W, H), CREAM)
d = ImageDraw.Draw(img, "RGBA")


def rr(box, rad, fill=None, outline=None, width=1):
    d.rounded_rectangle(box, radius=rad, fill=fill, outline=outline, width=width)


def ell(box, fill=None, outline=None, width=1):
    d.ellipse(box, fill=fill, outline=outline, width=width)


def poly(points, fill=None, outline=None, width=1):
    d.polygon([(x * S, y * S) for x, y in points], fill=fill, outline=outline, width=width)


def line(points, fill, width=1):
    d.line(points, fill=fill, width=width, joint="curve")


def arc(box, start, end, fill, width=1):
    d.arc(box, start, end, fill=fill, width=width)


# ---------- room ----------
# wall / floor
d.rectangle([0, 680 * S, W, H], fill=FLOOR)
for y in (730, 800, 880, 960):
    line([(0, y * S), (W, y * S)], WOOD_LINE, 3 * S)
d.rectangle([0, 672 * S, W, 682 * S], fill=WALL_LINE)
# soft sun patch on wall
ell([-120 * S, 40 * S, 420 * S, 420 * S], fill=(250, 238, 205, 255))

# window, top left
rr([60 * S, 60 * S, 330 * S, 330 * S], 18 * S, fill=WHITE, outline=(210, 170, 110, 255), width=6 * S)
d.rectangle([76 * S, 76 * S, 314 * S, 314 * S], fill=(168, 216, 235, 255))
ell([240 * S, 96 * S, 300 * S, 156 * S], fill=(255, 226, 120, 255))  # sun
ell([100 * S, 130 * S, 170 * S, 165 * S], fill=WHITE)  # cloud
ell([140 * S, 150 * S, 210 * S, 185 * S], fill=WHITE)
line([(195 * S, 76 * S), (195 * S, 314 * S)], WHITE, 8 * S)  # mullions
line([(76 * S, 195 * S), (314 * S, 195 * S)], WHITE, 8 * S)
# curtains
poly([(52, 44), (118, 44), (104, 330), (66, 330)], fill=(196, 84, 72, 255))
poly([(278, 44), (344, 44), (330, 330), (292, 330)], fill=(196, 84, 72, 255))

# picture frame on wall, right (a tiny "WANTED" poster of a cat? keep simple: sun picture)
rr([830 * S, 90 * S, 960 * S, 210 * S], 10 * S, fill=(255, 248, 225, 255), outline=(150, 105, 60, 255), width=5 * S)
ell([875 * S, 115 * S, 915 * S, 155 * S], fill=(255, 210, 90, 255))
arc([865 * S, 150 * S, 925 * S, 195 * S], 200, 340, ORANGE_DARK, 5 * S)

# rug
ell([150 * S, 800 * S, 950 * S, 950 * S], fill=(178, 74, 66, 255))
ell([190 * S, 815 * S, 910 * S, 935 * S], fill=(196, 96, 84, 255))
ell([240 * S, 830 * S, 860 * S, 920 * S], fill=(214, 130, 110, 255))

# ---------- coffee puddle (under / around the mug, left of cat) ----------
def blob(cx, cy, rx, ry, color):
    ell([(cx - rx) * S, (cy - ry) * S, (cx + rx) * S, (cy + ry) * S], fill=color)

blob(320, 845, 210, 58, COFFEE)
blob(230, 830, 120, 42, COFFEE)
blob(420, 860, 130, 44, COFFEE)
blob(470, 835, 60, 24, COFFEE_LIGHT)
blob(320, 843, 165, 40, COFFEE_LIGHT)
blob(290, 837, 95, 24, (160, 108, 55, 255))  # glossy highlight
# drips trailing from mug mouth
blob(480, 812, 16, 10, COFFEE)
blob(505, 795, 11, 8, COFFEE)
# paw prints in the puddle, leading away from the cat
for (px, py, s) in [(205, 862, 1.0), (255, 875, 0.9)]:
    ell([(px - 9 * s) * S, (py - 7 * s) * S, (px + 9 * s) * S, (py + 7 * s) * S], fill=COFFEE_DARK)
    for dx in (-10, 0, 10):
        ell([(px + dx * s - 3.5 * s) * S, (py - 15 * s) * S, (px + dx * s + 3.5 * s) * S, (py - 8 * s) * S], fill=COFFEE_DARK)

# ---------- mug, knocked on its side ----------
# draw on its own layer, then rotate
mug = Image.new("RGBA", (340 * S, 200 * S), (0, 0, 0, 0))
md = ImageDraw.Draw(mug)
md.rounded_rectangle([30 * S, 45 * S, 250 * S, 155 * S], radius=28 * S, fill=WHITE, outline=OUTLINE, width=5 * S)
md.rounded_rectangle([30 * S, 45 * S, 250 * S, 80 * S], radius=28 * S, fill=RED)  # red band
md.rectangle([30 * S, 62 * S, 250 * S, 80 * S], fill=RED)
md.rounded_rectangle([30 * S, 45 * S, 250 * S, 155 * S], radius=28 * S, outline=OUTLINE, width=5 * S)
# handle (now on the "top" side since the mug lies down)
md.ellipse([228 * S, 18 * S, 318 * S, 108 * S], outline=OUTLINE, width=14 * S)
md.ellipse([244 * S, 34 * S, 302 * S, 92 * S], fill=(0, 0, 0, 0))
# coffee still dribbling from the mouth
md.ellipse([8 * S, 78 * S, 34 * S, 122 * S], fill=COFFEE)
mug = mug.rotate(-18, resample=Image.BICUBIC, expand=True)
img.paste(mug, (150 * S, 700 * S), mug)

# flying droplets, frozen mid-spill (just above the mug mouth)
for (dx, dy, r) in [(470, 745, 11), (500, 710, 8), (445, 705, 7)]:
    ell([(dx - r) * S, (dy - r) * S, (dx + r) * S, (dy + r) * S], fill=COFFEE)
    ell([(dx - r * 0.4) * S, (dy - r * 0.5) * S, (dx + r * 0.2) * S, (dy - r * 0.1) * S], fill=COFFEE_LIGHT)

d = ImageDraw.Draw(img, "RGBA")

# ---------- cat ----------
# tail, curled flat on the floor to the right, tip resting in a coffee blob
blob(940, 845, 36, 20, COFFEE)
tail_pts = [(815, 850), (875, 878), (925, 868), (945, 845)]
for (x1, y1), (x2, y2) in zip(tail_pts, tail_pts[1:]):
    d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill=OUTLINE, width=40 * S)
for (x1, y1), (x2, y2) in zip(tail_pts, tail_pts[1:]):
    d.line([(x1 * S, y1 * S), (x2 * S, y2 * S)], fill=ORANGE, width=30 * S)
for (jx, jy) in tail_pts:
    ell([(jx - 15) * S, (jy - 15) * S, (jx + 15) * S, (jy + 15) * S], fill=ORANGE)
# tail stripes
for (tx, ty) in [(872, 878), (912, 872)]:
    d.line([(tx * S, (ty - 14) * S), (tx * S, (ty + 14) * S)], fill=ORANGE_DARK, width=7 * S)

# body: sitting, big and upright
ell([470 * S, 470 * S, 830 * S, 880 * S], fill=ORANGE, outline=OUTLINE, width=6 * S)
# belly patch
ell([540 * S, 600 * S, 760 * S, 875 * S], fill=CREAM_FUR)

# ears: flattened back (guilty!)
poly([(520, 300), (470, 210), (590, 250)], fill=ORANGE, outline=OUTLINE, width=5 * S)
poly([(545, 278), (520, 225), (575, 258)], fill=PINK)
poly([(770, 290), (830, 205), (700, 245)], fill=ORANGE, outline=OUTLINE, width=5 * S)
poly([(745, 268), (775, 220), (718, 255)], fill=PINK)

# head
ell([500 * S, 240 * S, 800 * S, 540 * S], fill=ORANGE, outline=OUTLINE, width=6 * S)
# forehead stripes
for (fx, fy) in [(620, 285), (650, 275), (680, 285)]:
    arc([(fx - 18) * S, (fy - 22) * S, (fx + 18) * S, (fy + 22) * S], 250, 290, ORANGE_DARK, 7 * S)
# eyes: HUGE, white, pupils looking sideways at the viewer
for (ex, ey) in [(585, 375), (705, 375)]:
    ell([(ex - 52) * S, (ey - 58) * S, (ex + 52) * S, (ey + 58) * S], fill=WHITE, outline=OUTLINE, width=5 * S)
    # pupils shifted left (sideways guilty glance)
    ell([(ex - 42) * S, (ey - 26) * S, (ex + 2) * S, (ey + 26) * S], fill=BLACK)
    ell([(ex - 36) * S, (ey - 22) * S, (ex - 16) * S, (ey - 2) * S], fill=WHITE)
# raised worried eyebrows
arc([545 * S, 285 * S, 625 * S, 335 * S], 200, 340, OUTLINE, 6 * S)
arc([665 * S, 285 * S, 745 * S, 335 * S], 200, 340, OUTLINE, 6 * S)
# nose + mouth: tiny flat line (frozen, saying nothing)
poly([(638, 448), (662, 448), (650, 464)], fill=PINK_DARK, outline=OUTLINE, width=3 * S)
line([(650, 466), (650, 482)], OUTLINE, 4 * S)
line([(622, 486), (678, 486)], OUTLINE, 5 * S)  # tight flat mouth
# whiskers
for (wx, wy, dx) in [(520, 440, -70), (522, 460, -72), (525, 480, -68)]:
    line([(wx * S, wy * S), ((wx + dx) * S, (wy + 12) * S)], (90, 60, 35, 255), 3 * S)
for (wx, wy, dx) in [(780, 440, 70), (778, 460, 72), (775, 480, 68)]:
    line([(wx * S, wy * S), ((wx + dx) * S, (wy + 12) * S)], (90, 60, 35, 255), 3 * S)
# blush of shame
ell([545 * S, 455 * S, 585 * S, 480 * S], fill=(245, 150, 120, 110))
ell([715 * S, 455 * S, 755 * S, 480 * S], fill=(245, 150, 120, 110))

# sweat drop of guilt, by the head
poly([(822, 318), (846, 368), (798, 368)], fill=(110, 190, 230, 255), outline=(60, 120, 160, 255), width=4 * S)
ell([798 * S, 352 * S, 846 * S, 394 * S], fill=(110, 190, 230, 255), outline=(60, 120, 160, 255), width=4 * S)

# front leg planted on the floor (left)
rr([520 * S, 640 * S, 600 * S, 860 * S], 30 * S, fill=ORANGE, outline=OUTLINE, width=5 * S)
ell([515 * S, 820 * S, 605 * S, 880 * S], fill=ORANGE, outline=OUTLINE, width=5 * S)
for tx in (540, 560, 580):
    line([(tx * S, 845 * S), (tx * S, 872 * S)], OUTLINE, 3 * S)

# front leg RAISED, frozen mid-air (the smoking gun paw)
# upper arm angled up-out from the shoulder
poly([(700, 640), (760, 560), (800, 600), (745, 690)], fill=ORANGE, outline=OUTLINE, width=5 * S)
# raised paw, open, toes visible
ell([755 * S, 520 * S, 845 * S, 610 * S], fill=ORANGE, outline=OUTLINE, width=5 * S)
ell([760 * S, 515 * S, 790 * S, 545 * S], fill=ORANGE, outline=OUTLINE, width=4 * S)
ell([785 * S, 508 * S, 815 * S, 538 * S], fill=ORANGE, outline=OUTLINE, width=4 * S)
ell([810 * S, 515 * S, 840 * S, 545 * S], fill=ORANGE, outline=OUTLINE, width=4 * S)
# motion lines: the paw just stopped moving
for (mx, my) in [(860, 540), (868, 570), (855, 600)]:
    arc([(mx - 14) * S, (my - 14) * S, (mx + 14) * S, (my + 14) * S], 300, 60, OUTLINE, 5 * S)
# a coffee drip on the raised paw (evidence!)
ell([772 * S, 560 * S, 792 * S, 585 * S], fill=COFFEE)

# ---------- caption banner ----------
rr([150 * S, 918 * S, 874 * S, 992 * S], 34 * S, fill=BANNER)
font = ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf", 44 * S)
text = "\u201cIt was already like that.\u201d"
tw = d.textlength(text, font=font)
d.text(((W - tw) / 2, 932 * S), text, font=font, fill=WHITE)

img = img.resize((1024, 1024), Image.LANCZOS)
img.save("entry.png", optimize=True)
print("saved entry.png")
