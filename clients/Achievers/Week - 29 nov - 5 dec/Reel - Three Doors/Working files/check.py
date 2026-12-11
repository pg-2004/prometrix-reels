"""Transcribe each take on its own with Gemini and judge it.  python check.py <mp3>..."""
import base64, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env")
KEY = os.environ["GEMINI_API_KEY"]
ASK = """One line of a Hindi (Hinglish) voice-over for an Indian Instagram reel about choosing a school stream after Class 10.
Script: {script}
(Words in [square brackets] are performance cues and must NOT be spoken; Devanagari राइटस्टेप एडवाइज़र्स = the brand "RightStep Advisors".)
Return JSON only: {{"transcript": "...", "missing_or_wrong_words": [], "cue_read_aloud": false, "clarity_1to10": 0,
"native_hindi_1to10": 0, "naturalness_1to10": 0, "emotion": "what feeling comes across", "notes": "one short sentence"}}"""
log = json.loads(Path("vo.json").read_text(encoding="utf-8"))
for f in sys.argv[1:]:
    p = Path(f); key = p.stem.rsplit("_", 1)[0]; script = next(t["text"] for t in log[key] if t["file"] == p.name)
    r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=180,
                   json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}},
                                                 {"text": ASK.format(script=script)}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    r.raise_for_status(); print(p.stem, json.dumps(json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"]), ensure_ascii=False), flush=True)
