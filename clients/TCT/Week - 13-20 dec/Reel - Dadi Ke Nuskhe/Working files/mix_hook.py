"""Sound for the hook sample: Omni's own audio with Blinky's span replaced by his Teddy Twinkle take (speech-to-speech, same
timing), Smiley left as Omni voiced him, a quiet pluck bed and a soft pop on each drawn item. Loudness is normalised later.
  python mix_hook.py <teddy take n>   -> out/hook_mix.wav"""
import subprocess, sys, wave
import numpy as np
from cast_paths import FFMPEG
SR = 48000; DUR = 10.0
def load(f):
    raw = subprocess.run([FFMPEG, "-v", "error", "-i", f, "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True, check=True).stdout
    return np.frombuffer(raw, np.float32).copy()
take = sys.argv[1] if len(sys.argv) > 1 else "1"
v = load("out/hook.wav")[: int(DUR * SR)]; v = np.pad(v, (0, max(0, int(DUR * SR) - len(v))))
b = load(f"out/vo/blinky_hook_{take}.mp3"); i0 = int(0.90 * SR); seg = v[i0:i0 + len(b)]
rms = lambda x: np.sqrt((x ** 2).mean() + 1e-12)
b = b * (rms(seg) / rms(b))                                    # same level as Omni's Blinky
x = int(0.015 * SR); fade = np.linspace(0, 1, x)
new = v.copy(); new[i0:i0 + len(b)] = b
new[i0:i0 + x] = v[i0:i0 + x] * (1 - fade) + b[:x] * fade
j = i0 + len(b); new[j - x:j] = b[-x:] * (1 - fade) + v[j - x:j] * fade
# bed: soft plucks (F major), very quiet under the voice
n = len(new); bed = np.zeros(n); semi = lambda s: 261.63 * 2 ** (s / 12); beat = 60 / 98
def put(t0, y, arr):
    i = int(t0 * SR); k = min(n, i + len(y))
    if 0 <= i < n: arr[i:k] += y[:k - i]
def pluck(f, dur, amp):
    t = np.arange(int(dur * SR)) / SR
    return (np.sin(2 * np.pi * f * t) + 0.3 * np.sin(2 * np.pi * 4 * f * t) * np.exp(-t * 30)) * np.exp(-t * 5.5) * amp
prog = [(5, 9, 12, 16), (9, 12, 16, 21), (2, 5, 9, 14), (-2, 2, 5, 10)]
t0 = 0.1; bar = 4 * beat; c = 0
while t0 < DUR:
    ch = prog[c % 4]
    for k in range(8):
        put(t0 + k * beat / 2, pluck(semi(ch[(0, 2, 1, 3, 2, 1, 3, 2)[k]] + 12), 0.9, 0.018 if k % 2 == 0 else 0.012), bed)
    put(t0, pluck(semi(ch[0] - 12), 1.4, 0.04), bed); t0 += bar; c += 1
def pop(t0, f, amp=0.06):
    t = np.arange(int(0.18 * SR)) / SR; put(t0, np.sin(2 * np.pi * (f + 500 * np.exp(-t * 40)) * t) * np.exp(-t * 22) * amp, bed)
for t, f in ((1.06, 620), (1.88, 700), (2.48, 780), (5.44, 660), (7.72, 820), (8.72, 600), (8.88, 520)): pop(t, f)
bed *= np.minimum(1, np.minimum(np.arange(n) / (0.02 * SR), (n - np.arange(n)) / (0.6 * SR)))
mix = new + bed * (rms(new[int(1 * SR):int(9.4 * SR)]) / 0.35)  # bed sits well under the voice
mix = mix / max(1e-9, np.abs(mix).max()) * 0.6
st = np.stack([mix, mix], 1)
with wave.open("out/hook_mix.wav", "wb") as w:
    w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((st * 32767).astype(np.int16).tobytes())
print("out/hook_mix.wav", n / SR)
