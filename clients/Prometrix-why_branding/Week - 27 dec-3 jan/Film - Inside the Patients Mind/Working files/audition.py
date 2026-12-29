"""Leader-voice audition (owner feedback 28 Dec: "powerful, impactful leader voice, so natural it sounds human").
Same ~35 s passage (intro + first 3 lines of principle 1, word for word) for each voice.
  python audition.py [name...] [--model v2|v3]  -> out/audition/<name>_<model>.mp3 ; billed via credit_service"""
import asyncio, base64, json, os, sys
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402
HERE = Path(__file__).parent; OUT = HERE / "out" / "audition"; OUT.mkdir(parents=True, exist_ok=True)
PID = json.loads((HERE / "state.json").read_text())["project_id"]; TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICES = {
    "shrey": "x3gYeuNB0kLLYxOZsaSh",        # Indian, deep and engaging (113M chars/yr)
    "vishal": "mns5K1FhCnNocEbmYxhJ",       # Indian, deep, smart, authoritative (corporate)
    "kishan": "37frHvUllvzviJDpT2Qa",       # Indian, strong, deep, confident
    "prashant": "XWBnHn9U9jH8OYZ1nfdO",     # Indian, warm, calm, confident
    "jim_exec": "tXxkePQsw0G69D8VeDzp",     # British C-suite baritone ("not a radio voice, a real one")
    "brad": "d7KZ4gJXiEWKJV0PMsGG",         # American, confident, calm, commanding
    "matt": "0aXOy31Cjamp6gJcyqYu",         # American, deep authoritative narrator
    "riya": "vYENaCJHl4vFKNDYPr8y",         # Indian woman, confident and clear (456M chars/yr)
    "nivaan": "UksqaCE9jifDW7sC50OM",       # baseline (sample v1)
}
S = json.loads((HERE / "script_lines.json").read_text(encoding="utf-8"))
p1 = S["s1"]["vo"].split("Did this")[0].strip()
TEXT = (S["s0"]["vo"] + " " + p1).replace("\u2019", "'")
SET = {"v2": ("eleven_multilingual_v2", {"stability": 0.45, "similarity_boost": 0.8, "style": 0.25, "use_speaker_boost": True}, TEXT),
       "v3": ("eleven_v3", {"stability": 0.5, "similarity_boost": 0.8}, TEXT)}

async def main(names, model):
    mid, vs, text = SET[model]
    async with httpx.AsyncClient() as c:
        for n in names or list(VOICES):
            p = OUT / f"{n}_{model}.mp3"
            if p.exists(): print("have", p.name); continue
            body = {"text": text, "model_id": mid, "voice_settings": vs}
            if model == "v3": body["language_code"] = "en"
            r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[n]}/with-timestamps", params={"output_format": "mp3_44100_128"}, headers=_get_headers(), timeout=300, json=body)
            if r.status_code >= 400: print(n, "ELEVEN", r.status_code, r.text[:200]); continue
            d = r.json(); p.write_bytes(base64.b64decode(d["audio_base64"]))
            cost = await credit_service.record_tts(model_name=mid, tenant_id=TENANT, characters=len(text), endpoint="/reel-lab/assets/voiceover (audition)", metadata={"project_id": PID, "voice": n})
            print(p.name, len(text), "chars", cost, flush=True)

if __name__ == "__main__":
    a = sys.argv[1:]; m = "v2"
    if "--model" in a: i = a.index("--model"); m = a[i + 1]; a = a[:i] + a[i + 2:]
    asyncio.run(main(a, m))
