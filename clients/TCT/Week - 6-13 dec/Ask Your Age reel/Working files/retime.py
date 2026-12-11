"""v4 (2026-12-07, TCT: "voice is slow and dull"): re-times the reel from Alisha's takes to Vanishree's.
Every timed thing the card draws (numbers, stamp, column heads, ticks, lifts) is moved word by word from where
Alisha said its word to where Vanishree says it; each clip under a voiced section is sped up piecewise so its
eyes half and teeth half still sit under "Eyes" and "Teeth". The welcome and the end card are unchanged.
  python retime.py   -> out/retime_v4.json (read by pic.py) + out/<clip>_v4.mp4"""
import json, re, subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE / "out"
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
OLD = {"hook": "alisha_hook_5.mp3", "d20": "alisha_d20_2.mp3", "d40": "alisha_d40_2.mp3", "d50": "alisha_d50_1.mp3",
       "d60": "alisha_d60_2.mp3", "d70": "alisha_d70_2.mp3", "share": "alisha_share_1.mp3"}
NEW = {"hook": "vanishree_hook_e_2.mp3", "ask": "vanishree_ask_e_1.mp3", "d20": "vanishree_d20_e_1.mp3", "d40": "vanishree_d40_e_1.mp3",
       "d50": "vanishree_d50_e_1.mp3", "d60": "vanishree_d60_e_1.mp3", "d70": "vanishree_d70_e_2.mp3",
       "share": "vanishree_share_e_1.mp3", "end2": "vanishree_end2_e_2.mp3"}
OFF = {"hook": 0.25, "d20": 0.2, "d40": 0.31, "d50": 0.15, "d60": 0.2, "d70": 0.2, "share": 0.15}   # voice start in its section (tl.AT)
INTRO_CUT = 0.9          # the shorter "So, ask your age…" lets Blinky's "Eyes — with me!" come 0.9 s sooner


def words(f):
    """(word, start, end) for a take, from the ElevenLabs alignment (the [tag] is skipped)."""
    log = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
    e = next(t for v in log.values() for t in v if t["file"] == f); a = e["alignment"]
    ch, st, en = a["characters"], a["character_start_times_seconds"], a["character_end_times_seconds"]
    out, cur, i0, tag = [], "", None, False
    for i, c in enumerate(ch + [" "]):
        if c == "[": tag = True
        if tag:
            tag = c != "]"; continue
        if c.isspace():
            w = re.sub(r"[^a-z0-9-]", "", cur.lower())
            if w: out.append((w, st[i0], en[i - 1]))
            cur, i0 = "", None
        else:
            cur += c; i0 = i if i0 is None else i0
    return out


def interp(anchors, t):
    for (a0, b0), (a1, b1) in zip(anchors, anchors[1:]):
        if t <= a1 or (a1, b1) == anchors[-1]:
            return round(b0 + (t - a0) * (b1 - b0) / (a1 - a0), 3)


def maps(sec, old_len):
    """fine (every word) and coarse (start / Eyes / Teeth / end) maps from old section time to new, and the new length"""
    ow, nw = words(OLD[sec]), words(NEW[sec]); off = OFF[sec]
    assert [w for w, _, _ in ow] == [w for w, _, _ in nw], (sec, ow, nw)
    tail = old_len - (off + ow[-1][2]); new_len = round(off + nw[-1][2] + tail, 3)
    fine = [(0.0, 0.0)] + [(off + o[1], off + n[1]) for o, n in zip(ow, nw)] + [(off + ow[-1][2], off + nw[-1][2]), (old_len, new_len)]
    idx = [i for i, (w, _, _) in enumerate(ow) if w in ("eyes", "teeth")][:2]
    coarse = [(0.0, 0.0)] + [(off + ow[i][1], off + nw[i][1]) for i in idx] + [(off + ow[-1][2], off + nw[-1][2]), (old_len, new_len)]
    return fine, coarse, new_len


def clip_dur(p):
    out = subprocess.run([FF, "-i", str(p)], capture_output=True, text=True).stderr
    h, m, s = out.split("Duration: ")[1].split(",")[0].split(":"); return int(h) * 3600 + int(m) * 60 + float(s)


