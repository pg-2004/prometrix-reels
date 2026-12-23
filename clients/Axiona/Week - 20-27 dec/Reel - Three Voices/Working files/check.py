"""Transcribe each take on its own with Gemini and judge it.  python check.py <mp3>...
Prints the transcript, problems, scores, and the take's length (to the last voiced moment, from the alignment)."""
import json, os, sys, base64
from pathlib import Path
from dotenv import load_dotenv
import httpx
from cast_paths import BACKEND
load_dotenv(BACKEND / ".env")
KEY = os.environ["GEMINI_API_KEY"]
HERE = Path(__file__).parent
ASK = """One line of an English voice-over for a premium Instagram reel for a workforce-management company (manpower staffing,
payroll, compliance) speaking to Indian business owners and operations heads. The tone wanted: royal, premium, calm authority.
Script: {script}
(Words in [square brackets] are performance cues and must NOT be spoken. "Axiona" is the brand, said "ak-see-OH-na".)
Return JSON only: {{"transcript": "...", "missing_or_wrong_words": [], "cue_read_aloud": false, "brand_said_as": "",
"clarity_1to10": 0, "naturalness_1to10": 0, "premium_1to10": 0, "indian_accent": true, "rushed": false, "emotion": "what feeling comes across",
"notes": "one short sentence"}}"""
log = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
for f in sys.argv[1:]:
    p = Path(f); key = p.stem.rsplit("_", 1)[0]; e = next(t for t in log[key] if t["file"] == p.name)
    ends = (e.get("alignment") or {}).get("character_end_times_seconds") or [0]
    r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=180,
                   json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}},
                                                 {"text": ASK.format(script=e["text"])}]}],
                         "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    r.raise_for_status()
    j = json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"])
    print(p.stem, f"{ends[-1]:.2f}s", json.dumps(j, ensure_ascii=False), flush=True)
