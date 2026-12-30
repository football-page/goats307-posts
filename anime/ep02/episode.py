"""حلم المهاجم — الحلقة 2: المدرّب العجوز. Usage: python3 episode.py out_video_only.mp4  (or --frame t out.png)"""
import math
import subprocess
import sys

from PIL import ImageDraw

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "anime"))
from anime_lib import (FPS, H, W, INK, WHITE, ball, brand, bubble, drama_bg, ease, face, fade, font, lerp,
                       narration, person, place, text, vgrad)

EP = 2
# (duration, scene function)
SC = []


def scene(dur):
    def deco(fn):
        SC.append((dur, fn))
        return fn
    return deco


@scene(3.6)
def title(t, dur):
    img = place("dirt_pitch")
    img = fade(img, 0.45)
    d = ImageDraw.Draw(img)
    k = ease(t / 0.9)
    text(d, (W / 2, 760 - 80 * (1 - k)), "حلم المهاجم", font(900, 150), (255, 214, 60), stroke=9)
    text(d, (W / 2, 930), "الحلقة 2: المدرّب العجوز", font(900, 72), WHITE, stroke=5)
    text(d, (W / 2, 1050), "مسلسل أنمي كروي", font(700, 50), (230, 230, 240), stroke=3)
    return fade(img, max(0, (t - dur + 0.3) / 0.3))


@scene(4.2)
def dawn_run(t, dur):
    img = place("dirt_pitch")
    x = lerp(-120, 620, t / dur)
    person(img, "sami", x, 1720, 1.1, "run", t * 1.6)
    ball(ImageDraw.Draw(img), x + 120, 1700, 34, t * 10, plastic=True)
    narration(img, "الفجر.. ملعب ترابي قديم. بقيت أيام قليلة على يوم الجمعة", ease((t - 0.3) / 0.5), y=420)
    return img


@scene(4.8)
def miss(t, dur):
    img = place("dirt_pitch")
    d = ImageDraw.Draw(img)
    person(img, "sami", 260, 1720, 1.15, "kick", ease(t / 0.35))
    if t < 0.35:
        ball(d, 430, 1710, 36, 0, plastic=True)
    elif t < 1.6:
        q = ease((t - 0.35) / 1.0)
        ball(d, lerp(430, 1150, q), lerp(1710, 700, q), 36, t * 20, plastic=True)  # way over the bar
    if t > 1.2:
        bubble(img, "فوق العارضة.. مرة أخرى!", 520, 560, ease((t - 1.2) / 0.3), tail=(320, 1180), size=56)
    if t > 3.0:
        bubble(img, "لماذا لا تدخل؟!", 520, 860, ease((t - 3.0) / 0.3), size=70, shout=True)
    return img


@scene(4.4)
def old_man_laughs(t, dur):
    img = place("dirt_pitch")
    person(img, "coach", 750, 1730, 1.2, "stand", flip=True)
    person(img, "sami", 280, 1730, 1.1, "sad")
    ball(ImageDraw.Draw(img), 420, 1715, 34, 0, plastic=True)
    bubble(img, "ها ها ها!", 760, 520, ease((t - 0.2) / 0.3), tail=(760, 1080), size=70, shout=True)
    if t > 1.6:
        bubble(img, "أنت تركل بقوة.. لكن بلا عقل يا بنيّ", 540, 820, ease((t - 1.6) / 0.4), tail=(740, 1090), size=52, maxw=820)
    return img


@scene(4.8)
def perfect_shot(t, dur):
    img = place("dirt_pitch")
    d = ImageDraw.Draw(img)
    person(img, "sami", 120, 1780, 0.95, "stand")
    person(img, "coach", 430, 1730, 1.15, "kick", ease((t - 0.5) / 0.35))
    if t < 0.85:
        ball(d, 580, 1715, 36, 0, plastic=True)
    else:
        q = ease(min(1.0, (t - 0.85) / 0.9))
        bx = lerp(580, 960, q)
        by = lerp(1715, 1200, q) - math.sin(q * math.pi) * 260  # curls in under the bar
        ball(d, bx, by, 36 * lerp(1, 0.8, q), t * 18, plastic=True)
        if t > 1.75:  # net ripple
            for i in range(6):
                r = 18 + i * 12 + min(1.0, t - 1.75) * 30
                d.arc([960 - r, 1200 - r, 960 + r, 1200 + r], 0, 360, fill=(255, 255, 255), width=3)
    if t > 1.9:
        bubble(img, "في الزاوية تماماً!!", 540, 520, ease((t - 1.9) / 0.3), size=74, shout=True)
    if t > 3.2:
        bubble(img, "كيف فعلتها؟!", 300, 860, ease((t - 3.2) / 0.3), tail=(140, 1330), size=58)
    return img


@scene(4.8)
def condition(t, dur):
    img = drama_bg((70, 80, 120), (30, 30, 60), int(t * 8), (150, 160, 210))
    face(img, "coach", W / 2, 1080, lerp(0.92, 1.0, t / dur), "determined", blink=1.0 if 2.0 < t < 2.12 else 0.0)
    bubble(img, "اسمي أبو خليل. سأدرّبك حتى الجمعة.. بشرط واحد", W / 2, 400, ease((t - 0.2) / 0.4), tail=(540, 620), size=52, maxw=840)
    if t > 2.4:
        narration(img, "ألّا تستسلم أبداً!", ease((t - 2.4) / 0.3), y=1640, size=72)
    return img


@scene(3.4)
def promise(t, dur):
    img = drama_bg((90, 170, 255), (40, 80, 200), int(t * 10), (200, 230, 255))
    face(img, "sami", W / 2, 1050, lerp(0.95, 1.05, t / dur), "determined", glint=ease((t - 0.8) / 0.4))
    bubble(img, "أعدك يا أبا خليل!", W / 2, 400, ease((t - 0.2) / 0.3), tail=(560, 600), size=70, shout=True)
    return img


@scene(4.6)
def to_be_continued(t, dur):
    img = drama_bg((255, 170, 60), (220, 60, 50), 4, (255, 230, 180))
    face(img, "sami", W / 2, 1180, 0.8, "surprised")
    d = ImageDraw.Draw(img)
    text(d, (W / 2, 400), "يتبع...", font(900, 150), WHITE, stroke=10, stroke_fill=(150, 20, 30))
    k = ease((t - 0.5) / 0.5)
    if k > 0:
        narration(img, "لكن التدريب سيكون أقسى مما تخيّل!", k, y=600, size=52)
        narration(img, "الحلقة القادمة: التدريب", ease((t - 1.3) / 0.5), y=740, size=52)
        narration(img, "هل سيتحمّل سامي تدريب أبي خليل؟ اكتبوا رأيكم", ease((t - 1.9) / 0.5), y=1690, size=48)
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
