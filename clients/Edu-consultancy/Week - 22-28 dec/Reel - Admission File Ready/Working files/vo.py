"""Voice lines for the Edu Consultancy "Is your admission file ready?" reel. ElevenLabs eleven_v3, English, calm (stability 0.5, no tags), logged via credit_service.
  python vo.py <voice> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json"""
import asyncio, base64, json, os, sys
from pathlib import Path
from cast_paths import BACKEND
sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None

VOICES = {"nivaan": "UksqaCE9jifDW7sC50OM", "kanika": "C2S5J6WvmHnrQWjUu6Rg",   # Nivaan A (male), Kanika (female), library
          "kanika_in": "C2S5J6WvmHnrQWjUu6Rg",                                    # Kanika read with language_code "hi": Indian accent on English text
          "vanishree": "TmPeb2hSxdVrThJLywkg"}                                    # Indian-English narrator (TCT)
LANG = {"kanika_in": "hi"}                                                         # default "en"
LINES = {
    "l1": "Admission season is coming. Is your file ready?",
    "l2": "First, your tenth and twelfth marksheets. Your tenth also proves your date of birth.",
    "l3": "Your transfer certificate.",
    "l4": "A migration certificate, if you're changing board or university.",
    "l5": "Your entrance scorecard, if your course needs one.",
    "l6": "A category or income certificate, if it applies to you.",
    "l7": "Your ID proof, and passport-size photos.",
    "l8": "Keep photocopies, and a scan on your phone.",
    "l9": "Every college asks for something slightly different.",
    "l10": "Not sure what yours needs? We'll guide you, free.",
}


def log(key, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append(entry); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def have(key):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    return len(d.get(key, []))


async def take(c, voice, key, n):
    text = LINES[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[voice]}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180,
                     json={"text": text, "model_id": "eleven_v3", "language_code": LANG.get(voice, "en"),
                           "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "text": text, "alignment": d.get("alignment")})
    ends = (d.get("alignment") or {}).get("character_end_times_seconds") or [0]
    print(p.name, f"{ends[-1]:.2f}s", flush=True)


async def main(voice, keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = have(f"{voice}_{k}")
            for n in range(h + 1, h + 1 + takes): await take(c, voice, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
