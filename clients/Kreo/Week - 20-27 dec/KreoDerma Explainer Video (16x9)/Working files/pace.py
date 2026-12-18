"""Tighten explainer VO: shrink inner silences > MAXSIL to KEEP, trim edges, then atempo SPEED (pitch kept).
Writes out/vo_fast/<name>.wav and out/vo_fast/maps.json: {name: {"map": [[old,new],...], "dur": new_len}}"""
import json, subprocess, sys
import numpy as np
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
import os
SR = 48000; SPEED = float(os.environ.get("SPEED", 1.08)); MAXSIL = float(os.environ.get("MAXSIL", 0.42)); KEEP = float(os.environ.get("KEEP", 0.26)); EDGE = 0.04
OD = os.environ.get("OUTDIR", "out/vo_fast"); os.makedirs(OD, exist_ok=True)
NAMES = sys.argv[1:] or ["nivaan_n4_1", "kanika_r1_2", "nivaan_n5_1", "nivaan_n6_1", "nivaan_n7_1"]
maps = {}
for n in NAMES:
    raw = subprocess.run([FF, "-v", "error", "-i", f"out/vo/{n}.mp3", "-ac", "1", "-ar", str(SR), "-f", "f32le", "-"], capture_output=True).stdout
    x = np.frombuffer(raw, np.float32).copy()
    hop = int(.01 * SR); fr = len(x) // hop
    rms = np.array([np.sqrt(np.mean(x[i * hop:(i + 1) * hop] ** 2) + 1e-12) for i in range(fr)])
    db = 20 * np.log10(rms); loud = db > (db.max() - 42)
    idx = np.where(loud)[0]; first, last = idx[0], idx[-1]
    keep = []  # (old_start, old_end) seconds of audio kept
    s = max(0, first * .01 - EDGE); i = first
    while i <= last:
        if not loud[i]:
            j = i
            while j <= last and not loud[j]: j += 1
            dur = (j - i) * .01
            if dur > MAXSIL:
                a = i * .01 + KEEP / 2; b = j * .01 - KEEP / 2
                keep.append((s, a)); s = b
            i = j
        else: i += 1
    keep.append((s, min(len(x) / SR, (last + 1) * .01 + EDGE)))
    parts = []; anchors = []; t_new = 0.0; fade = int(.006 * SR)
    for a, b in keep:
        seg = x[int(a * SR):int(b * SR)].copy()
        if len(seg) > 2 * fade: seg[:fade] *= np.linspace(0, 1, fade); seg[-fade:] *= np.linspace(1, 0, fade)
        anchors += [[round(a, 3), round(t_new / SPEED, 4)], [round(b, 3), round((t_new + len(seg) / SR) / SPEED, 4)]]
        parts.append(seg); t_new += len(seg) / SR
    y = np.concatenate(parts)
    out = subprocess.run([FF, "-v", "error", "-y", "-f", "f32le", "-ar", str(SR), "-ac", "1", "-i", "-", *(["-af", f"atempo={SPEED}"] if SPEED != 1 else []),
                          "-ar", str(SR), f"{OD}/{n}.wav"], input=y.tobytes())
    maps[n] = {"map": anchors, "dur": round(t_new / SPEED, 3), "old": round(len(x) / SR, 3), "cuts": len(keep) - 1}
    print(n, "old", maps[n]["old"], "->", maps[n]["dur"], "cuts", maps[n]["cuts"])
json.dump(maps, open(f"{OD}/maps.json", "w"), indent=1)
