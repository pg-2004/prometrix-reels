"""The opening's whole soundtrack, mixed sample-exact, one WAV per narrator.
  python mix.py nivaan|kanika   -> out/mix_<narr>.wav + out/plan_<narr>.json (the cut times tl.py uses)
Real recordings: the music (Pixabay, see sfx/SOURCES.txt). The cooker whistle: ElevenLabs sound effects (sfxgen.py), the voices (ElevenLabs v3).
Made here: the fan whirr, the switch click, the lamp ticks, the softbox thump, the REC beep, the creator's room echo."""
import json, subprocess, sys
from pathlib import Path
import numpy as np

HERE = Path(__file__).parent; OUT = HERE / "out"; VO = OUT / "vo"; SFX = HERE / "sfx"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
SR = 48000
RNG = np.random.default_rng(11)

# measured speech starts inside each take (energy, 10 ms), seconds
TAKES = {
    "nivaan": {"home": ("nivaan_home_2", 0.07), "studio": ("nivaan_studio_1", 0.11),
               "lmc": ("nivaan_lmc2_1", {"lights": 0.10, "mic": 1.41, "camera": 2.49, "rolling": 3.51, "end": 4.13})},
    "kanika": {"home": ("kanika_home_2", 0.03), "studio": ("kanika_studio_2", 0.09),
               "lmc": ("kanika_lmc2_2", {"lights": 0.03, "mic": 1.47, "camera": 2.67, "rolling": 4.01, "end": 4.49})},
}
# the second half (full reel): take, speech start s0, speech end, and key moments inside the take (measured, 10 ms energy + alignment)
REST = {
    "nivaan": {"cooker": ("nivaan_cooker_1", 0.07, 2.39, {}),
               "packages": ("nivaan_packages3_1", 0.05, 8.39, {"price0": 1.16, "price1": 3.61, "gold": 4.10, "holly": 5.19, "plat": 6.74, "camera": 7.85}),   # "Silver package, | only 999..."
               "promise": ("nivaan_promise_2", 0.04, 2.79, {"kahaani": 1.49}),
               "cta": ("nivaan_cta_1", 0.07, 4.23, {"aaj": 2.58, "slot": 3.20})},
    "kanika": {"cooker": ("kanika_cooker_2", 0.08, 2.71, {}),
               "packages": ("kanika_packages4_3", 0.00, 7.75, {"price0": 1.01, "price1": 3.56, "gold": 4.02, "holly": 4.87, "plat": 6.31, "camera": 7.10}),
               "promise": ("kanika_promise_1", 0.01, 2.23, {"kahaani": 1.20}),
               "cta": ("kanika_cta2_3", 0.12, 4.39, {"aaj": 2.73, "slot": 3.34})},
}
CREATOR_CLIP = 120 / 30                                                # the creators shot: 4.03 s at 24 fps -> 120 frames at 30
CREATOR = "bunty_creator3_1"                                         # one "Hello" (the user: two sounded wrong)
CREATOR_GAP = (3.62, 3.98)                                           # digital silence cut from the 0.76 s pause before "Aaj", in take time
WHISTLE = ("el_seeti_b.mp3", 0.08)                                   # ElevenLabs SFX: a pitched seeti (rising glide at 2.3 kHz + steam); file starts this long before the whistle frame
WHISTLE_DB = -12.0
F = 1 / 30                                                            # every picture event sits on a 30 fps frame
T = {"voice_at": 0.20, "whistle": 4.55, "black": 178 * F, "home_at": 6.35, "click": 271 * F - 0.012, "studio_shot": 272 * F,
     "lamps": [279 * F, 289 * F], "studio_at": 9.40, "soft": 372 * F, "music_drop_in_track": 3.08}


