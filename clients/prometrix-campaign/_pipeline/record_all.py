"""Record the real ChatGPT answer for each remaining Skin & aesthetic locality, one after another.
Run with the Playwright env:  python record_all.py            (all)   |   python record_all.py "Hauz Khas" ...
Writes clients/prometrix-campaign/AI Test clip - Skin - <Locality>/Working files/rec/ (frames, answer.txt ...)."""
import shutil, subprocess, sys, time, pathlib
import health
from cohort import C, LOCS, folder
HERE = pathlib.Path(__file__).parent
for loc in (sys.argv[1:] or LOCS):
    out = HERE.parent / folder(loc) / "Working files" / "rec"
    if (out / "answer.txt").exists():
        print("skip", loc); continue
    for attempt in range(1, 4):
        out.mkdir(parents=True, exist_ok=True)
        t = time.time()
        r = subprocess.run([sys.executable, str(HERE / "record_chatgpt.py"), C["prompt"].format(loc=loc), str(out)])
        print(loc, "exit", r.returncode, int(time.time() - t), "s", flush=True)
        ok = r.returncode == 0 and (out / "answer.txt").exists() and not health.bad(str(out))
        if ok:
            break
        print("BAD RECORDING (page layout collapsed or no answer), attempt", attempt, loc, flush=True)
        shutil.rmtree(out, ignore_errors=True)
        time.sleep(20)
    time.sleep(20)
