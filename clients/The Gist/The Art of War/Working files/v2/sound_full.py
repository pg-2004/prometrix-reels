"""Full-film sound: opening design (sound.py, first T0 s) + body design from out/cues.json. -> out/sfx_full.wav"""
import json, wave, importlib.util, sys
import numpy as np
SR = 44100; C = json.load(open("out/cues.json")); TOT = C["total"]; n = int(TOT * SR); t = np.arange(n) / SR
spec = importlib.util.spec_from_file_location("snd", "sound.py")
src = open("sound.py", encoding="utf-8").read().split("# --- ambience")[0]   # helpers only
ns = {}; exec(src.replace('C = json.load(open("out/cues.json")); TOT = C["total"]', 'C = json.load(open("out/cues_open.json")); TOT = C["total"]'), ns)
taiko, boom, whoosh, pluck, gong, lp = ns["taiko"], ns["boom"], ns["whoosh"], ns["pluck"], ns["gong"], ns["lp"]; rg = np.random.default_rng(7)
L = np.zeros(n); R = np.zeros(n)
def add(sig, at, g=1.0, pan=0.0):
    i = int(at * SR)
    if i >= n or i < 0: return
    sig = sig[: n - i]; L[i:i + len(sig)] += sig * g * (1 - max(0, pan)); R[i:i + len(sig)] += sig * g * (1 + min(0, pan))
# 1) opening: reuse the approved opening design
with wave.open("out/sfx_open.wav") as w: op = np.frombuffer(w.readframes(w.getnframes()), np.int16).reshape(-1, 2) / 32767 / .9
T0 = C["T0"]; m = min(len(op), int((T0 + .8) * SR)); fade = np.ones(m); k = int(.8 * SR); fade[-k:] = np.linspace(1, 0, k)
L[:m] += op[:m, 0] * fade * .55; R[:m] += op[:m, 1] * fade * .55
# 2) body drone: one key per act (D, F, G, A, D), slow swells, gone on the end card fade
acts = [a[0] for a in C["acts"]]; keys = [73.42, 87.31, 98.0, 110.0, 73.42, 73.42]
f0 = np.full(n, keys[0]);
for i, a in enumerate(acts): f0[int(a * SR):] = keys[min(i, len(keys) - 1)]
ph = 2 * np.pi * np.cumsum(f0) / SR
drone = (np.sin(ph) * .5 + np.sin(ph * 1.5) * .25 + np.sin(ph * 2) * .15 + np.sin(ph * 3) * .05) * (.6 + .4 * np.sin(2 * np.pi * .045 * t) ** 2)
env = np.interp(t, [0, T0 - .5, T0 + 1, TOT - 3, TOT], [0, 0, .8, .8, 0]); L += drone * env * .32; R += drone * env * .32
air = lp(rg.standard_normal(n), .02) * env * 1.2; L += air; R += np.roll(air, 1200)
# 3) act cards: big taiko + gong + pluck
for a, b in C["acts"]: add(taiko(1.0, 44, 1.8, 2.5), a + .3); add(gong(.45, 98), a + .35); add(pluck(146.83, 4, .4), a + .9, 1, -.2)
# 4) every shot change: whoosh (ink) or hit (cut)
for k, a, tr in C["shots"]:
    if a < T0: continue
    if tr == "cut": add(taiko(.9, 60, 4, 1.4), a - .02); add(boom(.25), a - .02)
    else: add(whoosh(.9, .3), a - .2)
# 5) scene colour
sc = C["scn"]
def amb(kind, a, b, g):
    m = int((b - a) * SR); x = rg.standard_normal(m); e = np.ones(m); r = min(m // 3, int(1.0 * SR)); e[:r] = np.linspace(0, 1, r); e[-r:] = np.linspace(1, 0, r)
    if kind == "fire": y = lp(x, .25) * .5 + (rg.random(m) > .9985) * rg.standard_normal(m) * 2.5
    elif kind == "wind": y = lp(x, .015) * 3 * (0.6 + .4 * np.sin(2 * np.pi * .3 * np.arange(m) / SR))
    elif kind == "water": y = lp(x, .08) * 1.2
    else: y = lp(x, .03)
    add(y * e, a, g)
amb("wind", *sc["S13"], .5); amb("fire", sc["S13"][0] + 7, sc["S13"][0] + 11, .5); amb("water", *sc["S12"], .45); amb("fire", *sc["S18"], .45); amb("fire", *sc["S16"], .25)
# drum pulse driving S17 (speed) and S08 ladder
for x in np.arange(sc["S17"][0], sc["S17"][1] - 4, .42): add(taiko(.35, 70, 7, .6), x, 1, .3 * np.sin(x))
for x in np.arange(sc["S08"][0] + 12, sc["S08"][0] + 22, 1.2): add(taiko(.4, 58, 5, 1.0), x)
# guqin colour in S11 (five notes), S20 (reverent), S21 resolution
for i, f in enumerate([146.83, 174.61, 196.0, 220.0, 261.63]): add(pluck(f, 3, .35), sc["S11"][0] + 8 + i * .45, 1, (-1) ** i * .3)
for i, f in enumerate([220.0, 196.0, 146.83]): add(pluck(f, 4, .3), sc["S20"][0] + .3 + i * 1.4)
for i, f in enumerate([146.83, 220.0, 293.66, 261.63, 293.66]): add(pluck(f, 5, .32), sc["S21"][1] - 6 + i * 1.1, 1, (-1) ** i * .2)
add(gong(.5, 73.42, 8), C["tEC"] + .2); add(taiko(1.0, 42, 1.5, 2.5), C["tEC"] + .2)
pk = max(abs(L).max(), abs(R).max()); st = (np.stack([L, R], 1) / pk * .9 * 32767).astype(np.int16)
with wave.open("out/sfx_full.wav", "wb") as w: w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(st.tobytes())
print("ok", TOT)
