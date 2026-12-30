"""Cartoon narrator for the Jugaadu Lal reel (optional layer: tl.py adds it only with VO=1). ElevenLabs v3, Hindi (Devanagari) with English words in Latin, language_code hi,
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

VOICES = {"bunty": "nwj0s2LU9bDWRKND5yzA", "jeevan": "kgtHcFiFHhJ3FFuaGsN7"}
# Few short lines that say what the on-screen text says, placed between gags (never over the crickets beat).
LINES = {
    "l1": "[playful] ये हैं जुगाड़ू लाल। एक आदमी... पूरा business!",
    "l2": "[playful] सुबह सात बजे...",
    "l3": "[playful] और marketing? वो भी ख़ुद!",
    "l4": "[playful] तीन views... और एक comment. मम्मी का।",
    "l5": "[playful] Google पे ढूँढो, तो दिखते ही नहीं!",
    "l6": "[playful] Facebook भी ख़ुद ही चलाएँगे...",
    "l7": "[playful] और advertising? Pamphlet!",
    # part 3
    "l8": "[playful] फ़ोन, customer, cooker... सब एक साथ!",
    "l9": "[softly] Business बढ़ाना है... पर किसकी help लें?",
    "l10": "[excited] तभी... आया Prometrix!",
    "l11": "[playful] BEACON संभालता है आपकी Google Business Profile.",
    # part 4 (claims: prometrix.ai/agents, checked 27 Dec)
    "l12": "[playful] FLARE बनाता है Instagram reels के scripts, captions और hashtags.",
    "l13": "[playful] PULSE लिखता है, और schedule करता है, आपके Facebook posts.",
    "l14": "[playful] और REACH संभालता है आपका SEO.",
    "l15": "[warmly] आप अपना काम कीजिए... marketing हम संभालेंगे।",
    "l16": "[playful] जुगाड़ नहीं... Prometrix!",
    "l17": "[excited] Prometrix. आज ही demo book कीजिए!",
    # script v2 (owner, 28 Dec: v1 lines not impactful enough): punchlines, viewer-facing, pain before solution
    "n1a": "[playful] Owner भी यही... salesman भी यही...",
    "n1b": "[playful] और marketing team भी... यही!",
    "n3": "[playful] अब Instagram star भी बनना है!",
    "n4": "[playful] तीन views... और तीनों मम्मी के!",
    "n5": "[playful] Google पे दिखते नहीं... तो customer पड़ोसी का!",
    "n6": "[playful] Facebook post... एक उँगली से!",
    "n7": "[playful] और advertising? Pamphlet... और हवा!",
    "n8": "[playful] फ़ोन, customer, cooker... अकेला आदमी, क्या-क्या करे?",
    "n9": "[softly] मेहनत पूरी... फिर भी business वहीं का वहीं। किसकी help लें?",
    "n10": "[excited] तभी... entry हुई Prometrix की!",
    "n11": "[playful] BEACON... Google पे आपकी दुकान, एकदम चमकती हुई!",
    "n12": "[playful] FLARE... reels का script, caption, hashtags, सब ready!",
    "n13": "[playful] PULSE... Facebook posts लिखे भी, schedule भी!",
    "n14": "[playful] REACH... आपका SEO, पूरा set!",
    "n15": "[warmly] आप दुकान संभालिए... marketing हम संभालेंगे।",
    "n16": "[playful] जुगाड़ बंद... Prometrix शुरू!",
    "n17": "[excited] आज ही demo book कीजिए... prometrix dot AI पे!",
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
