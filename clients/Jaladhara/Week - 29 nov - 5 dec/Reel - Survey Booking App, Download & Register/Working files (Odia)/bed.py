"""Sound bed for the Jaladhaara Survey Booking reel (English version), cue for cue from timeline.py (synthesized, no licences). -> out/bed.wav"""
import wave
from pathlib import Path
import numpy as np
from timeline import DATA, END, START
SR = 48000; N = int(SR * END); OUT = Path(__file__).parent / "out"
rng = np.random.default_rng(5)
L = np.zeros(N); R = np.zeros(N)
def t_(sec): return np.arange(int(sec * SR)) / SR
def add(sig, at, gain=1.0, pan=0.0):
    i = int(at * SR); n = min(len(sig), N - i)
    if n <= 0 or i < 0: return
    L[i:i + n] += sig[:n] * gain * (1 - max(0, pan)); R[i:i + n] += sig[:n] * gain * (1 + min(0, pan))
def onepole(x, fc):
    fc = np.broadcast_to(np.asarray(fc, float), x.shape); a = 1 - np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    for k in range(len(x)): acc += a[k] * (x[k] - acc); y[k] = acc
    return y
def noise(sec): return rng.standard_normal(int(sec * SR))
def env(t, a, d): return (1 - np.exp(-t / max(a, 1e-4))) * np.exp(-t / d)

# pad: Cmaj9, Am9, Fmaj7, G6 — two rounds over the reel, soft saws, low-passed, overlapping windows
def saw(f, t, det):
    o = 0
    for c in (-det, 0, det): o = o + 2 * ((f * 2 ** (c / 1200) * t) % 1.0) - 1
    return o / 3
CH = [[130.81, 196.0, 246.94, 329.63, 293.66], [110.0, 164.81, 261.63, 329.63, 246.94],
      [87.31, 174.61, 220.0, 261.63, 329.63], [98.0, 196.0, 246.94, 293.66, 329.63]] * 2
tt = np.arange(N) / SR; seglen = END / len(CH); pad = np.zeros(N)
for ci, chord in enumerate(CH):
    w = np.clip(1 - np.abs((tt - (ci + .5) * seglen) / (seglen * .78)), 0, 1) ** 1.2
    idx = np.where(w > 0)[0]
    if not len(idx): continue
    ts = tt[idx]; sig = sum(saw(f, ts, 8) * .2 for f in chord); pad[idx] += sig * w[idx]
pad = onepole(onepole(pad, 1000), 1500)
pad *= np.interp(tt, [0, 2.5, 6, 46, 50, 54, END - 1, END], [0, .45, .5, .55, .7, .8, .75, 0])
d = int(.017 * SR); L += pad * .9; R[d:] += pad[:-d] * .9
# a soft pulse (felt more than heard) from the download step to the success, so the tutorial keeps moving
pulse_t = np.arange(DATA["STEP_ON"], START["notice"] - 0.1, 60 / 96)
for k, p in enumerate(pulse_t):
    t = t_(.22); add(np.sin(2 * np.pi * 55 * t) * env(t, .004, .09), p, .14 if k % 2 == 0 else .08)

def whoosh(sec=.6):
    t = t_(sec); y = onepole(noise(sec), np.interp(t, [0, sec * .6, sec], [400, 4200, 900])); return y * np.interp(t, [0, sec * .55, sec], [0, 1, 0]) ** 1.6
def swish(sec=.35):
    t = t_(sec); y = onepole(noise(sec), np.interp(t, [0, sec], [2500, 6000])); return y * np.interp(t, [0, sec * .4, sec], [0, 1, 0]) ** 2
def tap(sec=.12):
    t = t_(sec); return onepole(noise(sec), 3200) * env(t, .0005, .012) * .8 + np.sin(2 * np.pi * 190 * t) * env(t, .001, .03)
def tick(sec=.2):
    t = t_(sec); return np.sin(2 * np.pi * 1760 * t) * env(t, .002, .05) * .7
def chime(sec=2.4):
    t = t_(sec); return (np.sin(2 * np.pi * 1046.5 * t) + .6 * np.sin(2 * np.pi * 1568 * t) + .4 * np.sin(2 * np.pi * 2093 * t)) * env(t, .004, .6)
def success(sec=2.0):
    t = t_(sec); a = np.sin(2 * np.pi * 784 * t) * env(t, .003, .3); t2 = np.maximum(t - .12, 0)
    b = np.sin(2 * np.pi * 1046.5 * t2) * env(t2, .003, .5) * (t > .12); t3 = np.maximum(t - .24, 0)
    c = np.sin(2 * np.pi * 1568 * t3) * env(t3, .003, .7) * (t > .24); return (a + b + c) * .6
def impact(sec=1.8):
    t = t_(sec); return np.sin(2 * np.pi * np.cumsum(50 * np.exp(-t * 1.6) + 40) / SR) * env(t, .003, .5) + onepole(noise(sec), 2000) * env(t, .001, .07) * .5
def riser(sec=.9):
    t = t_(sec); return onepole(noise(sec), np.interp(t, [0, sec], [500, 6500])) * (t / sec) ** 2.4

H = DATA["HOOK"]
add(riser(.6), 0.0, .25); add(impact(), .3, .4); add(chime(), .35, .12)
add(whoosh(.7), H["q"] - .25, .18); add(whoosh(1.0), H["phone"] - .1, .3)
for e in DATA["EVENTS"]:
    if e["type"] in ("launch", "nav"): add(whoosh(.55), e["at"] - .1, .26 if e["type"] == "launch" else .2, pan=.2)
    elif e["type"] == "scroll": add(swish(.32 + .2 * min(1, e["dy"] / 1000)), e["at"], .16)
for n, x, y, t in DATA["TAPS"]: add(tap(), t, .55, pan=(x / 720 - .5) * .5)
for r in DATA["RINGS"]: add(tick(), r[5], .2)
add(success(), DATA["SUCCESS"] + .1, .35)
add(whoosh(.8), DATA["CTA"]["at"], .25); add(impact(1.4), DATA["CTA"]["at"] + .15, .25); add(chime(), DATA["CTA"]["at"] + .75, .12)
for dly, g in ((.043, .16), (.089, .1)):
    k = int(dly * SR); L[k:] += R[:-k] * g; R[k:] += L[:-k] * g
mix = np.stack([L, R], 1); mix *= .8 / (np.abs(mix).max() + 1e-9)
with wave.open(str(OUT / "bed.wav"), "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((mix * 32767).astype(np.int16).tobytes())
print("bed.wav", END, "s")
