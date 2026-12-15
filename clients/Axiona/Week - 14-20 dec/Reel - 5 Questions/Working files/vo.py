"""Voice-over for the Axiona "5 questions" reel. ElevenLabs v3, English, Ishan, stability 0, reported via credit_service.
  python vo.py ishan [key...] [--n 2]   -> out/vo/ishan_<key>_<n>.mp3, alignment in vo.json
Never run two of these at once: they share vo.json."""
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
VOICES = {"ishan": "N09NFwYJJG9VSSgdLQbT", "leo": "TNHbwIMY5QmLqZdvjhNn"}
LINES = {
    "h": "[excited] Five questions doctors ask us before starting their career in the Gulf... answered fast!",
    "q1": "Can I start while I'm still working in India?",
    "a1": "Yes! Documents, verification and exam prep can all start from India.",
    "q2": "Do I need an exam for every country?",
    "a2": "Each authority sets its own exam, and some profiles are exempt.",
    "q3": "How long does verification take?",
    "a3": "It depends on your documents and the authority. We track yours.",
    "q4": "Which title do I apply for?",
    "a4": "Your degree and years of experience decide, and the rules differ by authority.",
    "q5": "Can I move between emirates later?",
    "a5": "Often, yes. But a new authority can mean a new licence.",
    "close": "[excited] Not sure where you stand? Book a free eligibility check with Axiona Healthcare on WhatsApp!",
}
if (HERE / "lines_override.json").exists(): LINES.update(json.loads((HERE / "lines_override.json").read_text(encoding="utf-8")))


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
                     json={"text": text, "model_id": "eleven_v3", "language_code": "en",
                           "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "text": text, "chars": len(text), "alignment": d.get("alignment")}); print(p.name, flush=True)


async def main(voice, keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = have(f"{voice}_{k}")
            for n in range(h + 1, h + 1 + takes): await take(c, voice, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
