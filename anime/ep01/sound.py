"""Soundtrack for الحلقة 1 (33 s). Scene starts: title 0, alley 3.6, dream 8.2, crash 11.8,
father 15.2, sad 19.8, poster 23.6, to-be-continued 28.6."""
import sys

import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "anime"))
from sound_lib import THEME, Track

tr = Track(33.0, seed=11)

# title: theme on piano over a pad
tr.chord(0, [57, 64, 69], 3.8, "pad", 0.05)
tr.melody(0.3, THEME[:8], 0.38, "piano", 0.12)

# alley: light street groove, birds, plastic-ball kicks and wall hits
tr.ambience(3.6, 8.2, 0.03)
tr.beat(3.6, 8.2, bpm=110, gain=0.6)
for bar, root in enumerate([57, 53, 55, 57]):
    tr.melody(3.6 + bar * 1.09, [root, root + 7, root + 12, root + 7], 0.27, "pluck", 0.07)
for k in (4.2, 6.2):
    tr.ball_kick(k, 0.6, plastic=True)
    tr.ball_kick(k + 0.62, 0.35, plastic=True)  # hits the wall
    tr.ball_kick(k + 1.3, 0.25, plastic=True)  # bounce back
for b in (4.0, 5.3, 7.1):
    tr.bird(b)

# dream close-up: shimmering pad rising, sparkle on the eye glint
tr.chord(8.2, [60, 64, 67, 72], 3.7, "pad", 0.05)
tr.melody(8.3, [72, 76, 79, 84, 79, 84, 88, None], 0.4, "sine", 0.06)
tr.sparkle(10.0)

# window crash
tr.ambience(11.8, 3.4, 0.03)
tr.ball_kick(12.15, 0.8, plastic=True)
tr.whoosh(12.15, 0.6, 0.5, pan=0.4)
tr.glass(12.75, 0.6)
tr.tone(13.8, 45, 1.2, "sine", 0.25)  # "uh-oh" low notes
tr.tone(14.3, 44, 1.0, "sine", 0.25)

# angry father: low drone + hit on each line
tr.chord(15.2, [33, 40], 4.6, "pad", 0.09)
tr.sting(15.6, [45, 48, 51], 0.08)
tr.sting(17.8, [44, 47, 50], 0.06)

# sad night: rain + piano in A minor
tr.rain(19.8, 3.8, 0.10)
tr.melody(20.0, [76, 74, 72, 71, 69, None, 72, 71, 69], 0.4, "piano", 0.11)
tr.chord(19.8, [45, 52, 57], 3.8, "pad", 0.04)

# poster: mysterious build, heartbeat, hero sting at «هذه فرصتي!»
tr.chord(23.6, [57, 60, 63], 3.0, "pad", 0.05)
tr.heartbeat(23.8, 26.5, 0.6, 0.5)
tr.whoosh(26.2, 0.5, 0.4)
tr.sting(26.6, [57, 64, 69, 72], 0.08)
tr.beat(26.6, 28.6, bpm=128, gain=0.7)

# to be continued: dun-dun-dun, then the theme with drums
for i, m in enumerate([45, 44, 43]):
    tr.sting(28.6 + i * 0.35, [m, m + 7], 0.07)
tr.beat(29.7, 33.0, bpm=128, gain=0.8)
tr.melody(29.7, THEME[8:] + THEME[:4], 0.28, "lead", 0.05)
tr.chord(29.7, [57, 64, 69], 3.3, "pad", 0.04)

tr.save(sys.argv[1])
