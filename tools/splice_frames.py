"""Replace a stretch of frames in a rendered stage film with a re-rendered stretch, frame-exact (no full re-render).
  python splice_frames.py <film.mp4> <segment.mp4> <first_frame> <out.mp4> [--ffmpeg PATH]
The segment must have been made with `render.py range <t0> <t1> <name>` (frames first_frame .. first_frame+len-1, 30 fps).
Re-encodes once (libx264 crf 12, yuv420p). Prints the frame counts; exits 1 if the result is not the same length as the film."""
import re, subprocess, sys
a = sys.argv[1:]; FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
if "--ffmpeg" in a: i = a.index("--ffmpeg"); FF = a[i + 1]; a = a[:i] + a[i + 2:]
film, seg, n0, out = a[0], a[1], int(a[2]), a[3]
def frames(p):
    r = subprocess.run([FF, "-i", p, "-map", "0:v:0", "-f", "null", "-", "-progress", "pipe:1", "-nostats"], capture_output=True, text=True)
    return int(re.findall(r"frame=(\d+)", r.stdout)[-1])
nf, ns = frames(film), frames(seg); n1 = n0 + ns
assert n1 <= nf, (n0, ns, nf)
fc = (f"[0:v]trim=end_frame={n0},setpts=PTS-STARTPTS[a];[1:v]setpts=PTS-STARTPTS[b];"
      f"[0:v]trim=start_frame={n1},setpts=PTS-STARTPTS[c];[a][b][c]concat=n=3:v=1:a=0[v]")
subprocess.run([FF, "-v", "error", "-y", "-i", film, "-i", seg, "-filter_complex", fc, "-map", "[v]", "-r", "30", "-c:v", "libx264", "-preset", "slow",
                "-crf", "12", "-pix_fmt", "yuv420p", "-movflags", "+faststart", out], check=True)
no = frames(out); print(f"film {nf} frames, segment {ns} (frames {n0}..{n1 - 1}), result {no}"); sys.exit(0 if no == nf else 1)
