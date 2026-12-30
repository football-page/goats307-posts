"""Soundtrack for الحلقة 2 (34.6 s). Scene starts: title 0, dawn run 3.6, miss 7.8, old man laughs 12.6,
perfect shot 17.0, condition 21.8, promise 26.6, to-be-continued 30.0."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "anime"))
from sound_lib import THEME, Track

tr = Track(34.6, seed=22)

# title: theme on piano over a pad
tr.chord(0, [57, 64, 69], 3.8, "pad", 0.05)
tr.melody(0.3, THEME[:8], 0.38, "piano", 0.12)

# dawn run: birds, soft morning groove, running ball taps
tr.ambience(3.6, 4.2, 0.03)
tr.beat(3.6, 7.8, bpm=100, gain=0.5)
for bar, root in enumerate([60, 65, 67, 60]):
    tr.melody(3.6 + bar * 1.05, [root, root + 4, root + 7, root + 12], 0.26, "pluck", 0.07)
for k in (4.3, 5.0, 5.7, 6.4, 7.1):
    tr.ball_kick(k, 0.25, plastic=True)
for b in (3.9, 5.2, 6.8):
    tr.bird(b)

# miss: kick, whoosh over the bar, sad trombone notes, frustrated shout
tr.ambience(7.8, 4.8, 0.03)
tr.ball_kick(8.0, 0.8, plastic=True)
tr.whoosh(8.1, 0.9, 0.5, pan=0.5)
tr.tone(9.3, 50, 0.4, "sine", 0.22)
tr.tone(9.7, 49, 0.4, "sine", 0.22)
tr.tone(10.1, 48, 0.8, "sine", 0.22)
tr.sting(10.8, [45, 48, 52], 0.07)
tr.bird(11.6)

# old man laughs: playful plucks, then a curious motif
tr.ambience(12.6, 4.4, 0.03)
tr.melody(12.8, [72, 76, 72, 76, 79, None, 76, 72], 0.16, "pluck", 0.09)
tr.chord(14.2, [57, 60, 64], 2.8, "pad", 0.05)
tr.melody(14.3, [69, 71, 72, None, 74, 72, 71, None], 0.32, "piano", 0.10)

# perfect shot: heartbeat build, kick, long whoosh, net swish + hero sting, sparkle
tr.heartbeat(17.0, 17.6, 0.5, 0.5)
tr.ball_kick(17.6, 0.9, plastic=True)
tr.whoosh(17.7, 1.0, 0.6, pan=0.4)
tr.whoosh(18.75, 0.4, 0.4, pan=0.6)
tr.sting(18.9, [57, 64, 69, 72], 0.09)
tr.sparkle(19.0)
tr.beat(19.0, 21.8, bpm=128, gain=0.6)
tr.chord(19.0, [57, 64, 69], 2.8, "pad", 0.05)

# condition: serious low drone, stings on each line
tr.chord(21.8, [33, 40, 45], 4.8, "pad", 0.08)
tr.sting(22.0, [45, 52], 0.06)
tr.heartbeat(23.0, 24.2, 0.7, 0.45)
tr.sting(24.2, [45, 48, 52, 57], 0.09)
tr.melody(24.4, [69, None, 72, 71, 69, None], 0.35, "piano", 0.10)

# promise: rising hero chord + sparkle on the eye glint
tr.chord(26.6, [60, 64, 67, 72], 3.4, "pad", 0.05)
tr.melody(26.7, [72, 76, 79, 84, 79, 84, 88, None], 0.4, "sine", 0.06)
tr.sparkle(27.5)
tr.beat(26.8, 30.0, bpm=128, gain=0.6)

# to be continued: dun-dun-dun, then the theme with drums
for i, m in enumerate([45, 44, 43]):
    tr.sting(30.0 + i * 0.35, [m, m + 7], 0.07)
tr.beat(31.1, 34.6, bpm=128, gain=0.8)
tr.melody(31.1, THEME[8:] + THEME[:4], 0.28, "lead", 0.05)
tr.chord(31.1, [57, 64, 69], 3.5, "pad", 0.04)

tr.save(sys.argv[1])
