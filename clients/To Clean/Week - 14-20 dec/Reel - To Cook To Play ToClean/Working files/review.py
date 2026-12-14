"""Asks Gemini to watch and listen to an export as a critic.  python review.py <mp4>"""
import base64, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]; f = Path(sys.argv[1])
ASK = """This is part of a 9:16 Instagram reel for an Indian home-cleaning brand, ToClean. Watch it with sound. Answer briefly and only with what you actually see and hear:
1. Transcribe the voice with times. Is any word hard to hear over the music or sound effects? 2. Describe the music and each sound effect with times. Anything harsh, odd, off-key, or a stray voice?
3. List any visual fault with its time (wrong hands, warping, cut-out edges, text that is hard to read, things that pop or jump). 4. What is the weakest moment, and why?"""
r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=300, json={"contents": [{"parts": [{"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(f.read_bytes()).decode()}}, {"text": ASK}]}], "generationConfig": {"temperature": 0}})
r.raise_for_status(); print(r.json()["candidates"][0]["content"]["parts"][0]["text"])
