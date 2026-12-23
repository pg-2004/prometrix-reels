"""Per presenter clip: sound -> speech-to-speech stand-in voice (1 take) -> Gemini word check -> speech segments + a contact sheet.
  python proc.py <clip_key> "<expected words>"     (e.g. p2)"""
import base64, json, os, subprocess, sys
from pathlib import Path
import httpx
from dotenv import load_dotenv
from cast_paths import BACKEND, FFMPEG as FF
from speech import segments
load_dotenv(BACKEND / ".env")
HERE = Path(__file__).parent; OUT = HERE / "out"; PY = sys.executable
key, expected = sys.argv[1], sys.argv[2]
mp4 = OUT / f"{key}.mp4"; wav = OUT / f"{key}.wav"
subprocess.run([FF, "-v", "error", "-y", "-i", str(mp4), "-vn", "-ac", "1", "-ar", "44100", str(wav)], check=True)
subprocess.run([FF, "-v", "error", "-y", "-i", str(mp4), "-vf", "fps=1.5,scale=200:-1,tile=8x2", "-frames:v", "1", str(HERE / "qc" / f"{key}_sheet.jpg")])
VN = os.environ.get("STS_NAME", "riya"); take = OUT / "vo" / f"{key}_{VN}_1.mp3"
if not take.exists():
    subprocess.run([PY, str(HERE / "sts.py"), str(wav), f"{key}_{VN}", str(len(expected)), "--n", "1"], check=True)
ask = f"""A presenter line (speech-to-speech output). Expected: "{expected}"
"Axiona" should sound like "ak-see-OH-na". Return JSON only: {{"transcript": "", "words_wrong_or_missing": [], "brand_said_as": "", "glitches": "", "clarity_1to10": 0}}"""
for f in (take, ):
    r = httpx.post("https://generativelanguage.googleapis.com/v1beta/models/gemini-2.5-pro:generateContent", params={"key": os.environ["GEMINI_API_KEY"]},
                   timeout=180, json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": base64.b64encode(f.read_bytes()).decode()}},
                                                              {"text": ask}]}], "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    print(f.name, r.json()["candidates"][0]["content"]["parts"][0]["text"].replace("\n", " "))
segs, dur = segments(take)
print(f"{key} segments (dur {dur:.2f}):", segs)
