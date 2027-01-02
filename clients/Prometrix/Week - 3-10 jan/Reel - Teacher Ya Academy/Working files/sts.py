"""Turns a clip's own speech into one voice with ElevenLabs speech-to-speech, keeping the timing exactly, so Omni's lips still match.
so the lips Omni made still match. Logged through credit_service like the other voice calls.
  python sts.py <in.wav> <out_prefix> <chars> [--n 2] [--voice kanika|sia|riya]   -> out/vo/<out_prefix>_<n>.mp3
Ananya is an AI character, so a library voice is fine (no clone needed)."""
import asyncio, json, os, sys
from pathlib import Path
from cast_paths import BACKEND; sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICES = {"kanika": "C2S5J6WvmHnrQWjUu6Rg", "sia": "m8xuPUrPnV7Qel198nAA", "riya": "vYENaCJHl4vFKNDYPr8y"}
VOICE_NAME = "kanika"
MODEL = "eleven_multilingual_sts_v2"


async def main(src, prefix, chars, n):
    headers = {k: v for k, v in _get_headers().items() if k.lower() != "content-type"}
    async with httpx.AsyncClient(timeout=300) as c:
        for i in range(1, n + 1):
            r = await c.post(f"{ELEVENLABS_BASE_URL}/speech-to-speech/{VOICES[VOICE_NAME]}", params={"output_format": "mp3_44100_192"}, headers=headers,
                             data={"model_id": MODEL, "remove_background_noise": "true",
                                   "voice_settings": json.dumps({"stability": 0.5, "similarity_boost": 0.9, "style": 0.0, "use_speaker_boost": True})},
                             files={"audio": (Path(src).name, Path(src).read_bytes(), "audio/wav")})
            if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
            out = VOD / f"{prefix}_{i}.mp3"; out.write_bytes(r.content)
            await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=chars,
                                            endpoint="/reel-lab/assets/voiceover (speech-to-speech)", metadata={"project_id": PID, "voice": VOICE_NAME})
            print(out.name, len(r.content), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]; n = 2
    if "--voice" in a: k = a.index("--voice"); VOICE_NAME = a[k + 1]; a = a[:k] + a[k + 2:]
    if "--n" in a: k = a.index("--n"); n = int(a[k + 1]); a = a[:k] + a[k + 2:]
    asyncio.run(main(a[0], a[1], int(a[2]), n))
