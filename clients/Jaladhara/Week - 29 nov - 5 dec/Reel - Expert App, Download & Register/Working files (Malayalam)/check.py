"""Transcribe each Malayalam take on its own with Gemini and judge it (one file per request; side-by-side judging is too uniform).
  python check.py <mp3>... """
import base64, json, os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
load_dotenv("d:/My Agent/CAST/backend/.env")
KEY = os.environ["GEMINI_API_KEY"]; MODEL = "gemini-2.5-pro"
ASK = """This is one line of a Malayalam voice-over for a 'how to register in our app' Instagram reel for Kerala.
The script was:
{script}
(Words in [square brackets] are performance cues and must NOT be spoken.)
Return JSON only:
{{"transcript": "exactly what is said, Malayalam script, English words in Latin",
 "missing_or_wrong_words": ["..."], "cue_read_aloud": true/false,
 "native_malayalam_accent_1to10": n, "clarity_1to10": n, "naturalness_1to10": n,
 "brand_said_as": "how the app name sounds (Jaladhaara?)", "notes": "one short sentence on anything a Malayali listener would find odd"}}"""


def check(mp3, script):
    b = base64.b64encode(Path(mp3).read_bytes()).decode()
    r = httpx.post(f"https://generativelanguage.googleapis.com/v1beta/models/{MODEL}:generateContent", params={"key": KEY}, timeout=180,
                   json={"contents": [{"parts": [{"inline_data": {"mime_type": "audio/mpeg", "data": b}}, {"text": ASK.format(script=script)}]}],
                         "generationConfig": {"responseMimeType": "application/json", "temperature": 0}})
    r.raise_for_status()
    return json.loads(r.json()["candidates"][0]["content"]["parts"][0]["text"])


if __name__ == "__main__":
    sys.path.insert(0, str(Path(__file__).parent)); from vo import LINES
    vo = json.loads((Path(__file__).parent / "vo.json").read_text(encoding="utf-8")) if (Path(__file__).parent / "vo.json").exists() else {}
    for f in sys.argv[1:]:
        name = Path(f).stem; key = "hook" if name.startswith("aud_") else name.rsplit("_", 1)[0]
        script = next((t["text"] for t in vo.get(key, []) if t["file"] == Path(f).name), LINES[key])
        print(name, json.dumps(check(f, script), ensure_ascii=False), flush=True)
