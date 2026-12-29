"""QC an export: frames, fps, loudness (LUFS / true peak), 16-frame contact sheet.   python qc.py <video.mp4> <sheet.jpg>"""
import json, re, subprocess, sys
from PIL import Image, ImageDraw
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
v, sheet = sys.argv[1], sys.argv[2]
r = subprocess.run([FF, "-i", v, "-map", "0:v:0", "-f", "null", "-"], capture_output=True, text=True).stderr
frames = re.findall(r"frame=\s*(\d+)", r); dur = re.findall(r"Duration: ([\d:.]+)", r); print("frames", frames[-1] if frames else "?", "duration", dur[0] if dur else "?")
r = subprocess.run([FF, "-i", v, "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True).stderr
if "input_i" in r:
    j = json.loads(r[r.rindex("{"):r.rindex("}") + 1]); print("LUFS", j["input_i"], "true peak", j["input_tp"])
else: print("no audio")
h, m, s = dur[0].split(":"); D = int(h) * 3600 + int(m) * 60 + float(s); n = 16; W, H = 270, 480
S = Image.new("RGB", (8 * W, 2 * (H + 22)), "white"); d = ImageDraw.Draw(S)
for i in range(n):
    t = D * (i + .5) / n; p = f"{sheet}.tmp.jpg"
    subprocess.run([FF, "-v", "error", "-y", "-ss", f"{t:.2f}", "-i", v, "-frames:v", "1", "-q:v", "3", p])
    x, y = (i % 8) * W, (i // 8) * (H + 22); S.paste(Image.open(p).resize((W, H)), (x, y)); d.text((x + 4, y + H + 4), f"{t:.1f}s", fill="black")
S.save(sheet, quality=85); import os; os.remove(f"{sheet}.tmp.jpg"); print("sheet", sheet)
