"""Word timings for a voice take by ElevenLabs forced alignment (the known script matched to the audio).
  python align.py <take stem> "<script>"   -> out/vo/<stem>.words.json  [{"text", "start", "end"}]
Not reported through credit_service (alignment is billed by ElevenLabs like a short transcription)."""
import json, sys
from pathlib import Path
import httpx
from cast_paths import BACKEND
sys.path.insert(0, str(BACKEND))
from dotenv import load_dotenv
load_dotenv(BACKEND / ".env")
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers   # noqa: E402

HERE = Path(__file__).parent
stem, text = sys.argv[1], sys.argv[2]
f = HERE / "out" / "vo" / f"{stem}.mp3"
headers = {k: v for k, v in _get_headers().items() if k.lower() != "content-type"}
r = httpx.post(f"{ELEVENLABS_BASE_URL}/forced-alignment", headers=headers, timeout=300,
               files={"file": (f.name, f.read_bytes(), "audio/mpeg")}, data={"text": text})
if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:400]); sys.exit(1)
words = [{"text": w["text"], "start": round(w["start"], 3), "end": round(w["end"], 3)} for w in r.json()["words"] if w["text"].strip()]
(HERE / "out" / "vo" / f"{stem}.words.json").write_text(json.dumps(words, indent=1), encoding="utf-8")
print(stem, " ".join(f'{w["text"]}@{w["start"]:.2f}' for w in words))
