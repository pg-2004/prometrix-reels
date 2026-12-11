"""Voice-over for the KreoDental explainer (16:9). ElevenLabs v3, English, stability 0 (Creative), reported via credit_service.
  python vo.py <voice> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json"""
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

VOICES = {"nivaan": "UksqaCE9jifDW7sC50OM", "kanika": "C2S5J6WvmHnrQWjUu6Rg"}
LINES = {
    "n1": "[warmly] At Kreo Health, we build AI that doesn't just think... [short pause] it acts.",
    "n2": "And one of them... was made just for dentists. [short pause] Kreo Dental.",
    "n3": "[with quiet pride] Now... run your whole practice... [short pause] by voice.",
    "n4": "A new patient walks in. Your front desk just says it... once.",
    "r1": "Rohan Khanna, forty-one, male. Phone, nine eight one zero one, five five seven eight two. Pain in the lower right back tooth, three days. Book him today, quarter past twelve, with Doctor Neha.",
    "n5": "[amazed] And the whole form... fills itself. Registered. Zero typing.",
    "n6": "In the chair, the doctor simply talks to the patient... [short pause] and Kreo Dental writes the record.",
    "n7": "The notes. The diagnosis. The teeth, marked on the chart. Even the treatment plan... priced.",
    "n8": "[warmly] So your hands stay where they belong... with your patient.",
    "n9": "At the front desk, the bill is already made. [short pause] One tap... and it's paid.",
    "n10": "The bill and the prescription reach the patient on WhatsApp. [short pause] Reminders go out... on their own.",
    "n11": "[warmly] And one message brings back every patient who is due for a check-up.",
    "n12": "[warmly] And the phone? [short pause] It's covered too. The Voice Agent picks up, books the visit... and writes it all down.",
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
                     json={"text": text, "model_id": "eleven_v3", "language_code": "en",
                           "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:300]); sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "text": text, "alignment": d.get("alignment")}); print(p.name, flush=True)


async def main(voice, keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = have(f"{voice}_{k}")
            for n in range(h + 1, h + 1 + takes): await take(c, voice, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
