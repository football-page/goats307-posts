"""Drawing kit for the original anime series «حلم المهاجم» (@goats_307).
Characters, places, speech bubbles and captions, all drawn with Pillow. 1080x1920 frames.
"""
import math
import random

import numpy as np
from PIL import Image, ImageDraw, ImageFilter, ImageFont

import os
FONTS = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "fonts")
W, H, FPS = 1080, 1920, 30
INK = (25, 20, 35)
WHITE = (255, 255, 255)

# ---------------- cast (original designs) ----------------
CAST = {
    "sami": dict(hair=(40, 60, 140), hair_hi=(90, 130, 230), skin=(245, 210, 180), skin_sh=(222, 176, 148),
                 eye=(30, 110, 200), shirt=(70, 150, 110), shirt_sh=(50, 115, 85), shorts=(60, 60, 80),
                 style="spiky", mustache=False, number=None),
    "father": dict(hair=(150, 150, 155), hair_hi=(200, 200, 205), skin=(225, 185, 150), skin_sh=(195, 150, 120),
                   eye=(90, 60, 40), shirt=(140, 100, 70), shirt_sh=(110, 75, 50), shorts=(70, 60, 55),
                   style="short", mustache=True, number=None),
    "coach": dict(hair=(235, 235, 235), hair_hi=(255, 255, 255), skin=(215, 170, 135), skin_sh=(185, 140, 110),
                  eye=(70, 70, 70), shirt=(40, 40, 60), shirt_sh=(25, 25, 40), shorts=(40, 40, 60),
                  style="bald", mustache=True, number=None),
}


def font(w, s):
    return ImageFont.truetype(f"{FONTS}/cairo-{w}.ttf", s, layout_engine=ImageFont.Layout.RAQM)


def ease(t):
    t = max(0.0, min(1.0, t))
    return 1 - (1 - t) ** 3


def lerp(a, b, t):
    return a + (b - a) * t


def is_ar(s):
    return any("\u0600" <= c <= "\u06ff" for c in s)


def text(d, xy, s, f, fill, anchor="mm", stroke=0, stroke_fill=INK):
    kw = {"direction": "rtl"} if is_ar(s) else {}
    d.text(xy, s, font=f, fill=fill, anchor=anchor, stroke_width=stroke, stroke_fill=stroke_fill, **kw)


def wrap(d, s, f, maxw):
    lines, cur = [], ""
    for w in s.split():
        test = (cur + " " + w).strip()
        kw = {"direction": "rtl"} if is_ar(test) else {}
        if d.textlength(test, font=f, **kw) <= maxw or not cur:
            cur = test
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def vgrad(top, bottom, h=H):
    a = np.linspace(0, 1, h)[:, None]
    col = (np.array(top)[None, :] * (1 - a) + np.array(bottom)[None, :] * a).astype("uint8")
    return Image.fromarray(np.repeat(col[:, None, :], W, axis=1))


def add_light(img, light):
    return Image.fromarray(np.clip(np.asarray(img, "int16") + np.asarray(light, "int16"), 0, 255).astype("uint8"))


