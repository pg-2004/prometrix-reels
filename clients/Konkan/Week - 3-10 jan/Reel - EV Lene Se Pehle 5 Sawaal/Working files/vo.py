"""Voice lines for the Konkan "EV lene se pehle 5 sawaal" reel (Kanika, stability 0.5, no tags). ElevenLabs eleven_v3, Hindi, logged via credit_service.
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

VOICES = {"bunty": "nwj0s2LU9bDWRKND5yzA",   # Konkan's narrator (E-Metro reels)
          "jeevan": "kgtHcFiFHhJ3FFuaGsN7", "kanika": "C2S5J6WvmHnrQWjUu6Rg", "nivaan": "UksqaCE9jifDW7sC50OM"}
LINES = {
    "h":  "ईवी लेने का सोच रहे हैं? पहले... ये पाँच सवाल ज़रूर पूछिए।",
    "q1": "पहला सवाल... एक चार्ज में कितना चलेगी?",
    "a1": "एनड्यूरो थ्री पॉइंट ओ... एक सौ बयालीस किलोमीटर तक।",
    "q2": "दूसरा... चलाने का खर्चा कितना?",
    "a2": "ज़ायरो में... लगभग बारह पैसे प्रति किलोमीटर।",
    "q3": "तीसरा... लोन मिलेगा?",
    "a3": "हाँ, आसान फ़ाइनेंस मिलता है।",
    "q4": "चौथा... ख़राब हुई तो?",
    "a4": "सर्विस, स्पेयर्स और बैटरी... सब गोवा में, कोंकण पे।",
    "q5": "और पाँचवाँ... पहले चला के देख सकते हैं?",
    "a5": "बिल्कुल। टेस्ट राइड फ्री है।",
    "e":  "आपका सवाल क्या है? कमेंट में लिखिए।",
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
                           "voice_settings": {"stability": STAB, "similarity_boost": 0.75}})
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


STAB = 0.0
if __name__ == "__main__":
    args = sys.argv[2:]; n = 2
    if "--stab" in args: i = args.index("--stab"); STAB = float(args[i + 1]); args = args[:i] + args[i + 2:]
    if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
    asyncio.run(main(sys.argv[1], args, n))
