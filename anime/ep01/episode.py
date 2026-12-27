"""حلم المهاجم — الحلقة 1: البداية. Usage: python3 episode1.py out_video_only.mp4  (or --frame t out.png)"""
import math
import subprocess
import sys

from PIL import ImageDraw

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "anime"))
from anime_lib import (FPS, H, W, INK, WHITE, ball, brand, bubble, drama_bg, ease, face, fade, font, lerp,
                       narration, person, place, text, vgrad)

EP = 1
# (duration, scene function)
SC = []


def scene(dur):
    def deco(fn):
        SC.append((dur, fn))
        return fn
    return deco


@scene(3.6)
def title(t, dur):
    img = place("alley")
    img = fade(img, 0.45)
    d = ImageDraw.Draw(img)
    k = ease(t / 0.9)
    text(d, (W / 2, 760 - 80 * (1 - k)), "حلم المهاجم", font(900, 150), (255, 214, 60), stroke=9)
    text(d, (W / 2, 930), "الحلقة 1: البداية", font(900, 72), WHITE, stroke=5)
    text(d, (W / 2, 1050), "مسلسل أنمي كروي", font(700, 50), (230, 230, 240), stroke=3)
    return fade(img, max(0, (t - dur + 0.3) / 0.3))


@scene(4.6)
def alley_play(t, dur):
    img = place("alley")
    d = ImageDraw.Draw(img)
    # Sami kicks the plastic ball against the chalk goal, twice
    cyc = (t % 2.0) / 2.0
    kick = ease(cyc / 0.3) if cyc < 0.3 else 1 - ease((cyc - 0.3) / 0.7)
    person(img, "sami", 300, 1700, 1.15, "kick", kick)
    if cyc < 0.3:
        bx, by = 470, 1690
    else:
        q = (cyc - 0.3) / 0.7
        tt = 1 - abs(1 - 2 * q)  # out to the wall and back
        bx, by = lerp(470, 560, tt), lerp(1690, 1300, tt) - math.sin(tt * math.pi) * 120
    ball(ImageDraw.Draw(img), bx, by, 38, t * 8, plastic=True)
    narration(img, "سامي.. 17 سنة. كل يوم بعد المدرسة يلعب في الحارة", ease((t - 0.3) / 0.5), y=420)
    return img


@scene(3.6)
def dream_face(t, dur):
    img = drama_bg((90, 170, 255), (40, 80, 200), int(t * 10), (200, 230, 255))
    face(img, "sami", W / 2, 1050, lerp(0.95, 1.05, t / dur), "happy" if t < 1.4 else "determined",
         glint=ease((t - 1.8) / 0.4))
    bubble(img, "يوماً ما سألعب في الملعب الكبير!", W / 2, 400, ease((t - 0.2) / 0.4), tail=(560, 600))
    return img


@scene(3.4)
def window_crash(t, dur):
    img = place("alley")
    d = ImageDraw.Draw(img)
    person(img, "sami", 300, 1700, 1.15, "kick", ease(t / 0.35))
    if t < 0.35:
        ball(d, 470, 1690, 38, 0, plastic=True)
    else:
        q = ease((t - 0.35) / 0.6)
        bx, by = lerp(470, 880, q), lerp(1690, 420, q)
        if t < 0.95:
            ball(d, bx, by, 38, t * 20, plastic=True)
    if t > 0.95:  # window at (880, 420) shatters
        cx, cy = 880, 440
        for i in range(10):
            a = i * 2 * math.pi / 10 + 0.3
            r = 30 + (t - 0.95) * 260
            d.polygon([(cx + math.cos(a) * r, cy + math.sin(a) * r), (cx + math.cos(a + .25) * (r + 30), cy + math.sin(a + .25) * (r + 30)),
                       (cx + math.cos(a + .1) * (r + 60), cy + math.sin(a + .1) * (r + 60))], fill=(200, 235, 255), outline=INK)
        bubble(img, "طراااخ!!", 540, 800, 1.0, size=110, shout=True)
    if t > 2.0:
        bubble(img, "يا ويلي...", 330, 1060, ease((t - 2.0) / 0.3), tail=(320, 1250), size=56)
    return img


