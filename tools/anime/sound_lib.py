"""Tiny synth + SFX kit for «حلم المهاجم» episodes. All sounds are generated (no samples, no copyrighted music)."""
import wave

import numpy as np

SR = 44100


class Track:
    def __init__(self, seconds, seed=1):
        self.T = seconds
        self.N = int(SR * seconds)
        self.t = np.arange(self.N) / SR
        self.mix = np.zeros((self.N, 2))
        self.rng = np.random.default_rng(seed)

    # ---- helpers
    def _seg(self, start, dur):
        i0 = max(0, int(start * SR))
        i1 = min(self.N, int((start + dur) * SR))
        return i0, i1

    def put(self, start, sig, gain=1.0, pan=0.0):
        i0 = int(start * SR)
        if i0 >= self.N or len(sig) == 0:
            return
        sig = sig[: self.N - i0]
        self.mix[i0:i0 + len(sig), 0] += sig * gain * (1 - max(0, pan))
        self.mix[i0:i0 + len(sig), 1] += sig * gain * (1 + min(0, pan))

    @staticmethod
    def adsr(n, a=0.01, r=0.3):
        x = np.arange(n) / SR
        return np.minimum(1, x / max(a, 1e-4)) * np.exp(-x / max(r, 1e-3))

    @staticmethod
    def mtof(m):
        return 440 * 2 ** ((m - 69) / 12)

    def noise(self, dur, smooth=1):
        n = self.rng.standard_normal(int(dur * SR))
        if smooth > 1:
            n = np.convolve(n, np.ones(smooth) / smooth, mode="same") * np.sqrt(smooth)
        return n

    # ---- instruments
    def tone(self, start, m, dur, kind="pluck", gain=0.1, pan=0.0):
        n = int(dur * SR)
        x = np.arange(n) / SR
        f = self.mtof(m)
        if kind == "pluck":
            s = (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(4 * np.pi * f * x)) * self.adsr(n, 0.003, dur * 0.35)
        elif kind == "piano":
            s = (np.sin(2 * np.pi * f * x) + 0.3 * np.sin(4 * np.pi * f * x) + 0.1 * np.sin(6 * np.pi * f * x)) * self.adsr(n, 0.004, dur * 0.5)
        elif kind == "pad":
            s = (np.sin(2 * np.pi * f * x) + 0.5 * np.sin(2 * np.pi * f * 1.005 * x)) * np.minimum(1, x / 0.4) * np.minimum(1, (dur - x) / 0.4)
        elif kind == "lead":
            s = np.sign(np.sin(2 * np.pi * f * x)) * 0.6 * self.adsr(n, 0.01, dur * 0.8)
        elif kind == "brass":
            s = (2 * ((f * x) % 1) - 1) * np.minimum(1, x / 0.03) * np.minimum(1, (dur - x) / 0.1)
        else:
            s = np.sin(2 * np.pi * f * x) * self.adsr(n, 0.01, dur)
        self.put(start, s, gain, pan)

    def chord(self, start, ms, dur, kind="pad", gain=0.05):
        for m in ms:
            self.tone(start, m, dur, kind, gain)

    def melody(self, start, notes, step, kind="pluck", gain=0.1, pan=0.0):
        for i, m in enumerate(notes):
            if m is not None:
                self.tone(start + i * step, m, step * 1.6, kind, gain, pan)

    def kickdrum(self, start, gain=0.6):
        n = int(0.35 * SR)
        x = np.arange(n) / SR
        f = 50 + 110 * np.exp(-x * 30)
        self.put(start, np.sin(2 * np.pi * np.cumsum(f) / SR) * self.adsr(n, 0.001, 0.12), gain)

    def snare(self, start, gain=0.25):
        s = self.noise(0.2, 3) * self.adsr(int(0.2 * SR), 0.001, 0.05)
        self.put(start, s, gain)

    def hat(self, start, gain=0.06):
        s = self.noise(0.05) * self.adsr(int(0.05 * SR), 0.0005, 0.012)
        self.put(start, s, gain)

    def beat(self, start, end, bpm=110, gain=1.0, half=False):
        b = 60 / bpm
        i = 0
        tt = start
        while tt < end - 0.05:
            if i % 2 == 0:
                self.kickdrum(tt, 0.45 * gain)
            elif not half:
                self.snare(tt, 0.2 * gain)
            self.hat(tt + b / 2, 0.05 * gain)
            tt += b
            i += 1

    # ---- sound effects
    def ball_kick(self, start, gain=0.7, plastic=False):
        n = int(0.15 * SR)
        x = np.arange(n) / SR
        f = 300 if plastic else 120
        s = np.sin(2 * np.pi * f * x) * self.adsr(n, 0.0005, 0.03) + self.noise(0.15, 2) * self.adsr(n, 0.0005, 0.01) * 0.5
        self.put(start, s, gain)

    def whoosh(self, start, dur=0.6, gain=0.5, pan=0.0):
        n = int(dur * SR)
        x = np.arange(n) / SR
        e = np.sin(np.pi * x / dur) ** 2
        s = self.noise(dur, 5) - self.noise(dur, 40)
        self.put(start, s * e, gain, pan)

    def glass(self, start, gain=0.5):
        dur = 1.2
        n = int(dur * SR)
        s = self.noise(dur) * self.adsr(n, 0.001, 0.08)
        for _ in range(25):
            t0 = self.rng.uniform(0, 0.8)
            f = self.rng.uniform(2500, 6000)
            m = int(0.15 * SR)
            i0 = int(t0 * SR)
            x = np.arange(m) / SR
            s[i0:i0 + m] += np.sin(2 * np.pi * f * x)[: n - i0] * self.adsr(m, 0.0005, 0.03)[: n - i0] * 0.5
        self.put(start, s, gain)

    def sting(self, start, ms, gain=0.12):
        """dramatic orchestral-ish hit"""
        self.kickdrum(start, 0.7)
        self.put(start, self.noise(1.0, 30) * self.adsr(int(SR), 0.002, 0.25), 0.4)
        for m in ms:
            self.tone(start, m, 1.2, "brass", gain)

    def sparkle(self, start, gain=0.08):
        for i, m in enumerate([84, 88, 91, 96]):
            self.tone(start + i * 0.06, m, 0.5, "sine", gain)

    def rain(self, start, dur, gain=0.12):
        s = self.noise(dur, 2) - self.noise(dur, 25)
        e = np.minimum(1, np.arange(len(s)) / SR / 0.5) * np.minimum(1, (dur - np.arange(len(s)) / SR) / 0.5)
        self.put(start, s * e, gain)

    def ambience(self, start, dur, gain=0.05, smooth=40):
        s = self.noise(dur, smooth)
        e = np.minimum(1, np.arange(len(s)) / SR / 0.4) * np.minimum(1, (dur - np.arange(len(s)) / SR) / 0.4)
        self.put(start, s * e, gain)

    def bird(self, start, gain=0.05):
        n = int(0.25 * SR)
        x = np.arange(n) / SR
        f = 3000 + 1500 * np.sin(x * 60)
        self.put(start, np.sin(2 * np.pi * np.cumsum(f) / SR) * self.adsr(n, 0.01, 0.06), gain, 0.5)

    def heartbeat(self, start, end, period=0.7, gain=0.6):
        tt = start
        while tt < end:
            for off, v in ((0, 1.0), (0.17, 0.7)):
                n = int(0.2 * SR)
                x = np.arange(n) / SR
                self.put(tt + off, np.sin(2 * np.pi * 55 * x) * self.adsr(n, 0.003, 0.06) * v, gain)
            tt += period

    # ---- output
    def save(self, path):
        m = self.mix * np.clip((self.T - self.t) / 0.6, 0, 1)[:, None]
        m = np.tanh(m * 1.3)
        m /= np.max(np.abs(m)) + 1e-9
        pcm = (m * 0.9 * 32767).astype("<i2")
        with wave.open(path, "wb") as w:
            w.setnchannels(2)
            w.setsampwidth(2)
            w.setframerate(SR)
            w.writeframes(pcm.tobytes())
        print("saved", path)


# the series' own theme (original): A minor, hopeful
THEME = [69, 72, 76, 74, 72, 71, 72, 74, 76, None, 79, 76, 74, None, 72, None]
