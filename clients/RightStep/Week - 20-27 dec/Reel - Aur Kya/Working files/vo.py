"""Voices for the "aur kya?" reel. Narrator: Sarvam bulbul:v3 "priya", pace 1.1 (RightStep's narrator, playbook/voices.md).
Comparison: ElevenLabs v3 Jeevan (male). Every call is recorded through credit_service.
  python vo.py nar [key...] [--n 2]     -> out/vo/<key>_<n>.mp3
  python vo.py jee [key...] [--n 2]     -> out/vo/jee_<key>_<n>.mp3"""
import asyncio, base64, json, os, sys
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "d:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
JEEVAN = "kgtHcFiFHhJ3FFuaGsN7"

NAR = {
    "n1": "Doctor… Engineer… सी.ए.… और क्या?",
    "n1c": "Doctor, Engineer, सी.ए., और क्या?",
    "w1": "Doctor…", "w2": "Engineer…", "w3": "सी.ए.…", "w4": "और क्या?",
    "n2": "ज़्यादातर students की list, यहीं रुक जाती है।",
    "n3": "जबकि असल में, बीस career clusters हैं… एक सौ साठ से ज़्यादा career paths… और तीन हज़ार से ज़्यादा occupations।",
    "n4": "इनमें से आपके लिए कौन-सा सही है?",
    "n5": "राइट स्टेप के साथ, अपना career assessment आज ही start कीजिए।",
}
JEE_TAG = {"n1": "[curious]", "n2": "[softly]"}


def log(key, n, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append({"n": n, **entry}); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def have(key):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    return len(d.get(key, []))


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


async def jee(c, key, n):
    text = f"{JEE_TAG.get(key, '')} {NAR[key]}".strip(); lk = f"jee_{key}"
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{JEEVAN}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180,
                     json={"text": text, "model_id": "eleven_v3", "language_code": "hi", "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{lk}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": "jeevan"})
    log(lk, n, {"file": p.name, "text": text, "alignment": d.get("alignment")}); print(lk, n, p.name, flush=True)


async def main(kind, keys, takes):
    fn = nar if kind == "nar" else jee
    async with httpx.AsyncClient() as c:
        for k in keys or list(NAR):
            lk = k if kind == "nar" else f"jee_{k}"; h = have(lk)
            for n in range(h + 1, h + 1 + takes): await fn(c, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