# ---------------- places ----------------
def _alley():
    img = vgrad((255, 150, 90), (120, 70, 140))  # sunset
    d = ImageDraw.Draw(img)
    d.ellipse([380, 380, 700, 700], fill=(255, 220, 140))
    rnd = random.Random(2)
    # far buildings
    x = -40
    while x < W:
        w = rnd.randrange(120, 220)
        top = rnd.randrange(560, 820)
        d.rectangle([x, top, x + w, 1300], fill=(150, 90, 120))
        x += w + 10
    # near walls left & right
    for side in (0, 1):
        x0, x1 = (0, 300) if side == 0 else (780, W)
        d.rectangle([x0, 300, x1, 1400], fill=(215, 175, 130))
        for wy in range(380, 1250, 230):
            for wx in range(x0 + 40, x1 - 60, 130):
                d.rectangle([wx, wy, wx + 80, wy + 120], fill=(90, 70, 90))
                d.rectangle([wx + 4, wy + 4, wx + 76, wy + 116], fill=(255, 210, 120) if rnd.random() < .4 else (110, 90, 120))
    # laundry line
    d.line([(300, 520), (780, 560)], fill=INK, width=3)
    for i, c in enumerate([(240, 80, 80), (80, 160, 240), (250, 250, 250), (250, 200, 60)]):
        lx = 340 + i * 110
        ly = 523 + i * 9
        d.rectangle([lx, ly, lx + 60, ly + 70], fill=c)
    # ground + chalk goal on the back wall
    d.rectangle([0, 1400, W, H], fill=(170, 150, 130))
    for i in range(0, W, 90):
        d.line([(i, 1400), (i - 200, H)], fill=(155, 135, 118), width=3)
    d.rectangle([300, 1000, 780, 1400], fill=(200, 160, 120))
    d.line([(380, 1400), (380, 1150), (700, 1150), (700, 1400)], fill=WHITE, width=10)
    return img


def _home():
    img = vgrad((40, 40, 70), (20, 18, 35))
    d = ImageDraw.Draw(img)
    d.rectangle([0, 1350, W, H], fill=(90, 60, 50))
    for i in range(0, W, 120):
        d.line([(i, 1350), (i, H)], fill=(75, 50, 42), width=4)
    d.rectangle([660, 520, 960, 900], fill=(25, 30, 60))  # window, night
    d.line([(810, 520), (810, 900)], fill=(80, 60, 50), width=12)
    d.line([(660, 710), (960, 710)], fill=(80, 60, 50), width=12)
    d.ellipse([860, 560, 920, 620], fill=(240, 240, 210))  # moon
    d.rectangle([120, 700, 380, 1000], fill=(70, 50, 40))  # picture frame
    d.rectangle([140, 720, 360, 980], fill=(60, 120, 80))
    d.ellipse([235, 830, 265, 860], fill=WHITE)
    lamp = Image.new("RGB", (W, H))
    ImageDraw.Draw(lamp).ellipse([200, 100, 900, 900], fill=(90, 70, 30))
    lamp = lamp.filter(ImageFilter.GaussianBlur(160))
    img = add_light(img, lamp)
    d = ImageDraw.Draw(img)
    d.line([(540, 0), (540, 300)], fill=INK, width=4)
    d.polygon([(470, 380), (610, 380), (570, 300), (510, 300)], fill=(240, 200, 110))
    return img


