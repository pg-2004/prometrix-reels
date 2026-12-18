"""align -> timeline -> stage render -> CAST project + export, for each locality that has a recording and no WhatsApp file yet.
Run with the CAST venv python (has numpy, PIL, httpx); the stage render is run with the Playwright env."""
import subprocess, sys
from pathlib import Path
HERE = Path(__file__).parent
CAST_PY = "D:/My Agent/CAST/backend/venv/Scripts/python.exe"
PW_PY = "C:/Users/Admin/Desktop/CLIENT/_tools/pwenv/Scripts/python.exe"
LOCS = ["Greater Kailash", "Green Park", "Hauz Khas", "Janakpuri", "Panchsheel Park", "Pitampura", "Punjabi Bagh",
        "Rajouri Garden", "Safdarjung Enclave", "Saket", "South Extension", "Vasant Vihar"]
for loc in (sys.argv[1:] or LOCS):
    reel = HERE.parent / f"AI Test clip - Skin - {loc}"
    wf = reel / "Working files"
    if list(reel.glob("*WhatsApp*.mp4")):
        print("done already:", loc); continue
    if not (wf / "rec" / "answer.txt").exists():
        print("no recording yet:", loc); continue
    def run(cmd, cwd):
        r = subprocess.run(cmd, cwd=cwd); 
        if r.returncode: print("FAILED", loc, cmd[1:3], flush=True); return False
        return True
    print("==", loc, flush=True)
    ok = (run([CAST_PY, str(HERE / "align.py"), "rec"], wf)
          and run([CAST_PY, str(HERE / "timeline.py"), "rec", loc], wf)
          and run([PW_PY, str(HERE / "render.py"), "video", "rec", "plan_1080x1920.json", "out/stage_silent.mp4", "18"], wf)
          and run([CAST_PY, str(HERE / "cast_run.py"), loc], HERE))
    print("OK" if ok else "STOPPED", loc, flush=True)
