"""Make every Dental clip's music 75 % quieter than the first Dental batch (owner, 19 Dec 2026): a file still near -26 LUFS
(music at 25 %) gets volume=0.25 on its audio (picture untouched). Files already near -38 LUFS are left alone, so it is safe to re-run.
  python fix_music.py [Cohort folder token, default Dental]"""
import re, subprocess, sys, os
from pathlib import Path
FF = "D:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
tok = sys.argv[1] if len(sys.argv) > 1 else "Dental"
for v in sorted(Path(__file__).parent.parent.glob(f"AI Test clip - {tok} - */AI Test v3 - *.mp4")):
    a = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(v), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = float(re.findall(r"I:\s+(-?[\d.]+) LUFS", a)[-1])
    if lufs > -31:
        tmp = v.with_name("tmp_" + v.name)
        subprocess.run([FF, "-loglevel", "error", "-y", "-i", str(v), "-c:v", "copy", "-af", "volume=0.25", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", str(tmp)], check=True)
        os.replace(tmp, v); print("lowered", v.parent.name, lufs, "->", end=" ")
        a = subprocess.run([FF, "-hide_banner", "-nostats", "-i", str(v), "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
        print(re.findall(r"I:\s+(-?[\d.]+) LUFS", a)[-1])
    else:
        print("already quiet", v.parent.name, lufs)
