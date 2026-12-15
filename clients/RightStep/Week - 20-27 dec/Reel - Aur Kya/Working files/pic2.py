"""Presenter version picture: Omni clips (24 fps, 720x1280) -> one 1080x1920 30 fps clip with her own voice.
Shots are (clip, from s, to s, zoom). zoom > 1 = punch-in, anchored near the top so her head stays in frame.
  python pic2.py sample out/pic2_sample.mp4"""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent; OUT = HERE / "out"

SHOTS = {
    # hook tight (counting), cut back to the normal framing in her pause after "aur kya?" (speech ends 3.51, next starts 4.45)
    "sample": [("pA", 0.0, 3.9, 1.25), ("pA", 3.9, 8.0, 1.0)],
}


def vf(zoom):
    if zoom == 1.0: return "scale=1080:1920:flags=lanczos,fps=30"
    w, h = round(720 / zoom / 2) * 2, round(1280 / zoom / 2) * 2
    x, y = (720 - w) // 2, round((1280 - h) * 0.12)
    return f"crop={w}:{h}:{x}:{y},scale=1080:1920:flags=lanczos,fps=30"


def render(name, out):
    shots = SHOTS[name]; ins, parts = [], []
    for i, (clip, a, b, z) in enumerate(shots):
        ins += ["-i", str(OUT / f"{clip}.mp4")]
        n = round((b - a) * 30)
        parts.append(f"[{i}:v]trim={a}:{b + 0.2},setpts=PTS-STARTPTS,{vf(z)},trim=end_frame={n},setpts=PTS-STARTPTS,setsar=1[v{i}];"
                     f"[{i}:a]atrim={a}:{b},asetpts=PTS-STARTPTS,aresample=48000[a{i}];")
    k = len(shots)
    graph = "".join(parts) + "".join(f"[v{i}][a{i}]" for i in range(k)) + f"concat=n={k}:v=1:a=1[v][a]"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", *ins, "-filter_complex", graph, "-map", "[v]", "-map", "[a]",
                    "-c:v", "libx264", "-crf", "14", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", str(out)], check=True)
    print(out)


if __name__ == "__main__":
    render(sys.argv[1], HERE / sys.argv[2])
