"""Music bed for the sample (0-125 s): drone + taiko hits + plucked strings, silent in the 'perfect silence' beat. numpy only.
  python bed.py  -> out/bed_sample.wav (stereo 44.1k)"""
import json, wave
import numpy as np
SR = 44100; T = json.load(open("out/timing.json"))["lines"]; TOT = 125.15
def wt(k, w):
    for x in T[str(k)]["words"]:
        if x["w"].lower().strip('.,?"[]').startswith(w.lower()): return x["s"]
    return T[str(k)]["start"]
n = int(TOT * SR); t = np.arange(n) / SR; L = np.zeros(n); R = np.zeros(n)
def add(sig, at, pan=0.0, gain=1.0):
    i = int(at * SR); sig = sig[: max(0, n - i)]
    L[i:i + len(sig)] += sig * gain * (1 - max(0, pan)); R[i:i + len(sig)] += sig * gain * (1 + min(0, pan))
def drum(vol=1.0, low=48):
    d = np.arange(int(1.4 * SR)) / SR; f = low + 70 * np.exp(-d * 14)
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-d * 3.2)
    noise = np.random.default_rng(3).standard_normal(len(d)) * np.exp(-d * 40) * .25
    return (body + noise) * vol
def pluck(freq, dur=3.0, vol=.5):
    N = int(SR / freq); buf = np.random.default_rng(int(freq)).uniform(-1, 1, N); out = np.zeros(int(dur * SR))
    for i in range(len(out)): out[i] = buf[i % N]; buf[i % N] = .5 * (buf[i % N] + buf[(i + 1) % N]) * .9985
    out *= np.exp(-np.arange(len(out)) / SR * 1.1); return out * vol
# drone
dr = sum(np.sin(2 * np.pi * f * t + p) * a for f, a, p in [(73.42, .5, 0), (110.0, .32, 1), (146.83, .2, 2), (220.0, .08, 3)])
dr *= .55 + .45 * np.sin(2 * np.pi * .07 * t) ** 2
env = np.ones(n) * .5
def seg(a, b, v0, v1):
    i, j = int(a * SR), int(b * SR); env[i:j] = np.linspace(v0, v1, j - i)
env[: int(2 * SR)] = np.linspace(0, .5, int(2 * SR))
seg(57.5, 59.5, .5, 0); env[int(59.5 * SR):int(69.2 * SR)] = 0; seg(69.2, 71.5, 0, .35); seg(71.5, 79.6, .35, .35); seg(79.6, 80.6, .35, .5)
seg(122.5, 125.1, .5, 0)
L += dr * env * .22; R += dr * env * .22
# slow heartbeat drum under the hook
for tt in np.arange(1.0, 10.5, 1.9): add(drum(.45, 44), tt, 0, 1)
# drums in the story
for k, w in [(3, "drums"), (5, "drums")]:
    s = wt(k, w); add(drum(1.0), s, -.3); add(drum(.8, 52), wt(k, "beat"), .3)
for tt in [10.9, 79.9]: add(drum(.9), tt)
add(drum(1.0), wt(9, "war"), 0); add(drum(.7, 58), wt(10, "thirteen"), 0)
add(drum(.8, 52), 111.4, 0)
# plucks on scene changes (D minor pentatonic)
D, F, G, A, C = 146.83, 174.61, 196.0, 220.0, 261.63
for at, f in [(.6, D), (11.3, A), (31.2, G), (42.3, D), (70.0, F), (80.3, D), (88.4, A), (94.0, G), (112.0, D), (116.0, A), (120.0, F)]:
    add(pluck(f, 3.5, .5), at, .2 if f > 170 else -.2, 1)
pk = max(abs(L).max(), abs(R).max()); L /= pk; R /= pk
st = (np.stack([L, R], 1) * .9 * 32767).astype(np.int16)
with wave.open("out/bed_sample.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("bed ok", TOT)
