"""ElevenLabs sound effects:  python sfxgen.py <name> <seconds> "<prompt>" -> sfx/el_<name>.mp3"""
import os, sys
from pathlib import Path
from dotenv import load_dotenv
import httpx
import cast_paths; load_dotenv(cast_paths.BACKEND / ".env")
name, sec, text = sys.argv[1], float(sys.argv[2]), sys.argv[3]
r = httpx.post("https://api.elevenlabs.io/v1/sound-generation", headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]}, timeout=180,
               params={"output_format": "mp3_44100_128"},
               json={"text": text, "duration_seconds": sec, "prompt_influence": 0.6, "model_id": "eleven_text_to_sound_v2"})
if r.status_code >= 400: print(r.status_code, r.text[:400]); sys.exit(1)
p = Path(__file__).parent / "sfx" / f"el_{name}.mp3"; p.write_bytes(r.content); print(p.name, len(r.content), r.headers.get("character-cost") or r.headers.get("x-character-count"))