@scene(4.6)
def father_angry(t, dur):
    img = place("home")
    person(img, "father", 760, 1720, 1.25, "point" if t > 0.6 else "stand", flip=True)
    person(img, "sami", 300, 1720, 1.1, "sad")
    bubble(img, "الكرة لن تُطعمك خبزاً يا سامي!", 540, 470, ease((t - 0.4) / 0.4), tail=(760, 760), size=60, maxw=820)
    if t > 2.6:
        bubble(img, "ركّز في دروسك وانسَ هذا الحلم.", 540, 760, ease((t - 2.6) / 0.4), tail=(760, 960), size=52, maxw=820)
    return img


@scene(3.8)
def sad_face(t, dur):
    img = vgrad((40, 50, 90), (15, 15, 35))
    d = ImageDraw.Draw(img)
    for i in range(60):  # rain
        x = (i * 97 + t * 300) % W
        y = (i * 211 + t * 1500) % H
        d.line([(x, y), (x - 15, y + 60)], fill=(150, 170, 220), width=3)
    face(img, "sami", W / 2, 1000, 1.0, "sad", tear=min(1.0, t / 2.5))
    narration(img, "في تلك الليلة لم ينم سامي...", ease((t - 0.4) / 0.5), y=380)
    return img


@scene(5.0)
def poster(t, dur):
    img = place("night_wall")
    d = ImageDraw.Draw(img)
    z = lerp(0.85, 1.1, ease(t / dur))
    pw, ph = 620 * z, 800 * z
    x0, y0 = W / 2 - pw / 2, 980 - ph / 2
    d.rectangle([x0, y0, x0 + pw, y0 + ph], fill=(250, 245, 225), outline=INK, width=5)
    d.rectangle([x0, y0, x0 + pw, y0 + 150 * z], fill=(220, 50, 60))
    text(d, (W / 2, y0 + 75 * z), "إعلان", font(900, int(80 * z)), WHITE)
    text(d, (W / 2, y0 + 270 * z), "تجارب لاعبين", font(900, int(84 * z)), INK)
    text(d, (W / 2, y0 + 390 * z), "نادي المدينة", font(900, int(70 * z)), (220, 50, 60))
    text(d, (W / 2, y0 + 500 * z), "للأعمار 16 - 19", font(700, int(52 * z)), INK)
    text(d, (W / 2, y0 + 610 * z), "يوم الجمعة - الملعب البلدي", font(700, int(48 * z)), INK)
    ball(d, W / 2, y0 + 710 * z, 40 * z, 0.5)
    for px_, py_ in ((x0 + 20, y0 + 20), (x0 + pw - 20, y0 + 20)):
        d.ellipse([px_ - 10, py_ - 10, px_ + 10, py_ + 10], fill=(180, 40, 40))
    if t > 3.0:
        bubble(img, "هذه فرصتي!", 540, 380, ease((t - 3.0) / 0.3), size=80, shout=True)
    return img


@scene(4.4)
def to_be_continued(t, dur):
    img = drama_bg((255, 170, 60), (220, 60, 50), 4, (255, 230, 180))
    face(img, "sami", W / 2, 1180, 0.8, "determined", glint=1.0)
    d = ImageDraw.Draw(img)
    text(d, (W / 2, 400), "يتبع...", font(900, 150), WHITE, stroke=10, stroke_fill=(150, 20, 30))
    k = ease((t - 0.6) / 0.5)
    if k > 0:
        narration(img, "الحلقة القادمة: المدرّب العجوز", k, y=600, size=56)
        narration(img, "هل سينجح سامي في التجربة؟ اكتبوا توقعكم 👇".replace(" 👇", ""), ease((t - 1.4) / 0.5), y=1690, size=50)
    return img


TOTAL = sum(d for d, _ in SC)


def frame(t):
    acc = 0
    for dur, fn in SC:
        if t < acc + dur:
            img = fn(t - acc, dur)
            # quick fade-in at each cut
            img = fade(img, max(0.0, 1 - (t - acc) / 0.15) * 0.6)
            break
        acc += dur
    else:
        img = SC[-1][1](SC[-1][0], SC[-1][0])
    brand(img, EP)
    return img


def render(out):
    cmd = ["ffmpeg", "-loglevel", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
           "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", out]
    p = subprocess.Popen(cmd, stdin=subprocess.PIPE)
    for i in range(int(TOTAL * FPS)):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close()
    p.wait()
    print("saved", out, TOTAL)


if __name__ == "__main__":
    if sys.argv[1] == "--frame":
        frame(float(sys.argv[2])).save(sys.argv[3])
    else:
        render(sys.argv[1])
