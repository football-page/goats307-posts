"""حلم المهاجم — الحلقة 3: التدريب. Usage: python3 episode.py out_video_only.mp4  (or --frame t out.png)"""
import math
import subprocess
import sys

from PIL import ImageDraw

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "anime"))
from anime_lib import (FPS, H, W, INK, WHITE, ball, brand, bubble, drama_bg, ease, face, fade, font, lerp,
                       narration, person, place, text, vgrad)

EP = 3
SC = []


def scene(dur):
    def deco(fn):
        SC.append((dur, fn))
        return fn
    return deco


def cone(d, x, y, s=1.0):
    d.polygon([(x - 34 * s, y), (x + 34 * s, y), (x, y - 90 * s)], fill=(255, 120, 30), outline=INK)
    d.polygon([(x - 20 * s, y - 38 * s), (x + 20 * s, y - 38 * s), (x + 13 * s, y - 56 * s), (x - 13 * s, y - 56 * s)], fill=WHITE)
    d.rectangle([x - 44 * s, y - 6 * s, x + 44 * s, y + 4 * s], fill=(230, 100, 25), outline=INK)


def boot(d, x, y, s=1.0, flip=False):
    m = -1 if flip else 1
    P = lambda px, py: (x + m * px * s, y + py * s)
    d.polygon([P(-70, 0), P(110, 0), P(120, -25), P(60, -40), P(-10, -60), P(-60, -95), P(-80, -60)], fill=(25, 25, 35), outline=(200, 200, 210))
    d.line([P(-40, -20), P(40, -45)], fill=WHITE, width=int(8 * s))
    for sx in (-50, -10, 40, 85):
        d.rectangle([P(sx, 0)[0] - 6 * s, y, P(sx, 0)[0] + 6 * s, y + 14 * s], fill=(200, 200, 210))


@scene(3.6)
def title(t, dur):
    img = place("dirt_pitch")
    img = fade(img, 0.45)
    d = ImageDraw.Draw(img)
    k = ease(t / 0.9)
    text(d, (W / 2, 760 - 80 * (1 - k)), "حلم المهاجم", font(900, 150), (255, 214, 60), stroke=9)
    text(d, (W / 2, 930), "الحلقة 3: التدريب", font(900, 80), WHITE, stroke=5)
    text(d, (W / 2, 1050), "مسلسل أنمي كروي", font(700, 50), (230, 230, 240), stroke=3)
    return fade(img, max(0, (t - dur + 0.3) / 0.3))


@scene(4.4)
def sunrise_run(t, dur):
    img = place("dirt_pitch")
    d = ImageDraw.Draw(img)
    x = lerp(-140, 900, t / dur)
    person(img, "sami", x, 1740, 1.1, "run", t * 1.8)
    for fx in (-30, 30):  # sand bags on the ankles
        d.rounded_rectangle([x + fx - 22, 1690, x + fx + 22, 1718], 8, fill=(200, 170, 110), outline=INK, width=3)
    person(img, "coach", 900, 1760, 1.0, "point", flip=True)
    narration(img, "كل يوم قبل الفجر.. ركض مع أكياس الرمل", ease((t - 0.2) / 0.5), y=420)
    if t > 2.0:
        bubble(img, "ارفع ركبتيك!", 700, 820, ease((t - 2.0) / 0.3), tail=(880, 1260), size=62, shout=True)
    return img


@scene(4.6)
def cones(t, dur):
    img = place("dirt_pitch")
    d = ImageDraw.Draw(img)
    pts = [(180, 1800), (380, 1660), (580, 1800), (780, 1660), (960, 1800)]
    for cx, cy in pts:
        cone(d, cx, cy + 40, 0.9)
    q = min(1.0, t / 3.6) * (len(pts) - 1)
    i = min(int(q), len(pts) - 2)
    f = ease(q - i)
    sx = lerp(pts[i][0], pts[i + 1][0], f)
    sy = lerp(pts[i][1], pts[i + 1][1], f) - 40 + (100 if i % 2 == 0 else -100) * math.sin(f * math.pi) * 0
    person(img, "sami", sx, sy + 20, 0.9, "run", t * 2.2)
    ball(ImageDraw.Draw(img), sx + 70, sy + 10, 28, t * 14, plastic=True)
    bubble(img, "أسرع! ولا تدع الكرة تبتعد عن قدمك!", W / 2, 520, ease((t - 0.3) / 0.4), size=56, maxw=820)
    return img


