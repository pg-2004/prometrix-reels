"""Voice-over for the Dr Pradhan "Kidney Stone" reel. ElevenLabs v3, Hindi, reported via credit_service.
  python vo.py <voice> [key...] [--n 2]   -> out/vo/<voice>_<key>_<n>.mp3, alignment in vo.json"""
import asyncio, base64, json, sys
from pathlib import Path
BACKEND = Path("C:/Users/ryash/OneDrive/Documents/GitHub/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
import os
os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; VOD = HERE / "out" / "vo"; VOD.mkdir(parents=True, exist_ok=True); LOG = HERE / "vo.json"
PID = json.loads((HERE / "state.json").read_text())["project_id"]
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None

VOICES = {"pradhan": "DWhzI4BxthACocpV8wdY", "bill": "pqHfZKP75CvOlQylNhV4", "ishan": "N09NFwYJJG9VSSgdLQbT",
          "danish_tense": "x3I60lc1eeBSTsQ7sT6I", "danish_calm": "xZp4zaaBzoWhWxxrcAij", "raju": "zT03pEAEi0VHKciJODfn", "nazir": "iLpGCYkFnnGoa4bBSlqm", "nivaan": "UksqaCE9jifDW7sC50OM"}
LINES = {
    "hook": "[curious] किडनी में पथरी है… पर दर्द नहीं है?",
    "grow": "[calmly] बिना दर्द के भी… पथरी बड़ी होकर, किडनी को ख़राब कर सकती है।",
    "pass": "[calmly] छोटी पथरी… खूब पानी और दवाइयों से, पेशाब के रास्ते निकल सकती है।",
    "eswl": "[calmly] बड़ी पथरी को, बाहर से शॉक वेव्स से तोड़ा जा सकता है… OPD में, बिना बेहोशी के।",
    "urs": "[calmly] या पेशाब के रास्ते, पतली दूरबीन और लेज़र से… बिना किसी चीरे के।",
    "pcnl2": "[calmly] या फिर, पीठ में एक छोटे छेद से… पथरी तोड़कर बाहर निकाली जाती है।",
    "cta": "[warmly] अपनी रिपोर्ट्स लेकर आइए… बैठकर समझेंगे।",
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
