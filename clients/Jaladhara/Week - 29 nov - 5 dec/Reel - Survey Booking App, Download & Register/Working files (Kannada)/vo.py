"""Jaladhaara Survey Booking how-to reel, KANNADA version: a native Kannada voice from the ElevenLabs library (v3 Creative),
billed via credit_service. Own Reel Lab project.
  python vo.py audition <voice_key>...  -> out/vo/aud_<voice>.mp3 (the hook line; not uploaded)
  python vo.py setup                    -> creates the 9:16 Reel Lab project (state.json)
  python vo.py take <line>... [--n 2]   -> records takes, uploads each, keeps alignment in vo.json"""
import asyncio, base64, json, sys
from pathlib import Path
BACKEND = Path("d:/My Agent/CAST/backend"); sys.path.insert(0, str(BACKEND))
from dotenv import dotenv_values, load_dotenv
load_dotenv(BACKEND / ".env")
import os; os.environ["CAST_CREDIT_TX_LOG"] = str(BACKEND / "generated_audio" / "cast_credit_tx.log")
import httpx                                                                    # noqa: E402
from services import credit_service                                             # noqa: E402
from services.elevenlabs_service import ELEVENLABS_BASE_URL, _get_headers       # noqa: E402

HERE = Path(__file__).parent; STATE = HERE / "state.json"; VO = HERE / "vo.json"; (HERE / "out" / "vo").mkdir(parents=True, exist_ok=True)
BASE = "http://localhost:3001/api/reel-lab"
TENANT = dotenv_values(BACKEND / ".env").get("DEV_TENANT_ID") or None
VOICES = {   # native Kannada male voices from the ElevenLabs library (shared-voices?language=kn)
    "kumaran": "skuB5EKxDUgzOfSsFjqK",    # Kumaran - Kannada Expressive & Friendly (young, conversational)
    "ishvak": "LHMvGhXWZPfzCiDpiEc1",     # Ishvak - Friendly Kannada Speaker (young, natural)
    "subbanna": "hk5MOeftFsp844OxemT5",   # Subbanna - Kannada Concept Explainer (clear, patient; informative)
    "srivatsa": "K9wMnqOxfnDmtKBIH8oT",   # Srivatsa - Warm Deep Kannada Friend (steady, conversational)
}
MODEL, VOICE = "eleven_v3", VOICES["kumaran"]                # chosen: all 4 auditioned were word-perfect; Kumaran is the friendly, expressive one
VOICE_NAME = next(k for k, v in VOICES.items() if v == VOICE)
LANG = "kn"
LINES = {   # spoken Kannada with English app words in Latin; ಜಲಧಾರಾ with the long final vowel (as in Hindi जलधारा) so it isn't clipped
    "hook": "[warmly] ನಿಮ್ಮ ಜಮೀನಿನಲ್ಲಿ groundwater survey ಮಾಡಿಸಬೇಕಾ? [short pause] ಹಾಗಾದರೆ, ಜಲಧಾರಾ app-ನಲ್ಲಿ ನಿಮ್ಮ account ಶುರು ಮಾಡೋಣ.",
    "download": "Play Store-ನಲ್ಲಿ 'ಜಲಧಾರಾ Survey Booking' ಅಂತ search ಮಾಡಿ… [short pause] install ಮಾಡಿ… ಆಮೇಲೆ open.",
    "location": "Location allow ಮಾಡಿ… ಆಗಲೇ ನಿಮ್ಮ ಹತ್ತಿರದ experts ಸಿಗುತ್ತಾರೆ.",
    "login": "ಆಮೇಲೆ ನಿಮ್ಮ mobile number ಹಾಕಿ… verification code ಮೂಲಕ login ಮಾಡಿ.",
    "profile": "ನಿಮ್ಮ ಹೆಸರು ಹಾಕಿ… ಆಮೇಲೆ 'Complete and Continue' tap ಮಾಡಿ.",
    "agree": "User agreement ಓದಿ, tick ಮಾಡಿ… ಆಮೇಲೆ 'I Agree' tap ಮಾಡಿ.",
    "home": "[warmly] ಅಷ್ಟೇ! [short pause] ಕೃಷಿ, ಮನೆ, commercial, industrial — ಯಾವುದಾದರೂ ಸರಿ, survey… ಇನ್ನು ಇಲ್ಲೇ book ಮಾಡಬಹುದು.",
    "notice": "Survey bookings… ಡಿಸೆಂಬರ್ ಹದಿನೈದರಿಂದ ಶುರು.",
    "cta": "ಇವತ್ತೇ download ಮಾಡಿ — ಜಲಧಾರಾ.",
}

def setup():
    s = json.loads(STATE.read_text()) if STATE.exists() else {}
    if not s.get("project_id"):
        r = httpx.post(f"{BASE}/projects", json={"title": "Jaladhaara Survey Booking — Download & Register, Kannada (9:16)", "mode": "studio",
                       "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}, timeout=60)
        r.raise_for_status(); s["project_id"] = r.json()["data"]["id"]; STATE.write_text(json.dumps(s, indent=2))
    print("project", s["project_id"])

async def take(c, key, n):
    pid = json.loads(STATE.read_text())["project_id"]; text = LINES[key]
    body = {"text": text, "model_id": MODEL, "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}}
    if LANG != "auto": body["language_code"] = LANG
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICE}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180, json=body)
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:400]); sys.exit(1)
    d = r.json(); mp3 = base64.b64decode(d["audio_base64"])
    await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": pid, "voice": VOICE_NAME, "lang": LANG})
    p = HERE / "out" / "vo" / f"{key}_{n}.mp3"; p.write_bytes(mp3)
    u = await c.post(f"{BASE}/projects/{pid}/assets/audio", files={"file": (p.name, mp3, "audio/mpeg")}, timeout=120)
    u.raise_for_status(); a = u.json()["data"]
    vo = json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}
    vo.setdefault(key, []).append({"n": n, "id": a["id"], "seconds": a.get("duration_seconds"), "file": p.name, "text": text,
                                   "lang": LANG, "alignment": d.get("alignment") or {}})
    VO.write_text(json.dumps(vo, indent=1, ensure_ascii=False), encoding="utf-8")
    print(key, n, a["id"], a.get("duration_seconds"), flush=True)

async def audition(names):
    async with httpx.AsyncClient() as c:
        for name in names:
            text = LINES["hook"]
            r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICES[name]}/with-timestamps", params={"output_format": "mp3_44100_128"},
                             headers=_get_headers(), timeout=180,
                             json={"text": text, "model_id": MODEL, "language_code": LANG, "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
            if r.status_code >= 400: print(name, "ELEVEN", r.status_code, r.text[:300]); continue
            d = r.json(); (HERE / "out" / "vo" / f"aud_{name}.mp3").write_bytes(base64.b64decode(d["audio_base64"]))
            await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(text),
                                            endpoint="/reel-lab/assets/voiceover (audition)", metadata={"voice": name, "lang": LANG})
            print("audition", name, round(d["alignment"]["character_end_times_seconds"][-1], 2), "s", flush=True)

async def main(keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys:
            have = len((json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}).get(k, []))
            for n in range(have + 1, have + 1 + takes): await take(c, k, n)

if __name__ == "__main__":
    if sys.argv[1] == "setup": setup()
    elif sys.argv[1] == "audition": asyncio.run(audition(sys.argv[2:] or list(VOICES)))
    else:
        args = sys.argv[2:]; n = 2
        if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
        if "--lang" in args: i = args.index("--lang"); LANG = args[i + 1]; args = args[:i] + args[i + 2:]
        asyncio.run(main(args or list(LINES), n))
