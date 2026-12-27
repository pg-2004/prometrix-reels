"""Suno music for the Jugaadu Lal cartoon reel via the bridge CAST uses (key from CAST backend/.env, never printed).  python music.py"""
import time, json, os, httpx
from pathlib import Path
from dotenv import dotenv_values
E = dotenv_values(Path(os.environ.get("CAST_BACKEND", "D:/My Agent/CAST/backend")) / ".env")
base = E["SUNO_API_BASE_URL"].rstrip("/"); key = E["SUNO_API_KEY"]; model = E["SUNO_MODEL"]
import sys
TAG = sys.argv[1] if len(sys.argv) > 1 else ""
PROMPTS = {"": ("Playful silly cartoon comedy instrumental, like a classic animated TV slapstick show: bouncy pizzicato strings, bassoon and tuba oom-pah bass, "
                "xylophone runs, light snare brushes, mischievous and cheeky, fast tempo around 130 bpm, starts immediately with no intro, no vocals, no singing."),
           "warm_": ("Warm magical hopeful cartoon instrumental, like the moment a kind helper arrives in an animated film: soft glockenspiel and celesta sparkles, "
                     "warm strings, gentle plucked guitar, light bouncy rhythm building into a happy uplifting melody, 105 bpm, starts softly right away, no vocals, no singing.")}
PROMPT = PROMPTS[TAG]
H = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
out = Path("out"); out.mkdir(exist_ok=True)
with httpx.Client(timeout=120) as c:
    r = c.post(f"{base}/api/v1/generate", json={"prompt": PROMPT, "model": model, "instrumental": True, "customMode": False, "callBackUrl": "http://localhost/suno-callback"}, headers=H); r.raise_for_status()
    print("submit", r.status_code, r.text[:300], flush=True); tid = (r.json().get("data") or {}).get("taskId"); print("task", tid, flush=True)
    if not tid: raise SystemExit("no task id")
    for _ in range(60):
        d = (c.get(f"{base}/api/v1/generate/record-info", params={"taskId": tid}, headers=H).json().get("data") or {})
        st = str(d.get("status") or "").upper(); print(st, json.dumps({k: v for k, v in d.items() if k != "response"})[:300], flush=True)
        if st in ("SUCCESS", "COMPLETE", "COMPLETED"):
            items = (d.get("response") or {}).get("sunoData") or []
            for i, it in enumerate(items):
                u = it.get("audioUrl") or it.get("audio_url")
                if u: (out / f"{TAG}music_{i+1}.mp3").write_bytes(c.get(u, timeout=300, follow_redirects=True).content); print("saved", f"{TAG}music_{i+1}.mp3", it.get("duration"))
            break
        if st in ("FAILED", "ERROR", "CANCELLED"): raise SystemExit("suno failed")
        time.sleep(8)
