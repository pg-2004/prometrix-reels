"""Turns a clip's own speech into Dr Pradhan's or Piyush's cloned voice with ElevenLabs speech-to-speech, keeping the timing exactly,
so the lips Omni made still match. Logged through credit_service like the other voice calls.
  python sts.py <in.wav> <out_prefix> <pradhan|piyush> "<the spoken line>" [--n 2] [--keep-noise]   -> out/vo/<out_prefix>_<n>.mp3"""
import asyncio, json, os, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"
STATE = json.loads((HERE / "state.json").read_text()); PID = STATE["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
MODEL = "eleven_multilingual_sts_v2"


async def main(src, prefix, who, line, n, clean):
    VOD.mkdir(parents=True, exist_ok=True); voice = STATE["voices"][who]
    headers = {k: v for k, v in _get_headers().items() if k.lower() != "content-type"}
    async with httpx.AsyncClient(timeout=300) as c:
        for i in range(1, n + 1):
            r = await c.post(f"{ELEVENLABS_BASE_URL}/speech-to-speech/{voice}", params={"output_format": "mp3_44100_192"}, headers=headers,
                             data={"model_id": MODEL, "remove_background_noise": clean,
                                   "voice_settings": json.dumps({"stability": 0.5, "similarity_boost": 0.9, "style": 0.0, "use_speaker_boost": True})},
                             files={"audio": (Path(src).name, Path(src).read_bytes(), "audio/wav")})
            if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
            out = VOD / f"{prefix}_{i}.mp3"; out.write_bytes(r.content)
            await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(line),
                                            endpoint="/reel-lab/assets/voiceover (speech-to-speech)", metadata={"project_id": PID, "voice": who})
            print(out.name, len(r.content), flush=True)


if __name__ == "__main__":
    a = sys.argv[1:]; n = 2
    # --keep-noise: leaves laughs and breaths in; compare both on one clip before doing the rest
    clean = "false" if "--keep-noise" in a else "true"; a = [x for x in a if x != "--keep-noise"]
    if "--n" in a: k = a.index("--n"); n = int(a[k + 1]); a = a[:k] + a[k + 2:]
    asyncio.run(main(a[0], a[1], a[2], a[3], n, clean))
