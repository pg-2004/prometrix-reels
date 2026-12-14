"""Listens to voice takes one by one with Gemini and reports words, clarity and warmth.  python judge.py out/vo/*.mp3"""
import base64, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]; HERE = Path(__file__).parent
ASK = """One line of a Hinglish voice-over for an Instagram reel that welcomes Indian families to a home-cleaning brand called "ToClean" (said "to clean").
Script: {script}
(Words in [square brackets] are performance cues and must NOT be spoken.)
Return JSON only: {{"transcript": "", "missing_or_wrong_words": [], "cue_read_aloud": false, "brand_said_as": "", "clarity_1to10": 0, "naturalness_1to10": 0,
"warmth_1to10": 0, "energy_1to10": 0, "rushed": false, "too_slow": false, "notes": "one short sentence"}}"""
log = json.loads((HERE / "vo.json").read_text(encoding="utf-8"))
for f in sys.argv[1:]:
    p = Path(f); e = next(t for t in log[p.stem.rsplit("_", 1)[0]] if t["file"] == p.name)
    r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=180,
                   json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}}, {"text": ASK.format(script=e["text"])}]}],
                         "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    r.raise_for_status(); print(p.stem, json.dumps(json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"]), ensure_ascii=False), flush=True)
