"""Record the real ChatGPT answer for each remaining Skin & aesthetic locality, one after another.
Run with the Playwright env:  python record_all.py            (all)   |   python record_all.py "Hauz Khas" ...
Writes clients/prometrix-campaign/AI Test clip - Skin - <Locality>/Working files/rec/ (frames, answer.txt ...)."""
import subprocess, sys, time, pathlib
HERE = pathlib.Path(__file__).parent
LOCS = ["Greater Kailash", "Green Park", "Hauz Khas", "Janakpuri", "Panchsheel Park", "Pitampura", "Punjabi Bagh",
        "Rajouri Garden", "Safdarjung Enclave", "Saket", "South Extension", "Vasant Vihar"]
for loc in (sys.argv[1:] or LOCS):
    out = HERE.parent / f"AI Test clip - Skin - {loc}" / "Working files" / "rec"
    if (out / "answer.txt").exists():
        print("skip", loc); continue
    out.mkdir(parents=True, exist_ok=True)
    t = time.time()
    r = subprocess.run([sys.executable, str(HERE / "record_chatgpt.py"), f"Who is the best dermatologist in {loc}, Delhi?", str(out)])
    print(loc, "exit", r.returncode, int(time.time() - t), "s", flush=True)
    time.sleep(20)
