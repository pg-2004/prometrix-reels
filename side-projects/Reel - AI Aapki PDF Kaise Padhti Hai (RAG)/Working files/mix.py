"""Music bed + soft whooshes (both synthesised with numpy, no licences) + the voice track -> final mix, muxed with a stage clip.
  pwenv python mix.py <video.mp4> <out.mp4> [t0 t1]   -> mixes the window t0..t1 of the audio timeline (default: whole video)
Bed: Am-F-C-G pad + soft 8th-note pluck arp + a very soft pulse at 100 BPM, ducked ~5 dB under the voice.
Whooshes: short filtered-noise swells that peak 0.25 s before each scene change (never on a voice onset). Loudness: -14 LUFS, TP -1.5."""
import json, os, subprocess, sys, wave
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; OUT = HERE / "out"; SR = 44100
CAST = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend"))
FF = str(next((CAST / "venv/Lib/site-packages/imageio_ffmpeg/binaries").glob("ffmpeg-win*.exe")))
BPM = 100; BEAT = 60 / BPM
SCENE_CHANGES = ["l02", "l03", "l05", "l06", "l07", "l08", "l09", "l10", "l12", "l13", "l15", "l16", "l17", "l18"]
rng = np.random.default_rng(3)


def readwav(p):
    with wave.open(str(p)) as w: x = np.frombuffer(w.readframes(w.getnframes()), "<i2").astype(np.float32) / 32768
    return x


def onepole(x, fc):
    from scipy.signal import lfilter
    a = np.exp(-2 * np.pi * fc / SR)
    return lfilter([1 - a], [1, -a], x).astype(np.float32)


def movavg(x, w):
    c = np.concatenate([[0.0], np.cumsum(x, dtype=np.float64)]); h = w // 2
    i = np.arange(len(x)); a = np.clip(i - h, 0, len(x)); b = np.clip(i + h, 0, len(x))
    return ((c[b] - c[a]) / np.maximum(1, b - a)).astype(np.float32)


def note(f, dur, kind):
    t = np.arange(int(dur * SR)) / SR
    if kind == "pad":
        w = sum(np.sin(2 * np.pi * f * h * t + h) / h for h in (1, 2, 3, 4)) * .25
        w += .5 * np.sin(2 * np.pi * f * 1.003 * t)
        env = np.minimum(1, t / .8) * np.minimum(1, (dur - t) / .8)
    else:                                                     # pluck
        w = np.sin(2 * np.pi * f * t) + .3 * np.sin(2 * np.pi * 2 * f * t); env = np.exp(-t * 7)
    return (w * env).astype(np.float32)


