"""Voice-over for the Prometrix "Countdown to 2027" reel (9:16). Aarush, ElevenLabs v3, Hindi (language_code hi), stability 0.5, no tags
(the voice of the Achievers "Sorted." reel, owner's pick 31 Dec). Reported via credit_service.
  python vo.py <voice> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json"""
import asyncio, base64, json, os, sys
from pathlib import Path
BACKEND = Path(os.environ.get("CAST_BACKEND", "D:/My Agent/CAST/backend")); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None

VOICES = {"bunty_pod": "3OUAuH7CeDSQhCCijs1Y", "viraj_ad": "pHG3exaXQt8bmTWbaVOs", "shubham": "983MWEFpvTx7pRXpZTVF",
          "rinku": "7bSkifVKziSjY8X32KJd", "aarush": "PGnJCOJM679NpBwi71JI", "taksh": "hr8Jn6R7mrb0ncJHDryQ"}
LINES = {   # number, agent, its job in a few words (prometrix.ai/agents, 31 Dec); agent names in Title case so they aren't spelled out
    "intro": "Twenty twenty-seven का countdown... दस AI agents के साथ!",
    "a10": "दस... Lex AI. Legal drafting!",
    "a9": "नौ... Vidya. Academy, आपकी आवाज़ पे!",
    "a8": "आठ... Cast. Script से publish तक, पूरा podcast!",
    "a8b": "आठ! ... Cast. Script से publish तक, पूरा podcast!",   # a8: both takes transcribed "आर्ट"
    "a7": "सात... Prism. हर format में content!",
    "a6": "छह... CRM. Leads और follow-ups!",
    "a5": "पाँच... Voxa. Calls उठाए, leads qualify करे!",
    "a4": "चार... Nexus. तेरह platforms, एक conversation!",
    "a3": "तीन... Flare. Reels, captions, hashtags!",
    "a2": "दो... Reach. SEO और organic growth!",
    "a1": "एक... Beacon. Google और AI search, दोनों पे आपका business!",
    "zero": "Happy New Year! Twenty twenty-seven में... आपकी team में AI भी।",
    "cta": "Demo book कीजिए... prometrix dot AI पे!",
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
                           "voice_settings": {"stability": 0.5, "similarity_boost": 0.75}})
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
