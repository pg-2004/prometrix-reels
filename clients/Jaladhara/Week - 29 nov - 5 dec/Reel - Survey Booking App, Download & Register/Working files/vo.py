"""Jaladhaara Survey Booking how-to reel: narration in Nivaan (ElevenLabs v3, Creative), the VIDYA voice; billed via credit_service.
  python vo.py setup                  -> creates the 9:16 Reel Lab project (state.json)
  python vo.py take <line>... [--n 2] -> records takes, uploads each, keeps alignment in vo.json"""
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
MODEL, VOICE = "eleven_v3", "UksqaCE9jifDW7sC50OM"          # Nivaan A (native hi-IN), as in the VIDYA film
LINES = {   # Devanagari; English UI words in Latin; जलधारा in Devanagari so the name is said right
    "hook": "[excited] अपनी ज़मीन पर groundwater survey करवाना है? [short pause] तो चलिए… जलधारा app पर, आपका account बनाते हैं।",
    "download": "Play Store पर 'जलधारा Survey Booking' खोजिए… [short pause] install कीजिए… और open।",
    "location": "Location allow कीजिए… ताकि आपके पास के experts मिल सकें।",
    "login": "फिर अपना mobile number डालिए… और verification code से login कीजिए।",
    "profile": "अपना नाम भरिए… [short pause] और 'Complete and Continue'।",
    "agree": "User agreement पढ़िए, tick कीजिए… और 'I Agree'।",
    "home": "[warmly] बस! [short pause] खेती, घर, commercial या industrial — अपनी ज़मीन का survey… अब यहीं से book होगा।",
    "notice": "Survey booking… पंद्रह दिसंबर से शुरू।",
    "cta": "आज ही download कीजिए — जलधारा।",
}

def setup():
    s = json.loads(STATE.read_text()) if STATE.exists() else {}
    if not s.get("project_id"):
        r = httpx.post(f"{BASE}/projects", json={"title": "Jaladhaara Survey Booking — Download & Register (9:16)", "mode": "studio",
                       "video_provider": "veo", "video_model": "gemini-omni-1.2-flash", "aspect_ratio": "9:16"}, timeout=60)
        r.raise_for_status(); s["project_id"] = r.json()["data"]["id"]; STATE.write_text(json.dumps(s, indent=2))
    print("project", s["project_id"])

async def take(c, key, n):
    pid = json.loads(STATE.read_text())["project_id"]; text = LINES[key]
    r = await c.post(f"{ELEVENLABS_BASE_URL}/text-to-speech/{VOICE}/with-timestamps", params={"output_format": "mp3_44100_128"},
                     headers=_get_headers(), timeout=180,
                     json={"text": text, "model_id": MODEL, "language_code": "hi", "voice_settings": {"stability": 0.0, "similarity_boost": 0.75}})
    if r.status_code >= 400: print("ELEVEN", r.status_code, r.text[:400]); sys.exit(1)
    d = r.json(); mp3 = base64.b64decode(d["audio_base64"])
    await credit_service.record_tts(model_name=MODEL, tenant_id=TENANT, characters=len(text),
                                    endpoint="/reel-lab/assets/voiceover (script)", metadata={"project_id": pid, "voice": "nivaan"})
    p = HERE / "out" / "vo" / f"{key}_{n}.mp3"; p.write_bytes(mp3)
    u = await c.post(f"{BASE}/projects/{pid}/assets/audio", files={"file": (p.name, mp3, "audio/mpeg")}, timeout=120)
    u.raise_for_status(); a = u.json()["data"]
    vo = json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}
    vo.setdefault(key, []).append({"n": n, "id": a["id"], "seconds": a.get("duration_seconds"), "file": p.name, "text": text,
                                   "alignment": d.get("alignment") or {}})
    VO.write_text(json.dumps(vo, indent=1, ensure_ascii=False), encoding="utf-8")
    print(key, n, a["id"], a.get("duration_seconds"), flush=True)

async def main(keys, takes):
    async with httpx.AsyncClient() as c:
        for k in keys:
            have = len((json.loads(VO.read_text(encoding="utf-8")) if VO.exists() else {}).get(k, []))
            for n in range(have + 1, have + 1 + takes): await take(c, k, n)

if __name__ == "__main__":
    if sys.argv[1] == "setup": setup()
    else:
        args = sys.argv[2:]; n = 2
        if "--n" in args: i = args.index("--n"); n = int(args[i + 1]); args = args[:i] + args[i + 2:]
        asyncio.run(main(args or list(LINES), n))