def bed(n):
    y = np.zeros(n + SR * 4, np.float32); hz = lambda m: 440 * 2 ** ((m - 69) / 12)
    chords = [[57, 60, 64], [53, 57, 60], [48, 52, 55], [55, 59, 62]]   # Am F C G
    bar = 4 * BEAT; i = 0; t = 0.0
    while t * SR < n:
        ch = chords[i % 4]; s = int(t * SR)
        for m in ch: seg = note(hz(m - 12), 2 * bar + .8, "pad") * .10; y[s:s + len(seg)] += seg[:len(y) - s]
        seg = note(hz(ch[0] - 24), 2 * bar + .8, "pad") * .08; y[s:s + len(seg)] += seg[:len(y) - s]
        for k in range(16):                                   # 8th-note arp over 2 bars
            m = ch[[0, 1, 2, 1][k % 4]] + 12 + (12 if k % 8 == 6 else 0); ss = s + int(k * BEAT / 2 * SR)
            seg = note(hz(m), .5, "pluck") * (.05 if k % 2 else .065); y[ss:ss + len(seg)] += seg[:len(y) - ss]
        for k in range(8):                                    # very soft pulse on every beat
            ss = s + int(k * BEAT * SR); tt = np.arange(int(.25 * SR)) / SR
            seg = (np.sin(2 * np.pi * (55 + 60 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 14) * .12).astype(np.float32); y[ss:ss + len(seg)] += seg[:len(y) - ss]
        t += 2 * bar; i += 1
    y = onepole(y, 3800)
    return y[:n]


def whoosh():
    d = .7; t = np.arange(int(d * SR)) / SR; x = rng.standard_normal(len(t)).astype(np.float32)
    env = np.where(t < .45, (t / .45) ** 2, np.exp(-(t - .45) * 14)).astype(np.float32)
    lo = onepole(x, 900); hi = x - onepole(x, 3000)
    return (lo * .6 + hi * .25) * env * .5


def video_len(vid):
    import re
    e = subprocess.run([FF, "-hide_banner", "-i", vid, "-map", "0:v", "-c", "copy", "-f", "null", "-"], capture_output=True, text=True).stderr
    n = int(re.findall(r"frame=\s*(\d+)", e)[-1]); fps = float(re.findall(r"(\d+(?:\.\d+)?) fps", e)[0])
    return n / fps


def main():
    vid, dst = sys.argv[1], sys.argv[2]
    pl = json.loads((OUT / "placements.json").read_text()); at = {p["key"]: p["at"] for p in pl["lines"]}
    vo = readwav(OUT / "vo_track.wav"); n = len(vo)
    b = bed(n)
    env = np.sqrt(movavg(vo * vo, int(.05 * SR)))
    act = movavg((env > .01).astype(np.float32), int(.3 * SR))   # smooth
    duck = 1 - .45 * np.clip(act * 1.5, 0, 1)
    fx = np.zeros(n, np.float32); w = whoosh()
    for k in SCENE_CHANGES:
        s = int((at[k] - .45 - .25) * SR)
        if s >= 0: fx[s:s + len(w)] += w[:n - s]
    mix = vo + b * duck * .9 + fx * .55
    t0 = float(sys.argv[3]) if len(sys.argv) > 3 else 0.0
    t1 = float(sys.argv[4]) if len(sys.argv) > 4 else n / SR
    vlen = video_len(vid); t1 = min(t1, t0 + vlen)                      # audio = exactly the video's length, padded with silence
    seg = mix[int(t0 * SR):int(t1 * SR)]; need = int(round(vlen * SR)); seg = np.concatenate([seg, np.zeros(max(0, need - len(seg)), np.float32)])[:need]
    fade = int(.6 * SR); seg[-fade:] *= np.linspace(1, 0, fade)
    raw = OUT / "mix_raw.wav"
    with wave.open(str(raw), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(seg, -1, 1) * 32767).astype("<i2").tobytes())
    import re                                                 # pass 1: measure, pass 2: linear gain + limiter
    from scipy.ndimage import maximum_filter1d
    def wr(x):
        with wave.open(str(raw), "wb") as f: f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR); f.writeframes((np.clip(x, -1, 1) * 32767).astype("<i2").tobytes())
    for it in range(4):                                       # measure -> gain -> look-ahead peak limiter at -2 dBFS, until -14 LUFS
        m = subprocess.run([FF, "-hide_banner", "-i", str(raw), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        I = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", m)[-1]); g = -14.0 - I; print(f"pass {it}: {I} LUFS, gain {g:+.2f} dB")
        if abs(g) < .15: break
        seg = seg * 10 ** (g / 20)
        thr = 10 ** (-2 / 20); pk = maximum_filter1d(np.abs(seg), int(.01 * SR)); gain = np.minimum(1, thr / np.maximum(pk, 1e-9))
        seg = seg * np.minimum(gain, movavg(gain, int(.005 * SR))); wr(seg)
    subprocess.run([FF, "-v", "error", "-y", "-i", vid, "-i", str(raw), "-map", "0:v", "-map", "1:a", "-c:v", "copy",
                    "-af", "aresample=48000", "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", dst], check=True)
    print("wrote", dst)


if __name__ == "__main__":
    main()
