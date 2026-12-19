"""Voice-over for the Prometrix DM ad. ElevenLabs v3, Hindi (Devanagari) with English words in Latin, language_code hi,
stability 0.0, billed via credit_service to this reel's project.
  python vo.py <nivaan|kanika> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json"""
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

VOICES = {"nivaan": "UksqaCE9jifDW7sC50OM", "kanika": "C2S5J6WvmHnrQWjUu6Rg"}
# SCRIPT.md beats 1-3 (opening sample)
LINES = {
    "b1": "[warmly] आज आपका customer, आपको कहाँ ढूँढता है?",
    "b2": "[warmly] सबसे पहले, Google पे। हम आपकी Google Business Profile का audit करते हैं, regular posts डालते हैं, और ranking पे काम करते हैं।",
    "b3": "[warmly] फिर search। सही keywords, अच्छा content, और website का technical audit।",
    # beats 4-11 (full reel)
    "b4": "[warmly] और जब वो click करे, तो सामने एक साफ़, simple website हो। वो भी हम बनाते हैं।",
    "b5": "[warmly] Instagram पे reels, captions, hashtags। Planning से लेकर posting तक।",
    "b6": "[warmly] Facebook पे regular posts, सही time पे schedule किए हुए।",
    "b7": "[warmly] और podcast भी। Script से लेकर आवाज़ और editing तक।",
    "b8": "[warmly] और जब ज़्यादा लोगों तक पहुँचना हो, तो ads। वो भी हमारी team चलाती है।",
    "b9": "[warmly] हर महीने एक report। क्या हुआ, साफ़-साफ़।",
    "b10": "[warmly] आपको हर जगह दिखना है। और ये काम, हम संभालते हैं।",
    "b11": "[warmly] Prometrix. आज ही demo book कीजिए।",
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
                     json={"text": text, "model_id": "eleven_v3", "language_code": "hi",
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
