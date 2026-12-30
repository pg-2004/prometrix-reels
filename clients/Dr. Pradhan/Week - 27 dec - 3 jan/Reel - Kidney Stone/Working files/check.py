"""Transcribe each Hindi take on its own with Gemini and judge it.  python check.py <mp3>..."""
import base64, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]; HERE = Path(__file__).parent
ASK = """One line of a Hindi voice-over for an Instagram reel by a robotic cancer surgeon (urologist) in Delhi NCR.
The speaker is either the doctor (calm, reassuring) or a worried father of about 60 asking a question.
Script (Devanagari): {script}
(Words in [square brackets] are performance cues and must NOT be spoken.)
Return JSON only: {{"transcript_devanagari": "...", "missing_or_wrong_words": [], "cue_read_aloud": false,
"clarity_1to10": 0, "naturalness_1to10": 0, "native_hindi_1to10": 0, "sounds_age": "e.g. 30s/60s", "sounds_scared_or_worried_1to10": 0, "ends_like_a_real_question": true, "sounds_like_acting_or_reading": false, "rushed": false, "notes": "one short sentence"}}"""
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