@scene(4.6)
def juggling(t, dur):
    img = place("dirt_pitch")
    d = ImageDraw.Draw(img)
    person(img, "sami", 480, 1760, 1.2, "kick", 0.5 + 0.5 * math.sin(t * 9))
    by = 1520 - abs(math.sin(t * 4.5)) * 260
    ball(d, 640, by, 36, t * 12, plastic=True)
    n = min(50, int(1 + 49 * ease(t / 3.4)))
    narration(img, "العدّاد", 1.0, y=430, size=52)
    text(d, (W / 2, 640), str(n), font(900, 210), (255, 214, 60), stroke=10)
    if t > 3.5:
        bubble(img, "خمسون!! لم تسقط!", 560, 960, ease((t - 3.5) / 0.3), size=70, shout=True)
    return img


@scene(5.0)
def scar(t, dur):
    img = drama_bg((70, 80, 120), (30, 30, 60), int(t * 8), (150, 160, 210))
    face(img, "coach", W / 2, 1100, lerp(0.92, 1.0, t / dur), "sad", blink=1.0 if 2.6 < t < 2.72 else 0.0)
    bubble(img, "هذه الندبة في ركبتي أنهت مسيرتي وأنا في العشرين", W / 2, 400, ease((t - 0.2) / 0.4), tail=(540, 640), size=50, maxw=860)
    if t > 2.5:
        narration(img, "لا تكرر خطئي: درّب عقلك قبل قدمك", ease((t - 2.5) / 0.3), y=1660, size=58)
    return img


@scene(5.0)
def almost_caught(t, dur):
    img = place("home")
    x = lerp(-100, 330, ease(t / 1.2))
    person(img, "sami", x, 1700, 1.1, "stand" if t > 1.2 else "run", t * 1.5)
    person(img, "father", 800, 1700, 1.15, "point" if t > 0.8 else "stand", flip=True)
    narration(img, "المساء.. سامي يعود متأخراً بعد التدريب السري", ease(t / 0.4), y=380, size=50)
    if t > 0.8:
        bubble(img, "أين كنت يا سامي؟!", 640, 700, ease((t - 0.8) / 0.3), tail=(800, 1120), size=64, shout=True)
    if t > 2.6:
        bubble(img, "ك.. كنت أدرس عند صديقي!", 330, 1000, ease((t - 2.6) / 0.3), tail=(330, 1130), size=52, maxw=600)
    return img


@scene(4.2)
def boots_found(t, dur):
    img = drama_bg((200, 60, 60), (70, 15, 25), int(t * 10), (255, 170, 160))
    face(img, "father", W / 2, 700, lerp(0.6, 0.66, t / dur), "surprised")
    d = ImageDraw.Draw(img)
    d.rounded_rectangle([120, 1120, 960, 1280], 20, fill=(110, 70, 45), outline=INK, width=6)  # bed edge
    d.rectangle([120, 1280, 960, 1520], fill=(45, 28, 32))  # dark under the bed
    k = ease(t / 0.8)
    boot(d, lerp(280, 400, k), 1480, 1.3)
    boot(d, lerp(800, 680, k), 1480, 1.3, flip=True)
    narration(img, "في الصباح.. الأب يجد حذاء كرة القدم مخبّأً تحت السرير!", ease((t - 0.6) / 0.4), y=1680, size=48)
    return img


@scene(4.6)
def to_be_continued(t, dur):
    img = drama_bg((255, 170, 60), (220, 60, 50), 4, (255, 230, 180))
    face(img, "sami", W / 2, 1180, 0.8, "surprised")
    d = ImageDraw.Draw(img)
    text(d, (W / 2, 400), "يتبع...", font(900, 150), WHITE, stroke=10, stroke_fill=(150, 20, 30))
    k = ease((t - 0.5) / 0.5)
    if k > 0:
        narration(img, "هل انكشف السر؟", k, y=600, size=56)
        narration(img, "الحلقة القادمة: السر", ease((t - 1.3) / 0.5), y=740, size=52)
        narration(img, "ماذا سيفعل الأب؟ اكتبوا توقعاتكم", ease((t - 1.9) / 0.5), y=1690, size=50)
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