def warp_clip(key, anchors):
    """out/<key>.mp4 -> out/<key>_v4.mp4, each anchor span sped to its new length (picture and its own sound)"""
    src = OUT / f"{key}.mp4"; d = clip_dur(src); vf, af, n = [], [], 0
    for (a0, b0), (a1, b1) in zip(anchors, anchors[1:]):
        if a0 >= d - 1e-3: break
        e = min(a1, d); f = (b1 - b0) / (a1 - a0)
        vf.append(f"[0:v]trim={a0:.4f}:{e:.4f},setpts=(PTS-STARTPTS)*{f:.5f}[v{n}]")
        af.append(f"[0:a]atrim={a0:.4f}:{e:.4f},asetpts=PTS-STARTPTS,atempo={1 / f:.5f}[a{n}]"); n += 1
    fc = ";".join(vf + af) + ";" + "".join(f"[v{i}][a{i}]" for i in range(n)) + f"concat=n={n}:v=1:a=1[cv][ca];[cv]fps=30[v]"
    subprocess.run([FF, "-v", "error", "-y", "-i", str(src), "-filter_complex", fc, "-map", "[v]", "-map", "[ca]",
                    "-c:v", "libx264", "-crf", "12", "-preset", "slow", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
                    str(OUT / f"{key}_v4.mp4")], check=True)
    print(f"{key}_v4.mp4 {d:.2f}s -> {clip_dur(OUT / f'{key}_v4.mp4'):.2f}s")


def main():
    sys.path.insert(0, str(HERE)); import pic                                   # the v3 timing (pic.py without retime_v4.json)
    assert not pic.RETIMED, "move out/retime_v4.json away first: this reads the v3 timing"
    R = {"LEN": dict(pic.LEN), "DECADES": {}, "SEC_MAP": {}}
    fine, _, R["LEN"]["hook"] = maps("hook", pic.LEN["hook"]); R["SEC_MAP"]["hook"] = fine
    R["HOOK_NUMS"] = [[interp(fine, t), n] for t, n in pic.HOOK_NUMS]; R["STAMP_AT"] = interp(fine, pic.STAMP_AT)
    ic = [(0.0, 0.0), (0.35, 0.35), (4.10, 4.10 - INTRO_CUT), (pic.LEN["intro"], round(pic.LEN["intro"] - INTRO_CUT, 3))]
    R["LEN"]["intro"] = ic[-1][1]; R["SEC_MAP"]["intro"] = ic
    R["INTRO_POPS"] = [interp(ic, t) for t in pic.INTRO_POPS]
    R["DUB"] = {"intro_v4": [[interp(ic, a), interp(ic, b), f, interp(ic, at)] for a, b, f, at in pic.DUB["intro"]]}
    warp_clip("intro", ic)
    for k, D in pic.DECADES.items():
        fine, coarse, R["LEN"][k] = maps(k, pic.LEN[k]); R["SEC_MAP"][k] = fine
        R["DECADES"][k] = {c: (interp(fine, D[c]) if isinstance(D[c], float) else [interp(fine, x) for x in D[c]])
                           for c in ("eyes_in", "eyes_ticks", "teeth_in", "teeth_ticks")}
        warp_clip(k, coarse)
    fine, _, R["LEN"]["share"] = maps("share", pic.LEN["share"]); R["SEC_MAP"]["share"] = fine
    R["LIFT"] = {n: interp(fine, t) for n, t in pic.LIFT.items()}; R["SEND_AT"] = interp(fine, pic.SEND_AT)
    R["CLIPFILE"] = {"intro": "intro_v4", **{k: f"{k}_v4" for k in pic.DECADES}, "welcome": pic.CLIPFILE["welcome"]}
    R["OLD_AT"] = pic.AT; R["OLD_LEN"] = pic.LEN; R["NEW"] = NEW; R["OFF"] = OFF
    (OUT / "retime_v4.json").write_text(json.dumps(R, indent=1), encoding="utf-8")
    print("LEN", R["LEN"], "total", round(sum(R["LEN"].values()), 2), "was", round(sum(pic.LEN.values()), 2))


if __name__ == "__main__":
    main()
