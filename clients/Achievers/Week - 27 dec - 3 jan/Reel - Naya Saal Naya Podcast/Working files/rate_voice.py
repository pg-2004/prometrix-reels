"""Rate a voice audition (energy, accuracy, naturalness) with Gemini.  python rate_voice.py <mp3>"""
import base64, sys, httpx, os
from pathlib import Path
from dotenv import load_dotenv
from cast_paths import BACKEND; load_dotenv(BACKEND / ".env")
p = Path(sys.argv[1])
ask = """Two Hindi lines from an Instagram reel host (a podcast studio ad). Script: "Naya saal aa raha hai! Is baar ka resolution kya hai?" then "Silver, Gold aur Platinum: teen packages, sirf nau sau ninyanve rupaye per hour se shuru."
The client wants an ENERGETIC, lively, upbeat young female host voice that still sounds like a real person, not a shouting TV ad.
Return JSON only: {"transcript": "", "wrong_words": [], "energy_1to10": 0, "naturalness_1to10": 0, "clarity_1to10": 0, "sounds_like": "age/accent/character in a few words", "artifacts": "none or describe", "verdict": "one short sentence"}"""
r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": os.environ["GEMINI_API_KEY"]}, timeout=180,
               json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}}, {"text": ask}]}],
                     "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
r.raise_for_status(); print(p.name, r.json()["candidates"][0]["content"]["parts"][0]["text"].replace("\n", " "), flush=True)
