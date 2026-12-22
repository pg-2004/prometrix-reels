"""Voice-over for The Gist: The Art of War. ElevenLabs v3, English, stability 0, billed via CAST credit_service.
Lines are read from SCRIPT.md (numbered lines; **Q (...):** markers and *italics* stripped).
  python vo.py <voice> [n ...] [--n 2]   -> out/vo/<voice>_<n>_<take>.mp3, alignment in vo.json
Run with CAST's venv python (needs its services)."""
import asyncio, base64, json, os, re, sys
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
VOICES = {"george": "JBFqnCBsd6RMkjVDRZzb", "brian": "nPczCjzI2devNBz1zQrb"}


def lines():
    out = {}
    for m in re.finditer(r"^(\d+)\. (.+)$", (HERE / "SCRIPT.md").read_text(encoding="utf-8"), re.M):
        t = re.sub(r"\*\*Q \([^)]*\):\*\*\s*", "", m.group(2)); t = t.replace("*", "").strip()
        out[m.group(1)] = t
    return out


LINES = lines()


def log(key, entry):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    d.setdefault(key, []).append(entry); LOG.write_text(json.dumps(d, indent=1, ensure_ascii=False), encoding="utf-8")


def have(key):
    d = json.loads(LOG.read_text(encoding="utf-8")) if LOG.exists() else {}
    return len(d.get(key, []))


async def take(c, voice, key, n):
    text = LINES[key]
    for attempt in range(3):
        r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[voice]}/with-timestamps", params={"output_format": "mp3_44100_128"},
                         headers=_get_headers(), timeout=180,
                         json={"text": text, "model_id": "eleven_v3", "language_code": "en",
                               "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
        if r.status_code < 400: break
        print("ELEVEN", r.status_code, r.text[:300], flush=True)
        if r.status_code not in (429, 500, 502, 503): sys.exit(1)
        await asyncio.sleep(5)
    else: sys.exit(1)
    d = r.json(); p = VOD / f"{voice}_{key}_{n}.mp3"; p.write_bytes(base64.b64decode(d["audio_base64"]))
    await credit_service.record_tts(model_name="eleven_v3", tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": PID, "voice": voice})
    log(f"{voice}_{key}", {"n": n, "file": p.name, "text": text, "alignment": d.get("alignment")}); print(p.name, len(text), flush=True)


async def main(voice, keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys or list(LINES):
            h = have(f"{voice}_{k}")
            for n in range(h + 1, h + 1 + takes): await take(c, voice, k, n)


if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
