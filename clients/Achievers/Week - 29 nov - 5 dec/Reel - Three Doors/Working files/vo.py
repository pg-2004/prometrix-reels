"""Voices for the Three Doors reel. Narrator: Sarvam bulbul:v3 "priya" at pace 1.1 (the clear voice from Ghar Wali Lines).
Relatives (off-screen, the hook): ElevenLabs v3 library Hindi voices. Every call is reported through credit_service.
  python vo.py rel [key...] [--n 2]     -> out/vo/<key>_<n>.mp3
  python vo.py nar [key...] [--n 2]     -> out/vo/<key>_<n>.mp3"""
import asyncio, base64, json, os, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None

REL = {   # key: (voice id, text)
    "dad": ("zT03pEAEi0VHKciJODfn", "[firmly] Science लो! Doctor बनना है।"),                  # Raju - Clear, Natural and Warm
    "mom": ("C2S5J6WvmHnrQWjUu6Rg", "[insistent] अरे नहीं, Commerce… safe है।"),              # Kanika - Warm, Expressive
    "dadaji": ("xZp4zaaBzoWhWxxrcAij", "[dismissive] Arts में क्या रखा है?"),                  # Danish Khan - Calm, Clear
}
NAR = {
    "n1": "दसवीं के बाद… तीन रास्ते।",
    "n2": "सलाह सब देते हैं… पर चुनने का आधार? किसी के पास नहीं।",
    "n3": "राइटस्टेप एडवाइज़र्स में, पहले career assessment… फिर counsellor से बात।",
    "n4": "ताकि आपकी stream का एक आधार हो।",
    "n5": "राइटस्टेप एडवाइज़र्स. आज ही session book कीजिए।",
}


def log(key, n, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append({"n": n, **entry}); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def have(key):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    return len(d.get(key, []))


async def rel(c, key, n):
    voice, text = REL[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{voice}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180,
                     json={"text": text, "model_id": "eleven_v3", "language_code": "hi", "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": key})
    log(key, n, {"file": p.name, "text": text, "alignment": d.get("alignment")}); print(key, n, p.name, flush=True)


async def nar(c, key, n, pace=1.1):
    text = NAR[key]
    r = await c.post("https://api.sarvam.ai/text-to-speech", timeout=120,
                     headers={"api-subscription-key": os.environ["SARVAM_API_KEY"], "Content-Type": "application/json"},
                     json={"text": text, "target_language_code": "hi-IN", "speaker": "priya", "model": "bulbul:v3",
                           "output_audio_codec": "mp3", "speech_sample_rate": "44100", "pace": pace})
    if r.status_code >= 400: print("SARVAM", r.status_code, r.text[:300]); sys.exit(1)
    p = VOD / f"{key}_{n}.mp3"; p.write_bytes(base64.b64decode(r.json()["audios"][0]))
    await credit_service.record_tts(model_name="bulbul:v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": "priya"})
    log(key, n, {"file": p.name, "text": text, "pace": pace}); print(key, n, p.name, flush=True)


async def main(kind, keys, takes):
    fn, table = (rel, REL) if kind == "rel" else (nar, NAR)
    async with httpx.AsyncClient() as c:
        for k in keys or list(table):
            h = have(k)
            for n in range(h + 1, h + 1 + takes): await fn(c, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
