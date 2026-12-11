"""Transcribe each Hindi take on its own with Gemini and judge it.  python check.py <mp3>..."""
import base64, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]; HERE = Path(__file__).parent
ASK = """One line of a Hinglish voice-over for an Instagram reel advertising a podcast studio for rent in Ghaziabad.
Speaker: either a young male home podcaster (excited, about to be interrupted) or the ad's narrator (warm, playful, natural Delhi Hinglish).
Script (Devanagari with English words in Latin): {script}
(Words in [square brackets] are performance cues and must NOT be spoken.)
Return JSON only: {{"transcript": "...", "missing_or_wrong_words": [], "cue_read_aloud": false,
"clarity_1to10": 0, "naturalness_1to10": 0, "native_hinglish_1to10": 0, "english_words_pronounced_well": true, "sounds_like_acting_or_reading": false, "rushed": false, "odd_artifacts": "none or describe", "notes": "one short sentence"}}"""
log = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
for f in sys.argv[1:]:
    p = Path(f); key = p.stem.rsplit("_", 1)[0]; e = next(t for t in log[key] if t["file"] == p.name)
    ends = (e.get("alignment") or {}).get("character_end_times_seconds") or [0]
    r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=180,
                   json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}},
                                                 {"text": ASK.format(script=e["text"])}]}],
                         "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    r.raise_for_status(); j = json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"])
    print(p.stem, f"{ends[-1]:.2f}s", json.dumps(j, ensure_ascii=False), flush=True)