def load(path):
    raw = subprocess.run([FF, "-v", "error", "-i", str(path), "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.float32).copy()


def put(buf, x, at, gain=1.0):
    a = int(round(at * SR));
    if a < 0: x = x[-a:]; a = 0
    n = min(len(x), len(buf) - a)
    if n > 0: buf[a:a + n] += x[:n] * gain


def db(v): return 10 ** (v / 20)


def fade(x, fin=0.005, fout=0.005):
    x = x.copy(); a = int(fin * SR); b = int(fout * SR)
    if a: x[:a] *= np.linspace(0, 1, a)
    if b: x[-b:] *= np.linspace(1, 0, b)
    return x


def lowpass(x, fc):
    a = np.exp(-2 * np.pi * fc / SR); y = np.empty_like(x); acc = 0.0
    for i, v in enumerate(x): acc = a * acc + (1 - a) * v; y[i] = acc
    return y


def fft_filter(x, lo=0, hi=SR / 2):
    X = np.fft.rfft(x); f = np.fft.rfftfreq(len(x), 1 / SR); X[(f < lo) | (f > hi)] = 0; return np.fft.irfft(X, len(x)).astype(np.float32)


def room_ir(rt=0.45, pre=0.012):
    """A small, hard-walled bedroom: early reflections + a short bright decay."""
    n = int(rt * SR); t = np.arange(n) / SR
    ir = RNG.normal(0, 1, n) * np.exp(-6.9 * t / rt); ir = fft_filter(ir.astype(np.float32), 250, 6500)
    ir[:int(pre * SR)] = 0
    for d, g in [(0.004, 0.5), (0.009, 0.35), (0.013, 0.3), (0.021, 0.22)]: ir[int(d * SR)] += g
    ir[0] = 1.0; return ir / np.sqrt(np.sum(ir ** 2)) * 1.6


def reverb(x, wet=0.32):
    ir = room_ir(); y = np.fft.irfft(np.fft.rfft(x, len(x) + len(ir)) * np.fft.rfft(ir, len(x) + len(ir)))[:len(x)]
    return ((1 - wet) * x + wet * y / (np.max(np.abs(y)) + 1e-9) * np.max(np.abs(x))).astype(np.float32)


def fan(dur):
    n = int(dur * SR); w = RNG.normal(0, 1, n).astype(np.float32)
    b = fft_filter(w, 60, 1400); t = np.arange(n) / SR
    am = 1 + 0.10 * np.sin(2 * np.pi * 13.5 * t) + 0.04 * np.sin(2 * np.pi * 4.5 * t + 1)        # 3 blades at 4.5 rev/s
    hum = 0.08 * np.sin(2 * np.pi * 100 * t) + 0.03 * np.sin(2 * np.pi * 200 * t)
    y = b / np.std(b) * am + hum; return (y / np.max(np.abs(y))).astype(np.float32)


def click():
    """A wall switch: two snaps 7 ms apart (resonant plastic) and a little body thump."""
    n = int(0.12 * SR); t = np.arange(n) / SR; y = np.zeros(n, np.float32)
    for d, g in [(0.0, 1.0), (0.007, 0.55)]:
        tt = np.clip(t - d, 0, None) * (t >= d)
        y += g * (np.sin(2 * np.pi * 3400 * tt) * np.exp(-tt / 0.0016) + 0.6 * np.sin(2 * np.pi * 1250 * tt) * np.exp(-tt / 0.003)) * (t >= d)
    y += 0.35 * np.sin(2 * np.pi * 180 * t) * np.exp(-t / 0.012)
    y += fft_filter(RNG.normal(0, 1, n).astype(np.float32), 2000, 12000) * np.exp(-t / 0.002) * 0.4
    return (y / np.max(np.abs(y))).astype(np.float32)


def tick():
    """A spot lamp coming on: a tiny relay tick + a soft low 'tung' of light."""
    n = int(0.5 * SR); t = np.arange(n) / SR
    y = 0.6 * np.sin(2 * np.pi * 2600 * t) * np.exp(-t / 0.0012) + 0.5 * np.sin(2 * np.pi * 92 * t) * np.exp(-t / 0.09) * (1 - np.exp(-t / 0.004))
    return (y / np.max(np.abs(y))).astype(np.float32)


def thump():
    """The softboxes: a deep body hit with a short air swell into it."""
    n = int(1.4 * SR); t = np.arange(n) / SR; f = 55 * (1 + 0.6 * np.exp(-t / 0.05))
    body = np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-t / 0.35) * (1 - np.exp(-t / 0.003))
    air = fft_filter(RNG.normal(0, 1, n).astype(np.float32), 300, 5000) * np.exp(-t / 0.12) * 0.25
    y = body + air; return (y / np.max(np.abs(y))).astype(np.float32)


def riser(dur=0.55):
    n = int(dur * SR); t = np.arange(n) / SR; w = fft_filter(RNG.normal(0, 1, n).astype(np.float32), 800, 9000)
    y = w * (t / dur) ** 2.2; return (y / np.max(np.abs(y))).astype(np.float32)


def beep():
    """Camera record start: two short soft tones."""
    out = np.zeros(int(0.26 * SR), np.float32)
    for d in (0.0, 0.13):
        n = int(0.075 * SR); t = np.arange(n) / SR; env = np.minimum(1, t / 0.004) * np.minimum(1, (0.075 - t) / 0.01)
        put(out, (np.sin(2 * np.pi * 2093 * t) * env).astype(np.float32), d)
    return out


def whoosh(dur=0.35):
    n = int(dur * SR); t = np.arange(n) / SR; w = fft_filter(RNG.normal(0, 1, n).astype(np.float32), 400, 6000)
    env = np.sin(np.pi * t / dur) ** 2; return (w * env / np.max(np.abs(w * env))).astype(np.float32)


def creator_dry():
    x = load(VO / f"{CREATOR}.mp3"); a, b = int(CREATOR_GAP[0] * SR), int(CREATOR_GAP[1] * SR); f = int(0.01 * SR)
    h, t = x[:a].copy(), x[b:].copy(); h[-f:] *= np.linspace(1, 0, f); t[:f] *= np.linspace(0, 1, f); return np.concatenate([h, t])


WH_LEAD = 0.20                                                       # the steam starts sputtering this long before the scream (the whistle frame)
STEAM = ("cooker_195236.mp3", 0.92, 4.5)                             # real cooker steam + weight chatter (Pixabay): onset in file, gain dB


def whistle(length):
    """Returns audio starting WH_LEAD s before the whistle frame: a real steam 'chh-chh' leads in and stays under the
    ElevenLabs scream, and the whole thing gets the bedroom's reflections, so it sounds like the kitchen next door, not the mic."""
    n = int(length * SR); out = np.zeros(n, np.float32)
    st = load(SFX / STEAM[0])[int(STEAM[1] * SR):][:n]; st = fade(st, 0.06, 0.0); out[:len(st)] += st * db(STEAM[2])
    w = load(SFX / WHISTLE[0]); a = int((WH_LEAD - WHISTLE[1]) * SR); w = w[:max(0, n - a)]; out[a:a + len(w)] += w
    return fade(reverb(out, 0.22), 0.0, 0.012)


def build(narr, full=False):
    tk = TAKES[narr]; lmc_file, L = tk["lmc"]
    lmc_at = T["soft"] - L["lights"]                                   # 'Lights' lands on the softboxes and the music drop
    fr = lambda v: round(v * 30) / 30
    cut_mic = fr(lmc_at + L["mic"] - 0.05); cut_cam = fr(lmc_at + L["camera"] - 0.05); rec = lmc_at + L["rolling"]
    end = fr(lmc_at + L["end"] + 1.05)
    R = REST[narr]; P = {}
    if full:                                                           # the reel goes on after "rolling!"
        P["button"] = fr(lmc_at + L["end"] + 0.45)
        c = R["cooker"]; P["cooker_vo"] = P["button"] + 0.30
        P["packages"] = fr(P["cooker_vo"] + c[2] - c[1] + 0.55)
        k = R["packages"]; P["pk_vo"] = P["packages"] + 0.40; P["pk"] = {n: round(P["pk_vo"] + v - k[1], 3) for n, v in k[3].items()}
        P["pk_end"] = round(P["pk_vo"] + k[2] - k[1], 3)
        P["promise"] = fr(P["pk_end"] + 0.70)
        k = R["promise"]; P["promise_vo"] = P["promise"] + 0.35; P["kahaani"] = round(P["promise_vo"] + k[3]["kahaani"] - k[1], 3)
        P["promise_end"] = round(P["promise_vo"] + k[2] - k[1], 3)
        P["endcard"] = fr(P["promise"] + CREATOR_CLIP)
        k = R["cta"]; P["cta_vo"] = P["endcard"] + 0.90; P["cta"] = {n: round(P["cta_vo"] + v - k[1], 3) for n, v in k[3].items()}
        P["cta_end"] = round(P["cta_vo"] + k[2] - k[1], 3)
        end = fr(P["cta_end"] + 1.45)
    dur = end + 0.05; buf = np.zeros(int(dur * SR), np.float32); amb = np.zeros_like(buf); mus = np.zeros_like(buf)
    voice = np.zeros_like(buf)                                        # narrator only, for ducking

    # hook: creator in a hard little room, the fan, then the whistle and a hard cut to silence
    cr = reverb(creator_dry())
    cut = int((T["whistle"] + 0.10 - T["voice_at"]) * SR); cr = cr[:cut]; cr[-int(0.10 * SR):] *= np.linspace(1, 0, int(0.10 * SR))
    put(buf, cr, T["voice_at"], db(1.5))
    fa = fan(T["black"]); fa[:int(0.3 * SR)] *= np.linspace(0, 1, int(0.3 * SR)); put(amb, fade(fa, 0, 0.012), 0, db(-31))
    put(buf, whistle(T["black"] - T["whistle"] + WH_LEAD), T["whistle"] - WH_LEAD, db(WHISTLE_DB))

    # black: the narrator, dry
    h, s0 = tk["home"]; hv = load(VO / f"{h}.mp3"); put(voice, hv, T["home_at"] - s0 + 0.07)

    # power-on
    put(buf, click(), T["click"], db(-8))
    for at in T["lamps"]: put(buf, tick(), at, db(-14))
    sv_file, s1 = tk["studio"]; put(voice, load(VO / f"{sv_file}.mp3"), T["studio_at"] - s1 + 0.11)
    m = load(SFX / "music_576194.mp3"); m_at = T["soft"] - T["music_drop_in_track"]
    seg = m[:int((dur - m_at) * SR)].copy(); seg[:int(0.25 * SR)] *= np.linspace(0, 1, int(0.25 * SR))
    put(mus, seg, m_at, 1.0)
    put(buf, riser(), T["soft"] - 0.55, db(-24)); put(buf, thump(), T["soft"], db(-9))
    put(voice, load(VO / f"{lmc_file}.mp3"), lmc_at)
    put(buf, whoosh(0.3), cut_mic - 0.15, db(-26)); put(buf, whoosh(0.3), cut_cam - 0.15, db(-26))
    put(buf, beep(), rec, db(-20))
    if full:
        for key, at in (("cooker", P["cooker_vo"]), ("packages", P["pk_vo"]), ("promise", P["promise_vo"]), ("cta", P["cta_vo"])):
            f, s0 = R[key][0], R[key][1]; put(voice, load(VO / f"{f}.mp3"), at - s0)
        put(buf, riser(0.6), P["packages"] - 0.6, db(-26)); put(buf, whoosh(0.4), P["packages"] - 0.12, db(-22))
        for n in ("gold", "plat"): put(buf, whoosh(0.32), P["pk"][n] - 0.18, db(-25))
        put(buf, whoosh(0.3), P["promise"] - 0.15, db(-27))
        put(buf, whoosh(0.5), P["endcard"] - 0.10, db(-21)); put(buf, thump(), P["endcard"] + 0.42, db(-15))

    # music: quieter before the drop, ducked under the narrator, out at the end
    t = np.arange(len(buf)) / SR
    pre = np.where(t < T["soft"], db(-24), db(-15)).astype(np.float32)
    ve = np.convolve(np.abs(voice), np.ones(int(0.05 * SR)) / int(0.05 * SR), "same")
    duck = np.where(ve > 0.02, db(-6), 1.0).astype(np.float32); duck = np.convolve(duck, np.ones(int(0.12 * SR)) / int(0.12 * SR), "same")
    tail = np.clip((end - t) / (1.6 if full else 0.6), 0, 1); mus *= pre * duck * tail
    if full:                                                           # "no cooker here": the music goes muffled, as if behind a wall, then opens up for the packages
        a, b = P["button"], P["packages"]
        wet = np.clip(np.minimum((t - a) / 0.12, (b - t) / 0.35), 0, 1).astype(np.float32)
        i0, i1 = int((a - 0.2) * SR), int((b + 0.2) * SR); lp = mus.copy(); lp[i0:i1] = fft_filter(mus[i0:i1], 0, 420) * db(2)
        mus = mus * (1 - wet) + lp * wet
    mix = buf + amb + mus + voice * db(0)
    mix[int(T["black"] * SR):int(T["click"] * SR)] = (voice)[int(T["black"] * SR):int(T["click"] * SR)]   # true silence on black but the narrator
    plan = {"narr": narr, "end": round(end, 3), "lmc_at": round(lmc_at, 3), "cut_mic": round(cut_mic, 3), "cut_cam": round(cut_cam, 3),
            "rec": round(rec, 3), **{k: v for k, v in T.items()}, "lmc_words": {k: round(lmc_at + v, 3) for k, v in L.items()},
            "home_words": None, "full": P}
    return mix, plan


def loudness(path):
    r = subprocess.run([FF, "-hide_banner", "-i", str(path), "-af", "ebur128=peak=true", "-f", "null", "-"], capture_output=True, text=True).stderr
    i = float(r.split("I:")[-1].split("LUFS")[0]); pk = float(r.split("Peak:")[-1].split("dBFS")[0]); return i, pk


def write(path, x):
    pcm = (np.clip(x, -1, 1) * 32767).astype(np.int16).tobytes()
    subprocess.run([FF, "-v", "error", "-y", "-f", "s16le", "-ar", str(SR), "-ac", "1", "-i", "-", "-ac", "2", str(path)], input=pcm)


if __name__ == "__main__":
    narr = sys.argv[1]; full = "full" in sys.argv[2:]; mix, plan = build(narr, full); narr_out = narr + ("_full" if full else "")
    tmp = OUT / f"mix_{narr_out}_raw.wav"; write(tmp, mix); i, pk = loudness(tmp)
    g = -14.0 - i; mix = mix * db(g)
    peak = np.max(np.abs(mix)); lim = db(-1.2)
    if peak > lim: mix = np.where(np.abs(mix) > lim * 0.8, np.sign(mix) * (lim * 0.8 + (lim * 0.2) * np.tanh((np.abs(mix) - lim * 0.8) / (lim * 0.2))), mix)
    out = OUT / f"mix_{narr_out}.wav"; write(out, mix); i2, pk2 = loudness(out)
    (OUT / f"plan_{narr_out}.json").write_text(json.dumps(plan, indent=1)); print(narr, f"{len(mix) / SR:.2f}s", f"{i2:.1f} LUFS peak {pk2:.1f}", json.dumps(plan))
