"""Word check for Indian-language voice takes with Sarvam speech-to-text (saarika), one file per request.
Whisper is weak on Malayalam and other Indic scripts; Sarvam is built for them. Uses CAST's SARVAM_API_KEY (never printed).
  backend/venv/Scripts/python.exe stt_sarvam.py [--lang ml-IN] file1.mp3 ...      (files under 30 s)"""
import sys
from pathlib import Path
import httpx
from dotenv import dotenv_values
import os
ENV = dotenv_values(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend") + "/.env")   # set CAST_BACKEND if CAST lives elsewhere
KEY = (ENV.get("SARVAM_API_KEY") or "").strip(); BASE = (ENV.get("SARVAM_API_BASE_URL") or "https://api.sarvam.ai").strip().rstrip("/")
args = sys.argv[1:]; lang = "ml-IN"; model = "saarika:v2.5"
if "--lang" in args: i = args.index("--lang"); lang = args[i + 1]; args = args[:i] + args[i + 2:]
if "--model" in args: i = args.index("--model"); model = args[i + 1]; args = args[:i] + args[i + 2:]
with httpx.Client(timeout=120) as c:
    for f in args:
        p = Path(f)
        r = c.post(f"{BASE}/speech-to-text", headers={"api-subscription-key": KEY},
                   files={"file": (p.name, p.read_bytes(), "audio/wav" if p.suffix == ".wav" else "audio/mpeg")},
                   data={"model": model, "language_code": lang})
        if r.status_code >= 400: print(f"== {p.name}: HTTP {r.status_code} {r.text[:300]}"); continue
        print(f"== {p.name}: {r.json().get('transcript', '')}", flush=True)
