"""Sound design for the opening (numpy only): ambience, taiko, riser, impacts, whooshes, guqin plucks, gong, strategic silence.
Cue times come from out/cues.json (written by render.py). -> out/sfx_open.wav (stereo 44.1k)"""
import json, wave
import numpy as np
SR = 44100; C = json.load(open("out/cues.json")); TOT = C["total"]; n = int(TOT * SR); t = np.arange(n) / SR
L = np.zeros(n); R = np.zeros(n); rg = np.random.default_rng(1)
def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= n: return
    sig = sig[: n - i]; L[i:i + len(sig)] += sig * g * (1 - max(0, pan)); R[i:i + len(sig)] += sig * g * (1 + min(0, pan))
def lp(x, a):  # one-pole low-pass, a in (0,1): smaller = darker
    y = np.zeros_like(x); acc = 0.0
    for i in range(len(x)): acc += a * (x[i] - acc); y[i] = acc
    return y
def taiko(g=1.0, f0=55, dec=3.0, dur=1.8):
    d = np.arange(int(dur * SR)) / SR; f = f0 + 90 * np.exp(-d * 18); b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-d * dec)
    return (b + lp(rg.standard_normal(len(d)), .2) * np.exp(-d * 30) * .6) * g
def boom(g=1.0):
    d = np.arange(int(3.5 * SR)) / SR; f = 38 + 60 * np.exp(-d * 6); b = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-d * 1.2)
    crash = lp(rg.standard_normal(len(d)), .5) * np.exp(-d * 2.2) * .5; return (b + crash) * g
def whoosh(dur=1.0, g=.5):
    m = int(dur * SR); x = rg.standard_normal(m); env = np.sin(np.linspace(0, np.pi, m)) ** 2; a = np.linspace(.02, .35, m) * np.sin(np.linspace(0, np.pi, m)) + .02
    y = np.zeros(m); acc = 0.0
    for i in range(m): acc += a[i] * (x[i] - acc); y[i] = acc
    return y * env * g * 3
def pluck(f, dur=4.0, g=.5):
    N = int(SR / f); buf = rg.uniform(-1, 1, N); out = np.zeros(int(dur * SR))
    for i in range(len(out)): j = i % N; out[i] = buf[j]; buf[j] = .5 * (buf[j] + buf[(j + 1) % N]) * .9988
    return out * np.exp(-np.arange(len(out)) / SR * .9) * g
def gong(g=.6, f=110, dur=6.0):
    d = np.arange(int(dur * SR)) / SR; s = sum(np.sin(2 * np.pi * f * r * d + r) * a * np.exp(-d * (0.6 + r * .25)) for r, a in [(1, 1), (1.47, .6), (2.09, .45), (2.76, .3), (3.41, .2)])
    return s * (1 - np.exp(-d * 40)) * g
# --- ambience: wind + river (valley), low drone across, ducked in the silence beat
wind = lp(rg.standard_normal(n), .03) * (0.5 + .5 * np.sin(2 * np.pi * .13 * t) ** 2)
amb_env = np.interp(t, [0, 1, C["tGiant"] - .3, C["tGiant"], TOT], [0, 1, 1, .15, .15])
L += wind * amb_env * 2.2; R += np.roll(wind, 900) * amb_env * 2.2
drone = sum(np.sin(2 * np.pi * f * t + i) * a for i, (f, a) in enumerate([(55, .5), (82.4, .3), (110, .18), (164.8, .06)])) * (.6 + .4 * np.sin(2 * np.pi * .05 * t) ** 2)
hush0, hush1 = C["tBefore"], C["tSun"] - .2
de = np.interp(t, [0, 2, C["tGiant"], C["tGiant"] + .2, hush0 - .3, hush0 + .4, hush1, hush1 + .6, C["tArt"], C["tArt"] + .3, TOT - 2.5, TOT],
                  [0, .5, .5, .9, .8, 0, 0, .5, .5, 1.0, 1.0, 0])
L += drone * de * .35; R += drone * de * .35
# --- heartbeat drums under the opening, then the hit on "giant"
for at in [.9, 2.4, 3.9]: add(taiko(.45, 50, 4), at)
add(taiko(1.0, 48, 2), C["tGiant"] - .05); add(boom(.6), C["tGiant"] - .05)
# --- map: thuds on fewer / less / less, riser into the capital, impact on the gate
for k in ["tFewer", "tLess1", "tLess2"]: add(taiko(.55, 70, 6, 1.0), C[k] - .03)
r0, r1 = C["tFought"] - .4, C["tCapital"] + .4; m = int((r1 - r0) * SR); rr = np.linspace(0, 1, m)
riser = lp(rg.standard_normal(m), .08) * rr ** 2 * 2.5 + np.sin(2 * np.pi * np.cumsum(120 + 500 * rr ** 2) / SR) * rr ** 3 * .25
add(riser, r0, .8)
add(boom(1.1), C["tCapital"] + .38); add(taiko(1.0, 45, 2.2), C["tCapital"] + .38)
# --- whooshes on the ink transitions
for at, d in [(C["tPaper"] - .55, .9), (C["tGeneral"], 1.1), (C["tThirteen"] - .3, 1.0), (C["tThis"] - .3, .8)]: add(whoosh(d, .35), at - .15)
# --- tent: lamp crackle (soft clicks), then silence on "before the first arrow"
for at in np.sort(rg.uniform(C["tGeneral"] + .5, hush0, 14)): add(lp(rg.standard_normal(400), .6) * np.exp(-np.arange(400) / 60) * .25, at, 1, rg.uniform(-.5, .5))
# --- guqin motif (D minor pentatonic) on the name, chapters; taiko + gong on the title; resolve at the end
D, F, G, A, C5, D5 = 146.83, 174.61, 196.0, 220.0, 261.63, 293.66
add(pluck(D, 4, .5), C["tSun"] - .05, 1, -.2); add(pluck(A, 4, .35), C["tSun"] + .35, 1, .2)
for i, f in enumerate([D, F, G, A]): add(pluck(f, 3, .3), C["tThirteen"] + i * .18, 1, (-1) ** i * .3)
for k, f in [("tGenerals", A), ("tRulers", G), ("tBusiness", C5), ("tAthletes", D5)]: add(pluck(f, 3, .28), C[k], 1, .25)
add(taiko(1.1, 42, 1.6, 2.5), C["tArt"] - .05); add(gong(.55), C["tArt"] - .02); add(boom(.5), C["tArt"] - .05)
add(pluck(D, 5, .45), C["tNever"] - .1, 1, -.15); add(pluck(A, 5, .3), C["tNever"] + .5, 1, .15); add(pluck(D5, 5, .25), C["tNever"] + 1.1, 1, 0)
pk = max(abs(L).max(), abs(R).max()); st = (np.stack([L, R], 1) / pk * .9 * 32767).astype(np.int16)
with wave.open("out/sfx_open.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("ok", TOT)