def _night_wall():
    img = vgrad((15, 20, 55), (35, 30, 70))
    d = ImageDraw.Draw(img)
    rnd = random.Random(9)
    for _ in range(80):
        x, y = rnd.randrange(W), rnd.randrange(0, 400)
        d.ellipse([x - 2, y - 2, x + 2, y + 2], fill=(255, 255, 230))
    d.rectangle([0, 420, W, 1500], fill=(120, 105, 120))
    for y in range(420, 1500, 70):  # bricks
        off = 60 if (y // 70) % 2 else 0
        for x in range(-off, W, 120):
            d.rectangle([x + 3, y + 3, x + 117, y + 67], outline=(100, 88, 104), width=3)
    d.rectangle([0, 1500, W, H], fill=(50, 45, 60))
    lamp = Image.new("RGB", (W, H))
    ImageDraw.Draw(lamp).ellipse([140, 300, 940, 1300], fill=(110, 95, 50))
    return add_light(img, lamp.filter(ImageFilter.GaussianBlur(140)))


def _dirt_pitch():
    """Old dirt pitch at dawn (episode 2+): rusty goal on the right, houses far away."""
    img = vgrad((120, 150, 210), (255, 175, 120))  # dawn sky
    d = ImageDraw.Draw(img)
    sun = Image.new("RGB", (W, H))
    ImageDraw.Draw(sun).ellipse([250, 900, 830, 1480], fill=(120, 80, 30))
    img = add_light(img, sun.filter(ImageFilter.GaussianBlur(120)))
    d = ImageDraw.Draw(img)
    d.ellipse([450, 1080, 630, 1260], fill=(255, 230, 160))  # rising sun
    rnd = random.Random(5)
    x = -30
    while x < W:  # far houses
        w = rnd.randrange(90, 170)
        top = rnd.randrange(1060, 1180)
        d.rectangle([x, top, x + w, 1300], fill=(110, 90, 120))
        if rnd.random() < .5:
            d.rectangle([x + w // 3, top + 30, x + w // 3 + 26, top + 60], fill=(255, 210, 120))
        x += w + 6
    d.rectangle([0, 1300, W, H], fill=(170, 120, 80))  # dirt
    for _ in range(140):
        px, py = rnd.randrange(W), rnd.randrange(1310, H)
        d.ellipse([px - 4, py - 2, px + 4, py + 2], fill=(145, 100, 65))
    for _ in range(25):  # dry grass tufts
        px, py = rnd.randrange(W), rnd.randrange(1320, H)
        for k in range(4):
            d.line([(px, py), (px - 12 + k * 8, py - 22)], fill=(120, 140, 70), width=3)
    d.line([(0, 1520), (W, 1440)], fill=(225, 210, 190), width=6)  # faded chalk line
    # rusty goal (posts x 640..1010, bar y 1150, ground 1480)
    for gx in range(660, 1000, 34):
        d.line([(gx, 1160), (gx + 20, 1470)], fill=(200, 200, 200), width=2)
    for gy in range(1180, 1470, 34):
        d.line([(650, gy), (1000, gy)], fill=(200, 200, 200), width=2)
    d.line([(640, 1480), (640, 1150), (1010, 1150), (1010, 1480)], fill=(150, 80, 50), width=16)
    d.line([(640, 1150), (1010, 1150)], fill=(190, 110, 70), width=6)
    return img


PLACES = {}


def place(name):
    if name not in PLACES:
        PLACES[name] = {"alley": _alley, "home": _home, "night_wall": _night_wall, "dirt_pitch": _dirt_pitch}[name]()
    return PLACES[name].copy()


def speed_lines(img, cx, cy, n, seed, col=(255, 255, 255), inner=330):
    d = ImageDraw.Draw(img)
    rnd = random.Random(seed)
    for _ in range(n):
        a = rnd.uniform(0, 2 * math.pi)
        r1 = rnd.uniform(inner, inner + 220)
        w = rnd.uniform(0.004, 0.014)
        d.polygon([(cx + math.cos(a - w) * 1800, cy + math.sin(a - w) * 1800),
                   (cx + math.cos(a) * r1, cy + math.sin(a) * r1),
                   (cx + math.cos(a + w) * 1800, cy + math.sin(a + w) * 1800)], fill=col)


def drama_bg(top, bottom, seed, col):
    img = vgrad(top, bottom)
    speed_lines(img, W // 2, 900, 90, seed, col)
    return img


# ---------------- close-up face ----------------
def face(img, who, cx, cy, s, expr="determined", blink=0.0, glint=0.0, tear=0.0, mouth_open=0.0):
    c = CAST[who]
    d = ImageDraw.Draw(img)
    S = lambda v: v * s
    sk, sh = c["skin"], c["skin_sh"]
    # neck + shirt
    d.rectangle([cx - S(90), cy + S(250), cx + S(90), cy + S(420)], fill=sh)
    d.polygon([(cx - S(440), cy + S(760)), (cx - S(210), cy + S(380)), (cx + S(210), cy + S(380)),
               (cx + S(440), cy + S(760))], fill=c["shirt"])
    d.polygon([(cx - S(90), cy + S(380)), (cx, cy + S(450)), (cx + S(90), cy + S(380))], fill=sh)
    if c["style"] != "bald":
        d.ellipse([cx - S(320), cy - S(360), cx + S(320), cy + S(220)], fill=c["hair"])
    d.polygon([(cx - S(250), cy - S(80)), (cx - S(235), cy + S(120)), (cx - S(120), cy + S(270)), (cx, cy + S(320)),
               (cx + S(120), cy + S(270)), (cx + S(235), cy + S(120)), (cx + S(250), cy - S(80))], fill=sk)
    d.ellipse([cx - S(250), cy - S(300), cx + S(250), cy + S(120)], fill=sk)
    for sx in (-1, 1):  # ears
        d.ellipse([cx + sx * S(250) - S(35), cy - S(20), cx + sx * S(250) + S(35), cy + S(90)], fill=sk)
    if who == "sami":
        for sx in (-1, 1):
            d.ellipse([cx + sx * S(150) - S(55), cy + S(110), cx + sx * S(150) + S(55), cy + S(140)], fill=(255, 180, 180))
    # eyes
    for sx in (-1, 1):
        ex, ey = cx + sx * S(105), cy + S(30)
        h = S(85 if who == "sami" else 55)
        if expr == "happy":
            d.arc([ex - S(55), ey - S(30), ex + S(55), ey + S(50)], 200, 340, fill=INK, width=int(S(14)))
        elif blink > 0.5:
            d.line([(ex - S(60), ey), (ex + S(60), ey)], fill=INK, width=int(S(10)))
        else:
            pr = 0.5 if expr == "surprised" else 1.0
            d.ellipse([ex - S(62), ey - h, ex + S(62), ey + h], fill=WHITE)
            d.ellipse([ex - S(48) * pr, ey - h * 0.9 * pr, ex + S(48) * pr, ey + h * 0.95 * pr], fill=c["eye"])
            d.ellipse([ex - S(30) * pr, ey - h * 0.5 * pr, ex + S(30) * pr, ey + h * 0.8 * pr], fill=tuple(v // 3 for v in c["eye"]))
            d.ellipse([ex - S(16) * pr, ey - h * 0.15, ex + S(16) * pr, ey + h * 0.35], fill=INK)
            d.ellipse([ex - S(36), ey - h * 0.75, ex - S(8), ey - h * 0.35], fill=WHITE)
            d.arc([ex - S(66), ey - h - S(6), ex + S(66), ey + h], 200, 340, fill=INK, width=int(S(12)))
            if glint > 0:
                gx, gy, gr = ex - S(22), ey - h * 0.55, S(44) * glint
                d.polygon([(gx, gy - gr), (gx + gr * .2, gy), (gx, gy + gr), (gx - gr * .2, gy)], fill=WHITE)
                d.polygon([(gx - gr, gy), (gx, gy + gr * .2), (gx + gr, gy), (gx, gy - gr * .2)], fill=WHITE)
        # brows
        inner_y = {"determined": 25, "angry": 45, "sad": -35, "surprised": -40, "happy": -10}[expr]
        bx0, bx1 = ex + sx * S(75), ex - sx * S(10)  # outer -> inner
        d.line([(bx0, ey - S(115)), (bx1, ey - S(115) + S(inner_y))], fill=INK if who == "sami" else c["hair"],
               width=int(S(18 if who != "sami" else 16)))
    if tear > 0:
        tx, ty = cx - S(150), cy + S(100) + S(140) * tear
        d.ellipse([tx - S(18), ty - S(28), tx + S(18), ty + S(18)], fill=(150, 210, 255))
    d.line([(cx + S(6), cy + S(120)), (cx - S(6), cy + S(150))], fill=sh, width=int(S(8)))
    # mustache
    if c["mustache"]:
        d.chord([cx - S(110), cy + S(150), cx + S(110), cy + S(230)], 180, 360, fill=c["hair"])
    # mouth
    my = cy + S(215)
    if expr in ("angry", "surprised") or mouth_open > 0:
        o = max(mouth_open, 0.6 if expr == "angry" else 0.4)
        d.ellipse([cx - S(55), my - S(15), cx + S(55), my + S(15) + S(70) * o], fill=(120, 30, 40))
    elif expr == "happy":
        d.chord([cx - S(70), my - S(30), cx + S(70), my + S(50)], 0, 180, fill=(120, 30, 40))
    elif expr == "sad":
        d.arc([cx - S(50), my, cx + S(50), my + S(50)], 200, 340, fill=INK, width=int(S(9)))
    else:
        d.line([(cx - S(40), my), (cx + S(40), my - S(8))], fill=INK, width=int(S(9)))
    # hair styles
    if c["style"] == "spiky":
        spikes = [(-330, -60), (-280, -230), (-180, -150), (-140, -330), (-40, -170), (20, -360), (90, -170),
                  (170, -330), (190, -140), (290, -240), (330, -60)]
        d.polygon([(cx - S(330), cy - S(60))] + [(cx + S(x), cy + S(y)) for x, y in spikes] +
                  [(cx + S(330), cy - S(60)), (cx + S(300), cy - S(300)), (cx, cy - S(420)), (cx - S(300), cy - S(300))],
                  fill=c["hair"])
        for x, y in [(-200, -90), (-60, -100), (80, -95), (220, -80)]:
            d.polygon([(cx + S(x - 70), cy - S(230)), (cx + S(x), cy + S(y)), (cx + S(x + 70), cy - S(230))], fill=c["hair"])
        for x in (-150, 40, 200):
            d.line([(cx + S(x), cy - S(330)), (cx + S(x + 40), cy - S(220))], fill=c["hair_hi"], width=int(S(14)))
    elif c["style"] == "short":
        d.chord([cx - S(270), cy - S(340), cx + S(270), cy + S(40)], 180, 360, fill=c["hair"])
        d.rectangle([cx - S(270), cy - S(160), cx - S(225), cy + S(40)], fill=c["hair"])
        d.rectangle([cx + S(225), cy - S(160), cx + S(270), cy + S(40)], fill=c["hair"])
    else:  # bald with side hair
        for sx in (-1, 1):
            d.ellipse([cx + sx * S(245) - S(40), cy - S(120), cx + sx * S(245) + S(40), cy + S(30)], fill=c["hair"])
        d.arc([cx - S(120), cy - S(280), cx + S(40), cy - S(200)], 200, 300, fill=c["skin_sh"], width=int(S(10)))


# ---------------- full body (side view, faces right; flip=True faces left) ----------------
def person(img, who, x, y, s, pose="stand", k=0.0, flip=False):
    """pose: stand, kick (k 0..1), run (k = phase), sad, point (arm raised)."""
    c = CAST[who]
    layer = Image.new("RGBA", (int(700 * s), int(900 * s)), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    S = lambda v: v * s
    ox, oy = layer.width / 2, layer.height - S(20)  # feet anchor in layer
    lean = {"sad": -20, "run": 18, "kick": 8}.get(pose, 0)
    hip = (ox, oy - S(210))
    shd = (ox + S(lean), oy - S(400) + (S(15) if pose == "sad" else 0))
    leg = dict(fill=c["skin_sh"], width=int(S(34)), joint="curve")
    shoe = (230, 230, 240) if who == "sami" else INK
    if pose == "kick":
        d.line([hip, (ox - S(30), oy - S(100)), (ox - S(40), oy)], **leg)
        d.ellipse([ox - S(70), oy - S(20), ox - S(10), oy + S(10)], fill=shoe)
        ang = math.radians(lerp(-120, 80, k))
        knee = (hip[0] + math.sin(ang * .6) * S(115), hip[1] + math.cos(ang * .6) * S(115))
        foot = (knee[0] + math.sin(ang) * S(110), knee[1] + math.cos(ang) * S(110))
        d.line([hip, knee, foot], fill=c["skin"], width=int(S(36)), joint="curve")
        d.ellipse([foot[0] - S(28), foot[1] - S(18), foot[0] + S(28), foot[1] + S(18)], fill=shoe)
    else:
        sw = math.sin(k * 2 * math.pi) if pose == "run" else 0
        for sign, col in ((1, c["skin_sh"]), (-1, c["skin"])):
            fx = ox + sign * sw * S(90)
            fy = oy - (max(0, sign * sw) * S(60) if pose == "run" else 0)
            knee = ((hip[0] + fx) / 2 + S(20) * abs(sw), (hip[1] + fy) / 2)
            d.line([hip, knee, (fx, fy)], fill=col, width=int(S(34)), joint="curve")
            d.ellipse([fx - S(25), fy - S(18), fx + S(35), fy + S(12)], fill=shoe)
    d.polygon([(hip[0] - S(55), hip[1] - S(20)), (hip[0] + S(55), hip[1] - S(20)), (hip[0] + S(62), hip[1] + S(65)),
               (hip[0] - S(62), hip[1] + S(65))], fill=c["shorts"])
    d.polygon([(shd[0] - S(72), shd[1]), (shd[0] + S(72), shd[1]), (hip[0] + S(56), hip[1]), (hip[0] - S(56), hip[1])], fill=c["shirt"])
    arm = dict(fill=c["skin"], width=int(S(28)), joint="curve")
    if pose == "point":
        d.line([(shd[0] + S(40), shd[1] + S(20)), (shd[0] + S(150), shd[1] - S(40)), (shd[0] + S(250), shd[1] - S(90))], **arm)
        d.line([(shd[0] - S(40), shd[1] + S(20)), (shd[0] - S(70), shd[1] + S(140)), (shd[0] - S(40), shd[1] + S(230))], **arm)
    elif pose == "sad":
        for sx in (-1, 1):
            d.line([(shd[0] + sx * S(50), shd[1] + S(20)), (shd[0] + sx * S(65), shd[1] + S(140)), (shd[0] + sx * S(55), shd[1] + S(240))], **arm)
    else:
        sw = math.sin(k * 2 * math.pi) if pose == "run" else (0.6 if pose == "kick" else 0)
        d.line([(shd[0] - S(45), shd[1] + S(20)), (shd[0] - S(130), shd[1] + S(80) - S(60) * sw), (shd[0] - S(190), shd[1] - S(10) - S(70) * sw)], **arm)
        d.line([(shd[0] + S(45), shd[1] + S(20)), (shd[0] + S(110), shd[1] + S(120) + S(30) * sw), (shd[0] + S(170), shd[1] + S(170))], **arm)
    hx, hy = shd[0] + S(10), shd[1] - S(85) + (S(15) if pose == "sad" else 0)
    d.ellipse([hx - S(70), hy - S(75), hx + S(70), hy + S(75)], fill=c["skin"])
    if c["style"] == "spiky":
        d.polygon([(hx - S(90), hy), (hx - S(120), hy - S(70)), (hx - S(60), hy - S(70)), (hx - S(70), hy - S(130)),
                   (hx, hy - S(95)), (hx + S(40), hy - S(150)), (hx + S(60), hy - S(80)), (hx + S(95), hy - S(60)),
                   (hx + S(40), hy - S(30)), (hx - S(40), hy - S(40))], fill=c["hair"])
    elif c["style"] == "short":
        d.chord([hx - S(75), hy - S(85), hx + S(75), hy + S(20)], 180, 360, fill=c["hair"])
        d.rectangle([hx - S(75), hy - S(35), hx - S(45), hy + S(15)], fill=c["hair"])
    else:
        d.ellipse([hx - S(80), hy - S(20), hx - S(50), hy + S(30)], fill=c["hair"])
    ey = hy + (S(10) if pose == "sad" else -S(5))
    d.ellipse([hx + S(30), ey - S(14), hx + S(50), ey + S(14)], fill=INK)
    if c["mustache"]:
        d.chord([hx + S(20), hy + S(25), hx + S(80), hy + S(55)], 180, 360, fill=c["hair"])
    if flip:
        layer = layer.transpose(Image.FLIP_LEFT_RIGHT)
    img.paste(layer, (int(x - layer.width / 2), int(y - oy)), layer)


def ball(d, x, y, r, rot, plastic=False):
    base = (250, 110, 60) if plastic else WHITE
    d.ellipse([x - r, y - r, x + r, y + r], fill=base, outline=INK, width=4)
    if plastic:
        d.arc([x - r * .7, y - r * .7, x + r * .7, y + r * .7], math.degrees(rot), math.degrees(rot) + 120, fill=(255, 200, 120), width=5)
        return
    for kk in range(5):
        a = rot + kk * 2 * math.pi / 5
        px, py = x + math.cos(a) * r * .55, y + math.sin(a) * r * .55
        d.ellipse([px - r * .2, py - r * .2, px + r * .2, py + r * .2], fill=INK)


# ---------------- text overlays ----------------
def bubble(img, s, x, y, alpha=1.0, tail=(0, 0), size=58, maxw=760, shout=False):
    if alpha <= 0:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = font(900, size)
    lines = wrap(d, s, f, maxw)
    lh = int(size * 1.45)
    bw = max(d.textlength(l, font=f, direction="rtl") for l in lines) + 90
    bh = lh * len(lines) + 60
    x0, y0 = x - bw / 2, y - bh / 2
    a = int(255 * alpha)
    if tail != (0, 0):
        d.polygon([(x - 40, y + bh / 2 - 10), (x + 40, y + bh / 2 - 10), tail], fill=(255, 255, 255, a), outline=(*INK, a))
    if shout:
        pts = []
        for i in range(36):
            ang = i * math.pi / 18
            rr = 1.0 if i % 2 == 0 else 1.12
            pts.append((x + math.cos(ang) * bw * .62 * rr, y + math.sin(ang) * bh * .75 * rr))
        d.polygon(pts, fill=(255, 255, 255, a), outline=(*INK, a), width=6)
    else:
        d.rounded_rectangle([x0, y0, x0 + bw, y0 + bh], 50, fill=(255, 255, 255, a), outline=(*INK, a), width=6)
    for i, l in enumerate(lines):
        text(d, (x, y0 + 30 + lh * i + lh / 2), l, f, (*INK, a))
    img.paste(layer, (0, 0), layer)


def narration(img, s, alpha=1.0, y=1600, size=60):
    if alpha <= 0:
        return
    layer = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    d = ImageDraw.Draw(layer)
    f = font(700, size)
    lines = wrap(d, s, f, 860)
    lh = int(size * 1.5)
    h = lh * len(lines) + 50
    d.rectangle([60, y - h / 2, W - 60, y + h / 2], fill=(10, 10, 25, int(200 * alpha)))
    d.rectangle([W - 76, y - h / 2, W - 60, y + h / 2], fill=(255, 200, 60, int(255 * alpha)))
    for i, l in enumerate(lines):
        text(d, (W / 2, y - h / 2 + 25 + lh * i + lh / 2), l, f, (255, 255, 255, int(255 * alpha)))
    img.paste(layer, (0, 0), layer)


def brand(img, episode):
    d = ImageDraw.Draw(img)
    text(d, (W - 60, 90), "كوكب الرياضة", font(900, 46), WHITE, "ra", 3)
    text(d, (60, 96), "@goats_307", font(700, 38), WHITE, "la", 3)
    text(d, (W / 2, 175), f"حلم المهاجم | الحلقة {episode}", font(700, 36), (255, 220, 120), "mm", 3)
    text(d, (W / 2, H - 70), "قصة وشخصيات خيالية من كوكب الرياضة", font(400, 32), (235, 235, 240), "mm", 2)


def fade(img, k, col=(0, 0, 0)):
    if k <= 0:
        return img
    return Image.blend(img, Image.new("RGB", img.size, col), min(1.0, k))
