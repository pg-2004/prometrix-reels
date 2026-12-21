"""Ask Gemini to transcribe one audio file against its script.  python checkaudio.py <mp3> "<script>" """
import base64, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]
p = Path(sys.argv[1])
ask = f"""An English voice-over line from an Instagram reel for KreoHealth and KreoPhysio (Kreo rhymes with Cleo, Physio said FIZ-ee-oh), a voice-first app for physiotherapy clinics. It should sound like a warm, human, emotional narrator, not a robot. Listen like a demanding ad director. Script: {sys.argv[2]}
Return JSON only: {{"transcript": "Latin letters", "missing_or_wrong_words": [], "brand_said_right": true, "emotion": "what feeling comes across", "voice": "female/male, one or more speakers", "clarity_1to10": 0, "naturalness_1to10": 0, "artifacts": "robotic, warble, noise? or none", "notes": ""}}"""
r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=180,
               json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(p.read_bytes()).decode()}}, {"text": ask}]}],
                     "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
r.raise_for_status(); print(p.name, r.json()["candidates"][0]["content"]["parts"][0]["text"].replace("\n", " "), flush=True)
