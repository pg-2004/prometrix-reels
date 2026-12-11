"""Joins the opening's picture into ONE 30 fps clip, every cut on an exact frame (CAST's multi-clip export drifts).
  python assemble.py nivaan|kanika   -> out/picture_<narr>.mp4   (times from out/plan_<narr>.json, written by mix.py)"""
import json, subprocess, sys
from pathlib import Path
import numpy as np
from PIL import Image
import make_local as ml

HERE = Path(__file__).parent; OUT = HERE / "out"; FF = ml.FF; W, H = ml.W, ml.H
MIC_IN = 1.55                                            # where the mic shot starts inside the Omni clip (the focus pull lands ~0.85 s later)


def frames(path, w=W, h=H, fps=None):
    vf = [f"scale={w}:{h}:flags=lanczos"] + ([f"fps={fps}"] if fps else [])
    raw = subprocess.run([FF, "-v", "error", "-i", str(path), "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], capture_output=True).stdout
    return np.frombuffer(raw, np.uint8).reshape(-1, h, w, 3)


def main(narr):
    p = json.loads((OUT / f"plan_{narr}.json").read_text()); f = lambda t: int(round(t * 30))
    b_black, b_studio, b_mic, b_cam, b_end = f(p["black"]), f(p["studio_shot"]), f(p["cut_mic"]), f(p["cut_cam"]), f(p["end"])
    rec_rel = p["rec"] - b_cam / 30; vf_len = (b_end - b_cam) / 30
    ml.render_viewfinder(round(rec_rel, 3), vf_len + 0.1)
    vf = frames(OUT / f"viewfinder_{round(rec_rel, 3):.2f}.mp4")
    hook = frames(OUT / "hook_ui.mp4"); pw = frames(OUT / "poweron.mp4")
    mic = frames(OUT / "mic.mp4", fps=30)                 # 24 -> 30 fps
    lg, pos = ml.logo_layer(1.0)
    w = ml.writer(OUT / f"picture_{narr}.mp4"); n = 0
    def put(a): nonlocal n; w.stdin.write(np.ascontiguousarray(a).tobytes()); n += 1
    yy0 = np.linspace(0, 1, H)[:, None, None]; hfall = (1 - 0.45 * np.clip((yy0 - 0.66) / 0.34, 0, 1) ** 1.2).astype(np.float32)   # the bulb's light dies off toward the desk's front edge
    for i in range(b_black): put(np.clip(hook[min(i, len(hook) - 1)].astype(np.float32) * hfall, 0, 255).astype(np.uint8))
    blk = np.zeros((H, W, 3), np.uint8)
    for i in range(b_black, b_studio): put(blk)
    for i in range(b_studio, b_mic): put(pw[i - b_studio])
    m0 = int(round(MIC_IN * 30))
    yy = np.linspace(0, 1, H)[:, None, None]; fall = (1 - 0.62 * np.clip((yy - 0.60) / 0.40, 0, 1) ** 1.15).astype(np.float32)   # light falls off on the chair's front, so a subtitle reads
    for i in range(b_mic, b_cam):
        fr = Image.fromarray(ml.grain(mic[min(m0 + i - b_mic, len(mic) - 1)].astype(np.float32) * fall, 1.6).astype(np.uint8)).convert("RGBA")
        fr.alpha_composite(lg, pos); put(np.asarray(fr.convert("RGB")))
    for i in range(b_cam, b_end): put(vf[min(i - b_cam, len(vf) - 1)])
    w.stdin.close(); w.wait()
    print(narr, "frames", n, f"{n / 30:.3f}s", {"black": b_black, "studio": b_studio, "mic": b_mic, "cam": b_cam, "end": b_end, "rec_rel": round(rec_rel, 3)})


class Stream:
    """Frames of a video read on demand, in order (index past the end -> the last frame), so a long shot never sits in memory."""
    def __init__(self, path, fps=None):
        vf = [f"scale={W}:{H}:flags=lanczos"] + ([f"fps={fps}"] if fps else [])
        self.p = subprocess.Popen([FF, "-v", "error", "-i", str(path), "-vf", ",".join(vf), "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
        self.i = -1; self.last = None; self.n = W * H * 3
    def __getitem__(self, k):
        while self.i < k:
            b = self.p.stdout.read(self.n)
            if len(b) < self.n: break
            self.last = np.frombuffer(b, np.uint8).reshape(H, W, 3); self.i += 1
        return self.last
    def __len__(self): return 10 ** 9


def button_frames(n, z0=1.0, z1=1.055):
    """The lit, empty studio (the power-on's end state) with a slow push in: "Aur haan... yahan cooker ki koi seeti nahi."."""
    plate = Image.open(ml.PLATE).convert("RGB"); out = []
    for i in range(n):
        z = z0 + (z1 - z0) * ml.ease(i / max(1, n - 1)); cw, ch = 864 / z, 1536 / z; cx = ml.CROP_X0 + 432; cy = 700
        box = (cx - cw / 2, min(max(cy - ch * 0.455, 0), 1536 - ch)); box = (box[0], box[1], box[0] + cw, box[1] + ch)
        out.append(plate.resize((W, H), Image.LANCZOS, box=box))
    return out


def main_full(narr):
    """The whole reel as one 30 fps picture: opening (as the sample) -> button -> packages (stage) -> creators (Omni) -> end card (stage)."""
    p = json.loads((OUT / f"plan_{narr}_full.json").read_text()); P = p["full"]; f = lambda t: int(round(t * 30))
    b_black, b_studio, b_mic, b_cam = f(p["black"]), f(p["studio_shot"]), f(p["cut_mic"]), f(p["cut_cam"])
    b_btn, b_pk, b_pr, b_end, b_fin = f(P["button"]), f(P["packages"]), f(P["promise"]), f(P["endcard"]), f(p["end"])
    rec_rel = p["rec"] - b_cam / 30; vf_len = (b_btn - b_cam) / 30
    ml.render_viewfinder(round(rec_rel, 3), vf_len + 0.1)
    vf = Stream(OUT / f"viewfinder_{round(rec_rel, 3):.2f}.mp4")
    hook = Stream(OUT / "hook_ui.mp4"); pw = Stream(OUT / "poweron.mp4"); mic = Stream(OUT / "mic.mp4", fps=30)
    pk = Stream(OUT / f"stage_pk_{narr}.mp4"); endc = Stream(OUT / f"stage_end_{narr}.mp4")
    cr = Stream(OUT / "creators.mp4", fps=30)                                       # 720x1280 @24 -> 1080x1920 @30
    wipe_dir = OUT / f"stage_wipe_{narr}"
    lg, pos = ml.logo_layer(1.0)
    w = ml.writer(OUT / f"picture_{narr}_full.mp4"); n = 0
    def put(a): nonlocal n; w.stdin.write(np.ascontiguousarray(a).tobytes()); n += 1
    yyf = np.linspace(0, 1, H)[:, None, None]; rugfall = (1 - 0.50 * np.clip((yyf - 0.64) / 0.36, 0, 1) ** 1.2).astype(np.float32)   # the rug falls off into shadow, so subtitles read
    def with_logo(a, g=1.4):
        fr = Image.fromarray(ml.grain(np.asarray(a).astype(np.float32) * rugfall, g).astype(np.uint8)).convert("RGBA"); fr.alpha_composite(lg, pos); return fr
    yy0 = np.linspace(0, 1, H)[:, None, None]; hfall = (1 - 0.45 * np.clip((yy0 - 0.66) / 0.34, 0, 1) ** 1.2).astype(np.float32)
    for i in range(b_black): put(np.clip(hook[min(i, len(hook) - 1)].astype(np.float32) * hfall, 0, 255).astype(np.uint8))
    blk = np.zeros((H, W, 3), np.uint8)
    for i in range(b_black, b_studio): put(blk)
    for i in range(b_studio, b_mic): put(pw[i - b_studio])
    m0 = int(round(MIC_IN * 30))
    yy = np.linspace(0, 1, H)[:, None, None]; fall = (1 - 0.62 * np.clip((yy - 0.60) / 0.40, 0, 1) ** 1.15).astype(np.float32)
    for i in range(b_mic, b_cam):
        fr = Image.fromarray(ml.grain(mic[min(m0 + i - b_mic, len(mic) - 1)].astype(np.float32) * fall, 1.6).astype(np.uint8)).convert("RGBA")
        fr.alpha_composite(lg, pos); put(np.asarray(fr.convert("RGB")))
    for i in range(b_cam, b_btn): put(vf[min(i - b_cam, len(vf) - 1)])
    btn = button_frames(b_pk - b_btn)
    for i in range(b_btn, b_pk): put(np.asarray(with_logo(btn[i - b_btn]).convert("RGB")))
    for i in range(b_pk, b_pr):
        fr = Image.fromarray(pk[min(i - b_pk, len(pk) - 1)]).convert("RGBA"); fr.alpha_composite(lg, pos); put(np.asarray(fr.convert("RGB")))
    for i in range(b_pr, b_end):
        fr = with_logo(Image.fromarray(cr[min(i - b_pr, len(cr) - 1)]), 1.2)
        wp = wipe_dir / f"f{i:04d}.png"
        if wp.exists(): fr.alpha_composite(Image.open(wp).convert("RGBA"))
        put(np.asarray(fr.convert("RGB")))
    for i in range(b_end, b_fin): put(endc[min(i - b_end, len(endc) - 1)])
    w.stdin.close(); w.wait()
    print(narr, "full frames", n, f"{n / 30:.3f}s", {"btn": b_btn, "pk": b_pk, "promise": b_pr, "end": b_end, "fin": b_fin,
          "read": {"creators": cr.i + 1, "pk": pk.i + 1, "end": endc.i + 1, "mic": mic.i + 1}})


if __name__ == "__main__":
    main_full(sys.argv[1]) if "full" in sys.argv[2:] else main(sys.argv[1])
