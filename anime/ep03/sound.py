"""Soundtrack for الحلقة 3 (36.0 s). Scene starts: title 0, sunrise run 3.6, cones 8.0, juggling 12.6,
scar 17.2, almost caught 22.2, boots found 27.2, to-be-continued 31.4."""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "tools", "anime"))
from sound_lib import THEME, Track

tr = Track(36.0, seed=33)

# title
tr.chord(0, [57, 64, 69], 3.8, "pad", 0.05)
tr.melody(0.3, THEME[:8], 0.38, "piano", 0.12)

# sunrise run: training groove, birds, footsteps
tr.ambience(3.6, 4.4, 0.03)
tr.beat(3.6, 8.0, bpm=118, gain=0.6)
for bar, root in enumerate([57, 62, 64, 57]):
    tr.melody(3.6 + bar * 1.1, [root, root + 7, root + 12, root + 7], 0.27, "pluck", 0.08)
for b in (4.0, 6.2):
    tr.bird(b)

# cones: faster groove, quick ball taps
tr.ambience(8.0, 4.6, 0.03)
tr.beat(8.0, 12.6, bpm=132, gain=0.65)
for k in (8.4, 8.9, 9.4, 9.9, 10.4, 10.9, 11.4):
    tr.ball_kick(k, 0.22, plastic=True)
tr.melody(8.2, [69, 72, 74, 76, 79, 76, 74, 72] * 2, 0.26, "pluck", 0.07)

# juggling: a tap on every bounce, rising notes, cheer sting at 50
tr.ambience(12.6, 4.6, 0.03)
for i in range(11):
    tr.ball_kick(12.6 + i * 0.35 * 0.2 + i * 0.28, 0.2, plastic=True)
    tr.tone(12.6 + i * 0.32, 60 + i, 0.2, "pluck", 0.07)
tr.sting(16.1, [60, 64, 67, 72], 0.09)
tr.sparkle(16.2)

# scar: sad low pad, slow piano
tr.chord(17.2, [45, 52, 57], 5.0, "pad", 0.08)
tr.melody(17.5, [69, None, 67, 65, None, 64, None, None, 65, 64, 62, None], 0.38, "piano", 0.11)
tr.sting(19.7, [45, 48, 52], 0.06)

# almost caught: sneaky plucks, then tension stings
tr.melody(22.2, [57, None, 60, None, 57, None, 60, None], 0.15, "pluck", 0.10)
tr.sting(23.0, [45, 51], 0.09)
tr.heartbeat(23.2, 27.0, 0.55, 0.5)
tr.chord(23.2, [33, 39, 45], 3.8, "pad", 0.07)

# boots found: shock hit
tr.sting(27.3, [40, 46, 52], 0.12)
tr.whoosh(27.2, 0.5, 0.4)
tr.chord(27.4, [28, 35, 40], 4.0, "pad", 0.08)
tr.heartbeat(28.2, 31.2, 0.5, 0.55)

# to be continued
for i, m in enumerate([45, 44, 43]):
    tr.sting(31.4 + i * 0.35, [m, m + 7], 0.07)
tr.beat(32.5, 36.0, bpm=128, gain=0.8)
tr.melody(32.5, THEME[8:] + THEME[:4], 0.28, "lead", 0.05)
tr.chord(32.5, [57, 64, 69], 3.5, "pad", 0.04)

tr.save(sys.argv[1])
