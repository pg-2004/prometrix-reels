"""Ask Gemini 2.5 Pro about a clip's sound (and picture).  python describe.py <mp4> "<question>" """
import base64, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env"); KEY = os.environ["GEMINI_API_KEY"]
p = Path(sys.argv[1])
r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": KEY}, timeout=300,
               json={"contents": [{"parts": [{"inline_data": {"mime_type": "video/mp4", "data": base64.b64encode(p.read_bytes()).decode()}},
                                             {"text": sys.argv[2]}]}], "generationConfig": {"temperature": 0}})
r.raise_for_status(); print(p.name, "->", r.json()["candidates"][0]["content"]["parts"][0]["text"], flush=True)
