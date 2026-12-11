"""Write vo_pick.json from the chosen takes: asset id, length and the word marks the timeline hangs on.
A word after a pause or punctuation snaps to the nearest speech onset (within 0.5 s), because the voice service's times drift
after pauses; a word mid-phrase keeps the service's time, moved forward only if it lands in a breath.
  python pick.py hook=1 download=2 ..."""
import json, subprocess, sys
from pathlib import Path
import numpy as np
HERE = Path(__file__).parent; VO = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
MARKS = {   # mark name -> the text it starts at (searched in order through the line); Tamil lines
    "hook": {"groundwater": "groundwater", "so": "அப்போ", "jala": "ஜலதாரா"},
    "download": {"name": "ஜலதாரா Survey", "tap": "install", "install": "install", "open": "open"},
    "location": {"allow": "allow", "so": "அப்போதான்", "experts": "experts"},
    "login": {"mobile": "mobile", "get": "verification", "verification": "verification", "login": "login"},
    "profile": {"name": "பேரை", "then": "அப்புறம்", "complete": "Complete"},
    "agree": {"agreement": "agreement", "tick": "tick", "then": "அப்புறம்", "iagree": "I Agree"},
    "home": {"thats": "அவ்வளவுதான்", "agri": "விவசாயம்", "house": "வீடு", "comm": "commercial", "ind": "industrial", "now": "எதுவா", "here": "இனிமே", "book": "book"},
    "notice": {"survey": "Survey", "date": "டிசம்பர்"},
    "cta": {"download": "download", "jala": "ஜலதாரா"},
}
OVERRIDES = {   # (take file, mark) -> seconds, where the voice service's time is plainly off against the speech runs
    ("profile_1.mp3", "complete"): 2.08,   # it gives அப்புறம் 0.13 s and 'Complete' at 1.75; the audio has அப்புறம் 1.60-1.98, 'Complete' from 2.08
}
def loud(f):
    x = np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-i", str(HERE / "out" / "vo" / f), "-ac", "1", "-ar", "16000", "-f", "f32le", "-"],
                                     capture_output=True, check=True).stdout, np.float32)
    return np.array([20 * np.log10(np.sqrt(np.mean(x[i:i + 160] ** 2)) + 1e-9) for i in range(0, len(x) - 160, 160)])   # 10 ms
out = {}
for arg in sys.argv[1:]:
    key, n = arg.split("="); t = VO[key][int(n) - 1]; al = t["alignment"]; text = "".join(al["characters"]); db = loud(t["file"])
    marks, pos = {}, 0
    for name, s in MARKS[key].items():
        i = text.index(s, pos); pos = i; at = al["character_start_times_seconds"][i]; k = int(at * 100)
        before = text[:i].rstrip()[-1:] if text[:i].strip() else ""
        onsets = [j for j in range(5, len(db)) if db[j] > -45 and (db[j - 5:j] <= -45).all()]
        near = [j / 100 for j in onsets if abs(j / 100 - at) <= 0.5]
        if before in "…?!,—.]" and near: marks[name] = round(min(near, key=lambda o: abs(o - at)), 2)   # after a pause: where speech starts
        else:
            while k < len(db) and db[k] < -45: k += 1              # mid-phrase but landing in a breath: wait for the voice
            marks[name] = round(max(at, k / 100), 2)
    for name in marks:
        if (t["file"], name) in OVERRIDES: marks[name] = OVERRIDES[(t["file"], name)]
    out[key] = {"id": t["id"], "seconds": t["seconds"], "take": t["file"], "marks": marks}
    print(key, t["file"], t["seconds"], marks)
(HERE / "vo_pick.json").write_text(json.dumps(out, indent=1, ensure_ascii=False), encoding="utf-8")
