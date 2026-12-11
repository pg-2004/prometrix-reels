"""Blind sound identification with Gemini: python sndid.py <file> <start> <len> ..."""
import base64, json, os, subprocess, sys
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]
FF = "d:/My Agent/CAST/backend/venv/Lib/site-packages/imageio_ffmpeg/binaries/ffmpeg-win-x86_64-v7.1.exe"
ASK = """Listen carefully. Identify the sound source in this clip without guessing from context.
Return JSON only: {"top3_sources": ["most likely", "second", "third"], "confidence_top1_0to1": 0.0,
"has_pitched_whistle_tone": false, "describe": "one sentence on what it sounds like",
"would_an_indian_viewer_instantly_recognise_it_as_a_pressure_cooker_seeti_1to10": 0}"""
a = sys.argv[1:]
for i in range(0, len(a), 3):
    f, s, l = a[i], a[i + 1], a[i + 2]
    mp3 = subprocess.run([FF, "-v", "error", "-ss", s, "-t", l, "-i", f, "-ac", "1", "-f", "mp3", "-"], capture_output=True).stdout
    r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=180,
                   json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(mp3).decode()}}, {"text": ASK}]}],
                         "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    r.raise_for_status(); print(f, s, l, r.json()["candidates"][0]["content"]["parts"][0]["text"].replace("\n", " "), flush=True)
