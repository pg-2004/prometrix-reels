"""Ask Gemini whether a Hindi line sounds lisped.  python lisp_check.py <mp3> "<script>" """
import base64, sys, httpx, os
from pathlib import Path
from dotenv import load_dotenv
from cast_paths import BACKEND; load_dotenv(BACKEND / ".env")
p = Path(sys.argv[1])
ask = f"""A Hindi line from an Instagram reel. Script: {sys.argv[2]}
Listen closely to every 's' sound, especially the 's' at the start of "saal". Does the speaker sound like she has a lisp ('s' sounding like 'th' or a slushy/whistly 's')?
Return JSON only: {{"transcript": "", "wrong_words": [], "lisp": "none / slight / clear", "s_in_saal_clarity_1to10": 0, "all_s_sounds_clarity_1to10": 0, "energy_1to10": 0, "naturalness_1to10": 0, "notes": ""}}"""
r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": os.environ["GEMINI_API_KEY"]}, timeout=180,
               json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}}, {"text": ask}]}],
                     "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
r.raise_for_status(); print(p.name, r.json()["candidates"][0]["content"]["parts"][0]["text"].replace("\n", " "), flush=True)
